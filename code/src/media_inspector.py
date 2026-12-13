from __future__ import annotations

import base64
import json
import sqlite3
from pathlib import Path
from typing import Any

from PIL import Image

from .config import Settings
from .llm_client import OpenRouterClient


BATCH_IMAGE_PROMPT = """Inspect each marketing ad image attached below.
Each image is preceded by a label like "ASSET: <media_path> (dimensions WxH)".
Return a JSON object mapping each <media_path> under key "assets":
{
  "assets": {
    "<media_path>": {
      "visual_summary": "concise description of subjects, setting, product, and layout",
      "on_screen_text": "exact readable text, prices, offers, URLs, store addresses, or disclaimers and where they appear (top/center/bottom)",
      "composition_details": "object/cup counts, framing, and any crop sensitivity (e.g., text/address in bottom 25%)",
      "creative_tags": ["tag1", "tag2"]
    }
  }
}"""

BATCH_VIDEO_PROMPT = """Inspect each marketing ad video attached below.
Each video is preceded by a label like "ASSET: <media_path>".
Return a JSON object mapping each <media_path> under key "assets":
{
  "assets": {
    "<media_path>": {
      "visual_summary": "concise description of the storyline and scenes",
      "opening_shot": "what happens in the opening 00:00-00:03",
      "timeline_segments": [{"timestamp": "MM:SS-MM:SS", "scene": "...", "on_screen_text": "...", "cta_or_product_moment": "..."}],
      "on_screen_text": "key captions, overlays, and CTAs seen",
      "creative_tags": ["tag1", "tag2"]
    }
  }
}"""


def split_media_paths(raw_media_path: str) -> list[str]:
    return [line.strip() for line in (raw_media_path or "").splitlines() if line.strip()]


class MediaInspector:
    """Caches multimodal descriptions for all creative assets in dataset/media/."""

    def __init__(self, settings: Settings, client: OpenRouterClient | None = None) -> None:
        self.settings = settings
        self.client = client
        self.cache_path = settings.cache_dir / "media_cache.json"
        self.cache: dict[str, dict[str, Any]] = self._load_cache()

    def _load_cache(self) -> dict[str, dict[str, Any]]:
        if self.cache_path.exists():
            return json.loads(self.cache_path.read_text(encoding="utf-8"))
        return {}

    def save_cache(self) -> None:
        self.cache_path.parent.mkdir(parents=True, exist_ok=True)
        self.cache_path.write_text(json.dumps(self.cache, indent=2, ensure_ascii=False), encoding="utf-8", newline="\n")

    def get_summary(self, media_path: str) -> dict[str, Any] | list[dict[str, Any]] | None:
        paths = split_media_paths(media_path)
        if not paths:
            return None
        items = [self.cache[p] for p in paths if p in self.cache]
        if not items:
            return None
        return items[0] if len(paths) == 1 else items

    def ensure_all_indexed(self, limit: int | None = None, image_batch_size: int = 15, video_batch_size: int = 4) -> None:
        """Index all uncached media files referenced in ads.sqlite in batched multimodal calls."""
        if self.client is None:
            return
        db_path = (self.settings.dataset_dir / "ads.sqlite").resolve()
        conn = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
        rows = conn.execute("SELECT DISTINCT media_path FROM ads WHERE media_path != '' ORDER BY media_path").fetchall()
        conn.close()

        unique_paths: list[str] = []
        seen: set[str] = set()
        for r in rows:
            for p in split_media_paths(r[0]):
                if p not in seen:
                    seen.add(p)
                    unique_paths.append(p)

        pending = [p for p in unique_paths if p not in self.cache or "inspection_error" in self.cache[p]]
        if limit is not None:
            pending = pending[:limit]
        if not pending:
            return

        images: list[tuple[str, Path]] = []
        videos: list[tuple[str, Path]] = []
        for mpath in pending:
            full_path = self.settings.dataset_dir / mpath
            if not full_path.exists():
                self.cache[mpath] = {"error": f"Missing file: {mpath}"}
                continue
            ext = full_path.suffix.lower()
            if ext in {".jpg", ".jpeg", ".png", ".webp"}:
                images.append((mpath, full_path))
            elif ext == ".mp4":
                videos.append((mpath, full_path))

        for i in range(0, len(images), image_batch_size):
            batch = images[i : i + image_batch_size]
            self._inspect_image_batch(batch)
            self.save_cache()

        for i in range(0, len(videos), video_batch_size):
            batch = videos[i : i + video_batch_size]
            self._inspect_video_batch(batch)
            self.save_cache()

    def _inspect_image_batch(self, batch: list[tuple[str, Path]]) -> None:
        content: list[dict[str, Any]] = [{"type": "text", "text": BATCH_IMAGE_PROMPT}]
        dims_map: dict[str, str] = {}
        for rel_path, full_path in batch:
            with Image.open(full_path) as im:
                w, h = im.size
            dims = f"{w}x{h}"
            dims_map[rel_path] = dims
            b64 = base64.b64encode(full_path.read_bytes()).decode("ascii")
            content.append({"type": "text", "text": f"ASSET: {rel_path} (dimensions {dims})"})
            content.append({"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}})

        try:
            res = self.client.chat_json(
                model=self.settings.media_model,
                messages=[{"role": "user", "content": content}],
                purpose="media_index_images",
                case_id=f"img_batch_{len(batch)}",
                temperature=0.0,
                max_tokens=16000,
                reasoning_effort="low",
            )
            assets = res["parsed"].get("assets", res["parsed"])
            for rel_path, _ in batch:
                item = assets.get(rel_path)
                if isinstance(item, dict):
                    self.cache[rel_path] = {
                        "media_path": rel_path,
                        "media_type": "image",
                        "dimensions": dims_map[rel_path],
                        **item,
                    }
        except Exception as exc:
            if "free-models-per-day" in str(exc):
                raise
            for rel_path, _ in batch:
                self.cache[rel_path] = {"media_path": rel_path, "media_type": "image", "inspection_error": str(exc)}

    def _inspect_video_batch(self, batch: list[tuple[str, Path]]) -> None:
        content: list[dict[str, Any]] = [{"type": "text", "text": BATCH_VIDEO_PROMPT}]
        for rel_path, full_path in batch:
            b64 = base64.b64encode(full_path.read_bytes()).decode("ascii")
            content.append({"type": "text", "text": f"ASSET: {rel_path}"})
            content.append({"type": "video_url", "video_url": {"url": f"data:video/mp4;base64,{b64}"}})

        try:
            res = self.client.chat_json(
                model=self.settings.media_model,
                messages=[{"role": "user", "content": content}],
                purpose="media_index_videos",
                case_id=f"vid_batch_{len(batch)}",
                temperature=0.0,
                max_tokens=16000,
                reasoning_effort="low",
            )
            assets = res["parsed"].get("assets", res["parsed"])
            for rel_path, _ in batch:
                item = assets.get(rel_path)
                if isinstance(item, dict):
                    self.cache[rel_path] = {
                        "media_path": rel_path,
                        "media_type": "video",
                        **item,
                    }
        except Exception as exc:
            if "free-models-per-day" in str(exc):
                raise
            for rel_path, _ in batch:
                self.cache[rel_path] = {"media_path": rel_path, "media_type": "video", "inspection_error": str(exc)}
