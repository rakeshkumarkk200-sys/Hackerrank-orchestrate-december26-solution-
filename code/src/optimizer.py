from __future__ import annotations

import math
import re
from typing import Any

from .db import MarketingRequest
from .metrics import AdScopeEvaluation
from .schemas import AllocationItem, ScopeRef, clean_num


def _parse_min_outcomes_threshold(question: str) -> int:
    """Detect explicit minimum confirmed outcome thresholds in the question."""
    m = re.search(r"at least\s+(\d+)\s+confirmed\s+outcomes", question, re.I)
    return int(m.group(1)) if m else 1


def _is_indivisible_block_case(question: str, evaluations: list[AdScopeEvaluation]) -> bool:
    if re.search(r"no partial (?:blocks|placements)|at most one complete block|indivisible booking", question, re.I):
        return True
    for ev in evaluations:
        if ev.active_ad_limit and re.search(r"no partial placement|indivisible booking|full block price", ev.active_ad_limit.get("reason", ""), re.I):
            return True
    return False


def _is_test_only_hold_case(question: str, budget_usd: float) -> bool:
    if budget_usd <= 0:
        return True
    if re.search(r"already assigned the .* spend", question, re.I) and budget_usd == 0:
        return True
    return False


def compute_deterministic_allocation(
    req: MarketingRequest,
    evaluations: list[AdScopeEvaluation],
) -> tuple[list[AllocationItem], float | int, list[str]]:
    """
    Compute the deterministic optimal budget allocation respecting:
    - scope eligibility (eligible == 1) and scope.max_spend_usd
    - secondary metric limit (meets_limit is True, strictly confirmed)
    - active ad_limits (max_spend_usd, remaining_capacity == 0)
    - minimum confirmed outcomes requirement
    - indivisible block pricing (when specified)
    Returns (allocations, unallocated_budget_usd, notes).
    """
    notes: list[str] = []
    budget = float(req.budget_usd)
    if _is_test_only_hold_case(req.question, budget):
        return [], clean_num(budget), ["Budget is $0; no rollout allocations."]

    min_outcomes = _parse_min_outcomes_threshold(req.question)
    if min_outcomes > 1:
        notes.append(f"Question requires >= {min_outcomes} confirmed outcomes.")

    indivisible = _is_indivisible_block_case(req.question, evaluations)

    candidates: list[AdScopeEvaluation] = []
    for ev in evaluations:
        if int(ev.scope["eligible"]) != 1:
            continue
        if ev.scope["max_spend_usd"] is None or float(ev.scope["max_spend_usd"]) <= 0:
            continue
        if ev.meets_limit is not True:
            continue
        if ev.primary_status != "confirmed" or ev.primary_value is None:
            continue
        if ev.qualifying_outcomes is None or ev.qualifying_outcomes < min_outcomes:
            continue
        if ev.effective_ad_cap_usd is None or ev.effective_ad_cap_usd <= 0:
            continue
        candidates.append(ev)

    if not candidates:
        return [], clean_num(budget), notes + ["No eligible candidates clear the secondary limit and caps."]

    # Handle indivisible block booking (e.g. case_54)
    if indivisible:
        best_ev: AdScopeEvaluation | None = None
        best_score = -1.0
        for ev in candidates:
            block_price = float(ev.effective_ad_cap_usd or 0.0)
            if block_price <= 0 or block_price > budget + 1e-6:
                continue
            if req.objective == "max_confirmed_outcomes" and ev.spend_usd > 0 and ev.qualifying_outcomes is not None:
                projected = math.floor((block_price / ev.spend_usd) * ev.qualifying_outcomes)
                score = float(projected)
            elif req.objective == "net_value" and ev.net_value_per_dollar is not None:
                score = ev.net_value_per_dollar * block_price
            elif ev.primary_value and ev.primary_value > 0:
                score = block_price / float(ev.primary_value)
            else:
                score = 0.0
            if score > best_score:
                best_score = score
                best_ev = ev
        if best_ev is None:
            return [], clean_num(budget), notes + ["No indivisible block fits within the budget."]
        alloc_amt = clean_num(float(best_ev.effective_ad_cap_usd))
        unalloc = clean_num(max(0.0, budget - float(alloc_amt)))
        return [AllocationItem(ad_variant_id=best_ev.ad_id, scope=ScopeRef(scope_id=best_ev.scope_id), allocation_usd=alloc_amt)], unalloc, notes + ["Indivisible single-block allocation."]

    # Rank candidates by efficiency for the active objective
    def rank_key(ev: AdScopeEvaluation) -> tuple[float, float]:
        if req.objective == "cost_per_outcome":
            return (float(ev.primary_value), -float(ev.qualifying_outcomes or 0))
        if req.objective == "net_value":
            return (-float(ev.net_value_per_dollar or -1e9), -float(ev.primary_value or 0))
        # max_confirmed_outcomes: maximize expected outcomes per dollar spent
        rate = float(ev.qualifying_outcomes or 0) / float(ev.spend_usd) if ev.spend_usd > 0 else 0.0
        return (-rate, -float(ev.qualifying_outcomes or 0))

    candidates.sort(key=rank_key)

    remaining_budget = budget
    scope_remaining: dict[str, float] = {
        ev.scope_id: float(ev.scope["max_spend_usd"]) for ev in candidates
    }
    allocations: list[AllocationItem] = []

    for ev in candidates:
        if remaining_budget <= 1e-6:
            break
        s_rem = scope_remaining.get(ev.scope_id, 0.0)
        if s_rem <= 1e-6:
            continue
        ad_cap = float(ev.effective_ad_cap_usd or 0.0)
        alloc = min(remaining_budget, s_rem, ad_cap)
        if alloc <= 1e-6:
            continue
        alloc_clean = clean_num(alloc)
        allocations.append(
            AllocationItem(
                ad_variant_id=ev.ad_id,
                scope=ScopeRef(scope_id=ev.scope_id),
                allocation_usd=alloc_clean,
            )
        )
        remaining_budget = round(remaining_budget - float(alloc_clean), 6)
        scope_remaining[ev.scope_id] = round(s_rem - float(alloc_clean), 6)

    unallocated = clean_num(max(0.0, remaining_budget))
    return allocations, unallocated, notes


