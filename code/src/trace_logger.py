from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


class TraceLogger:
    """Append-only per-case structured agent execution trace logger (JSONL)."""

    def __init__(self, traces_dir: Path) -> None:
        self.traces_dir = traces_dir
        self.traces_dir.mkdir(parents=True, exist_ok=True)

    def log_event(self, case_id: str, event_type: str, payload: dict[str, Any]) -> None:
        path = self.traces_dir / f"{case_id}.jsonl"
        entry = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "case_id": case_id,
            "event": event_type,
            "payload": payload,
        }
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def reset_case(self, case_id: str) -> None:
        path = self.traces_dir / f"{case_id}.jsonl"
        if path.exists():
            path.unlink()
