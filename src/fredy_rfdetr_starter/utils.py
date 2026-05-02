import json
import re
from pathlib import Path
from typing import Any, Iterable


IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}
VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".m4v"}


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def is_image_file(path: Path) -> bool:
    return path.suffix.lower() in IMAGE_EXTENSIONS


def is_video_file(path: Path) -> bool:
    return path.suffix.lower() in VIDEO_EXTENSIONS


def sanitize_label(label: str) -> str:
    safe = re.sub(r"[^a-zA-Z0-9]+", "_", label.strip().lower()).strip("_")
    return safe or "object"


def write_json(path: Path, payload: dict[str, Any]) -> Path:
    ensure_dir(path.parent)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def build_report(
    *,
    source: str,
    use_case: str,
    frames_processed: int,
    objects: list[dict[str, Any]],
    counts: dict[str, int],
) -> dict[str, Any]:
    return {
        "source": source,
        "use_case": use_case,
        "frames_processed": frames_processed,
        "objects": objects,
        "counts": counts,
    }


def detections_to_objects(
    detections: Iterable[dict[str, Any]],
    *,
    frame_index: int | None = None,
) -> list[dict[str, Any]]:
    objects: list[dict[str, Any]] = []
    for detection in detections:
        item: dict[str, Any] = {
            "label": str(detection.get("label", "object")),
            "confidence": float(detection.get("confidence", 0.0)),
            "box": [float(value) for value in detection.get("box", [])],
        }
        if "id" in detection:
            item["id"] = str(detection["id"])
        if frame_index is not None:
            item["first_seen_frame"] = frame_index
            item["last_seen_frame"] = frame_index
        objects.append(item)
    return objects

