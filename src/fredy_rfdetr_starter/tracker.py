from typing import Any

from .utils import sanitize_label


class SimpleTracker:
    """Small IoU tracker for demos only.

    This is not production tracking. It assigns temporary IDs so the rest of
    the starter pipeline can demonstrate reports and overlays.

    TODO: Replace with ByteTrack, DeepSORT, or another tracker for real use.
    """

    def __init__(self, iou_threshold: float = 0.25, max_missing: int = 5) -> None:
        self.iou_threshold = iou_threshold
        self.max_missing = max_missing
        self._next_track_id = 1
        self._tracks: dict[int, dict[str, Any]] = {}

    def update(self, detections: list[dict[str, Any]]) -> list[dict[str, Any]]:
        for track in self._tracks.values():
            track["missing"] += 1

        assigned_track_ids: set[int] = set()
        tracked_detections: list[dict[str, Any]] = []

        for detection in detections:
            best_track_id: int | None = None
            best_iou = 0.0
            label = str(detection.get("label", "object"))

            for track_id, track in self._tracks.items():
                if track_id in assigned_track_ids:
                    continue
                if track["label"] != label:
                    continue
                if track["missing"] > self.max_missing:
                    continue

                overlap = _iou(track["box"], detection.get("box", []))
                if overlap > best_iou:
                    best_iou = overlap
                    best_track_id = track_id

            if best_track_id is None or best_iou < self.iou_threshold:
                best_track_id = self._next_track_id
                self._next_track_id += 1

            self._tracks[best_track_id] = {
                "label": label,
                "box": detection.get("box", []),
                "missing": 0,
            }
            assigned_track_ids.add(best_track_id)

            tracked = dict(detection)
            tracked["id"] = f"{sanitize_label(label)}_{best_track_id:03d}"
            tracked_detections.append(tracked)

        self._tracks = {
            track_id: track
            for track_id, track in self._tracks.items()
            if track["missing"] <= self.max_missing
        }

        return tracked_detections


def _iou(box_a: list[float], box_b: list[float]) -> float:
    if len(box_a) != 4 or len(box_b) != 4:
        return 0.0

    ax1, ay1, ax2, ay2 = [float(value) for value in box_a]
    bx1, by1, bx2, by2 = [float(value) for value in box_b]

    inter_x1 = max(ax1, bx1)
    inter_y1 = max(ay1, by1)
    inter_x2 = min(ax2, bx2)
    inter_y2 = min(ay2, by2)

    inter_width = max(0.0, inter_x2 - inter_x1)
    inter_height = max(0.0, inter_y2 - inter_y1)
    intersection = inter_width * inter_height

    area_a = max(0.0, ax2 - ax1) * max(0.0, ay2 - ay1)
    area_b = max(0.0, bx2 - bx1) * max(0.0, by2 - by1)
    union = area_a + area_b - intersection

    if union <= 0:
        return 0.0
    return intersection / union