def verify_allocations(
    req: MarketingRequest,
    evaluations: list[AdScopeEvaluation],
    allocations: list[AllocationItem],
) -> tuple[bool, list[str]]:
    """Verify that any proposed allocations satisfy eligibility, limits, caps, and budget."""
    errors: list[str] = []
    ev_map = {(ev.ad_id, ev.scope_id): ev for ev in evaluations}
    scope_totals: dict[str, float] = {}
    total_alloc = 0.0

    for item in allocations:
        amt = float(item.allocation_usd)
        if amt <= 0:
            errors.append(f"Allocation for {item.ad_variant_id}/{item.scope.scope_id} must be > 0 (got {amt}).")
            continue
        key = (item.ad_variant_id, item.scope.scope_id)
        ev = ev_map.get(key)
        if ev is None:
            errors.append(f"Unknown ad/scope pair {key} for {req.case_id}.")
            continue
        if int(ev.scope["eligible"]) != 1:
            errors.append(f"Scope {item.scope.scope_id} is ineligible (eligible=0).")
        if ev.meets_limit is not True:
            errors.append(f"{key} fails or has pending secondary limit (meets_limit={ev.meets_limit}).")
        if ev.primary_status != "confirmed":
            errors.append(f"{key} primary metric is not confirmed (status={ev.primary_status}).")
        if ev.effective_ad_cap_usd is not None and amt > ev.effective_ad_cap_usd + 1e-6:
            errors.append(f"{key} allocation ${amt} exceeds active ad cap ${ev.effective_ad_cap_usd}.")
        scope_totals[item.scope.scope_id] = scope_totals.get(item.scope.scope_id, 0.0) + amt
        total_alloc += amt

    for sid, stot in scope_totals.items():
        s_cap = next((float(ev.scope["max_spend_usd"]) for ev in evaluations if ev.scope_id == sid and ev.scope["max_spend_usd"] is not None), None)
        if s_cap is not None and stot > s_cap + 1e-6:
            errors.append(f"Scope {sid} total ${stot} exceeds scope cap ${s_cap}.")

    if total_alloc > float(req.budget_usd) + 1e-6:
        errors.append(f"Total allocation ${total_alloc} exceeds request budget ${req.budget_usd}.")

    return len(errors) == 0, errors
