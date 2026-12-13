from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

CODE_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = CODE_DIR.parent
DATASET_DIR = REPO_ROOT / "dataset"

# Load local .env if present (without overriding explicit shell env vars)
load_dotenv(CODE_DIR / ".env", override=False)
load_dotenv(REPO_ROOT / ".env", override=False)


# Approximate OpenRouter per-1M-token USD pricing fallback when OpenRouter
# usage.cost is unavailable in response metadata.
MODEL_PRICING_PER_1M_USD: dict[str, tuple[float, float]] = {
    "google/gemini-2.5-flash": (0.30, 2.50),
    "google/gemini-2.5-flash-lite": (0.10, 0.40),
    "google/gemini-2.5-pro": (1.25, 10.00),
    "openai/gpt-4o-mini": (0.15, 0.60),
    "openai/gpt-4.1-mini": (0.40, 1.60),
    "anthropic/claude-3.5-haiku": (0.80, 4.00),
    "anthropic/claude-sonnet-4": (3.00, 15.00),
}


@dataclass(frozen=True)
class Settings:
    openrouter_api_key: str
    openrouter_base_url: str
    agent_model: str
    media_model: str
    eval_model: str
    max_concurrency: int
    dataset_dir: Path
    output_csv_path: Path
    cache_dir: Path
    traces_dir: Path
    evaluation_dir: Path


def get_settings(output_csv_path: Path | None = None) -> Settings:
    return Settings(
        openrouter_api_key=os.environ.get("OPENROUTER_API_KEY", "").strip(),
        openrouter_base_url=os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1").strip(),
        agent_model=os.environ.get("OPENROUTER_MODEL", "google/gemini-2.5-flash").strip(),
        media_model=os.environ.get("OPENROUTER_MEDIA_MODEL", os.environ.get("OPENROUTER_MODEL", "google/gemini-2.5-flash")).strip(),
        eval_model=os.environ.get("OPENROUTER_EVAL_MODEL", os.environ.get("OPENROUTER_MODEL", "google/gemini-2.5-flash")).strip(),
        max_concurrency=max(1, int(os.environ.get("MAX_CONCURRENCY", "8"))),
        dataset_dir=DATASET_DIR,
        output_csv_path=output_csv_path or (REPO_ROOT / "output.csv"),
        cache_dir=CODE_DIR / "cache",
        traces_dir=CODE_DIR / "traces",
        evaluation_dir=CODE_DIR / "evaluation",
    )
