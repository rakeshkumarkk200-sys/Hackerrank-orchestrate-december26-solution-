from __future__ import annotations

import json
import re
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from openai import BadRequestError, OpenAI, RateLimitError
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_exponential

from .config import MODEL_PRICING_PER_1M_USD, Settings


@dataclass
class ModelUsageStats:
    provider: str
    model: str
    purpose: str
    calls: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0


@dataclass
class UsageLedger:
    records: list[dict[str, Any]] = field(default_factory=list)
    _lock: threading.Lock = field(default_factory=threading.Lock)

    def add(
        self,
        *,
        provider: str,
        model: str,
        purpose: str,
        case_id: str | None,
        input_tokens: int,
        output_tokens: int,
        cost_usd: float,
    ) -> None:
        with self._lock:
            self.records.append(
                {
                    "provider": provider,
                    "model": model,
                    "purpose": purpose,
                    "case_id": case_id,
                    "input_tokens": int(input_tokens),
                    "output_tokens": int(output_tokens),
                    "cost_usd": float(cost_usd),
                }
            )

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with self._lock:
            path.write_text(json.dumps(self.records, indent=2), encoding="utf-8", newline="\n")

    @classmethod
    def load(cls, path: Path) -> "UsageLedger":
        ledger = cls()
        if path.exists():
            ledger.records = json.loads(path.read_text(encoding="utf-8"))
        return ledger

    def summarize(self) -> dict[str, Any]:
        by_model: dict[tuple[str, str, str], ModelUsageStats] = {}
        total_calls = 0
        total_in = 0
        total_out = 0
        total_cost = 0.0
        for r in self.records:
            key = (r["provider"], r["model"], r["purpose"])
            st = by_model.setdefault(
                key,
                ModelUsageStats(provider=r["provider"], model=r["model"], purpose=r["purpose"]),
            )
            st.calls += 1
            st.input_tokens += int(r["input_tokens"])
            st.output_tokens += int(r["output_tokens"])
            st.cost_usd += float(r["cost_usd"])
            total_calls += 1
            total_in += int(r["input_tokens"])
            total_out += int(r["output_tokens"])
            total_cost += float(r["cost_usd"])
        return {
            "by_model": list(by_model.values()),
            "total_calls": total_calls,
            "total_input_tokens": total_in,
            "total_output_tokens": total_out,
            "total_tokens": total_in + total_out,
            "total_cost_usd": total_cost,
        }


def estimate_cost_usd(model: str, input_tokens: int, output_tokens: int, raw_usage: Any = None) -> float:
    """Return $0 for :free OpenRouter models; else use OpenRouter usage.cost or pricing table."""
    if model.endswith(":free"):
        return 0.0
    if raw_usage is not None:
        cost = getattr(raw_usage, "cost", None)
        if cost is None and isinstance(raw_usage, dict):
            cost = raw_usage.get("cost")
        if cost is not None:
            try:
                return float(cost)
            except (TypeError, ValueError):
                pass
    in_rate, out_rate = MODEL_PRICING_PER_1M_USD.get(model, (0.50, 2.50))
    return (input_tokens / 1_000_000.0) * in_rate + (output_tokens / 1_000_000.0) * out_rate


def _extract_json_payload(raw_text: str) -> Any:
    """Strip <think>...</think> blocks or markdown fences before parsing JSON."""
    text = re.sub(r"<think>.*?</think>", "", raw_text, flags=re.S).strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # Fallback: locate outermost JSON object or array
        m = re.search(r"(\{.*\}|\[.*\])", text, flags=re.S)
        if m:
            return json.loads(m.group(1))
        raise


def _should_retry(exc: BaseException) -> bool:
    if isinstance(exc, RateLimitError) and "free-models-per-day" in str(exc):
        return False
    if isinstance(exc, BadRequestError):
        return False
    return True


class OpenRouterClient:
    """Thread-safe OpenRouter chat-completions client with retries and token/cost accounting."""

    def __init__(self, settings: Settings, ledger: UsageLedger | None = None) -> None:
        if not settings.openrouter_api_key:
            raise RuntimeError(
                "OPENROUTER_API_KEY is not set. Export OPENROUTER_API_KEY or place it in code/.env before calling OpenRouter."
            )
        self.settings = settings
        self.ledger = ledger or UsageLedger()
        self.client = OpenAI(
            api_key=settings.openrouter_api_key,
            base_url=settings.openrouter_base_url,
            default_headers={
                "HTTP-Referer": "https://github.com/interviewstreet/hackerrank-orchestrate-december26",
                "X-Title": "HackerRank Orchestrate Dec 2026 Agent",
            },
        )

    @retry(
        stop=stop_after_attempt(4),
        wait=wait_exponential(multiplier=2.0, min=2, max=25),
        retry=retry_if_exception(_should_retry),
        reraise=True,
    )
    def chat_json(
        self,
        *,
        model: str,
        messages: list[dict[str, Any]],
        purpose: str,
        case_id: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 3200,
        reasoning_effort: str | None = None,
    ) -> dict[str, Any]:
        skip_rf = "nemotron-3-ultra" in model or "nemotron-3.5-lightning" in model
        kwargs: dict[str, Any] = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if reasoning_effort and "nemotron" in model:
            kwargs["extra_body"] = {"reasoning": {"effort": reasoning_effort}}
        if not skip_rf:
            kwargs["response_format"] = {"type": "json_object"}
        try:
            resp = self.client.chat.completions.create(**kwargs)
        except BadRequestError:
            kwargs.pop("response_format", None)
            resp = self.client.chat.completions.create(**kwargs)

        msg = resp.choices[0].message
        content = msg.content or ""
        if not content.strip():
            # Some reasoning models emit final JSON inside reasoning/reasoning_content
            reasoning_text = getattr(msg, "reasoning", None) or getattr(msg, "reasoning_content", None) or ""
            content = reasoning_text
        if not content.strip():
            raise ValueError("Empty completion content returned by provider")
        usage = resp.usage
        in_tok = int(getattr(usage, "prompt_tokens", 0) or 0)
        out_tok = int(getattr(usage, "completion_tokens", 0) or 0)
        cost = estimate_cost_usd(model, in_tok, out_tok, raw_usage=usage)
        self.ledger.add(
            provider="OpenRouter",
            model=model,
            purpose=purpose,
            case_id=case_id,
            input_tokens=in_tok,
            output_tokens=out_tok,
            cost_usd=cost,
        )
        parsed = _extract_json_payload(content)
        if isinstance(parsed, dict) and not parsed:
            raise ValueError("Empty JSON object '{}' returned by provider")
        return {
            "parsed": parsed,
            "input_tokens": in_tok,
            "output_tokens": out_tok,
            "cost_usd": cost,
        }
