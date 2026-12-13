from __future__ import annotations

import json
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field


class ScopeRef(BaseModel):
    scope_id: str


class AllocationItem(BaseModel):
    ad_variant_id: str
    scope: ScopeRef
    allocation_usd: float | int


class PrimaryMetric(BaseModel):
    name: str
    value: Optional[float | int] = None
    unit: str
    status: Literal["confirmed", "pending", "unavailable", "partial_window", "projected"]


class SecondaryMetric(BaseModel):
    name: str
    value: Optional[float] = None
    unit: str
    status: Literal["confirmed", "pending", "unavailable", "partial_window", "projected"]
    operator: Literal["<=", ">="]
    limit: float
    meets_limit: Optional[bool] = None
    numerator: Optional[int] = None
    denominator: Optional[int] = None


class DecisionMetricItem(BaseModel):
    ad_variant_id: str
    scope: ScopeRef
    spend_usd: float
    qualifying_outcomes: Optional[int] = None
    primary: PrimaryMetric
    secondary: SecondaryMetric


class CreativeRecommendation(BaseModel):
    ad_variant_id: Optional[str] = None
    element: str
    proposed_change: str
    reference: Optional[str] = None
    reason: Optional[str] = None
    source_id: Optional[str] = None

    def to_output_dict(self) -> dict[str, Any]:
        d: dict[str, Any] = {
            "ad_variant_id": self.ad_variant_id,
            "element": self.element,
            "proposed_change": self.proposed_change,
        }
        if self.reference is not None:
            d["reference"] = self.reference
        if self.reason is not None:
            d["reason"] = self.reason
        if self.source_id is not None:
            d["source_id"] = self.source_id
        return d


class ComparisonItem(BaseModel):
    status: Literal["analyzed", "proposed"]
    comparison_id: Optional[str] = None
    arms: list[str] = Field(default_factory=list)
    varied: list[str] = Field(default_factory=list)
    held_fixed: list[str] = Field(default_factory=list)
    finding: Optional[str] = None
    decision_rule: Optional[str] = None
    estimated_cost_usd: Optional[float | int] = None
    available_for_test_usd: Optional[float | int] = None
    fits_budget: Optional[bool] = None
    fits_deadline: Optional[bool] = None

    def to_output_dict(self) -> dict[str, Any]:
        d: dict[str, Any] = {
            "status": self.status,
            "comparison_id": self.comparison_id,
            "arms": self.arms,
            "varied": self.varied,
            "held_fixed": self.held_fixed,
        }
        if self.finding is not None:
            d["finding"] = self.finding
        if self.decision_rule is not None:
            d["decision_rule"] = self.decision_rule
        if self.estimated_cost_usd is not None:
            d["estimated_cost_usd"] = clean_num(float(self.estimated_cost_usd))
        if self.available_for_test_usd is not None:
            d["available_for_test_usd"] = clean_num(float(self.available_for_test_usd))
        if self.fits_budget is not None:
            d["fits_budget"] = self.fits_budget
        if self.fits_deadline is not None:
            d["fits_deadline"] = self.fits_deadline
        return d


class EvidenceRef(BaseModel):
    source_id: str
    detail: str


class AgentStrategyOutput(BaseModel):
    """Structured output returned by the LLM strategist for a single case."""
    allocations: list[AllocationItem] = Field(default_factory=list)
    creative_recommendations: list[CreativeRecommendation] = Field(default_factory=list)
    comparisons: list[ComparisonItem] = Field(default_factory=list)
    evidence_refs: list[EvidenceRef] = Field(default_factory=list)
    rationale: str


def clean_num(value: float) -> int | float:
    """Format whole numbers cleanly as int when exact, else rounded float."""
    if abs(value - round(value)) < 1e-6:
        return int(round(value))
    return round(value, 2)


def compact_json(items: list[Any]) -> str:
    """Serialize an array of output objects into single-line compact JSON."""
    payload: list[dict[str, Any]] = []
    for item in items:
        if hasattr(item, "to_output_dict"):
            payload.append(item.to_output_dict())
        elif isinstance(item, BaseModel):
            payload.append(item.model_dump(exclude_none=False))
        else:
            payload.append(item)
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
