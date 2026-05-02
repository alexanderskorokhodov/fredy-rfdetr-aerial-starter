from typing import Iterable

import cv2
import numpy as np


def draw_detections(
    image: np.ndarray,
    detections: Iterable[dict],
    counts: dict[str, int] | None = None,
) -> np.ndarray:
    annotated = image.copy()

    for detection in detections:
        box = detection.get("box", [])
        if len(box) != 4:
            continue

        x1, y1, x2, y2 = _clamp_box(box, annotated.shape[1], annotated.shape[0])
        label = str(detection.get("label", "object"))
        confidence = float(detection.get("confidence", 0.0))
        object_id = detection.get("id")
        color = _color_for_label(label)

        cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)

        text = f"{label} {confidence:.2f}"
        if object_id:
            text = f"{label} {object_id} {confidence:.2f}"
        _draw_label(annotated, text, x1, y1, color)

    if counts:
        _draw_counts(annotated, counts)

    return annotated


def _clamp_box(box: list[float], width: int, height: int) -> tuple[int, int, int, int]:
    x1, y1, x2, y2 = [int(round(float(value))) for value in box]
    x1 = max(0, min(width - 1, x1))
    y1 = max(0, min(height - 1, y1))
    x2 = max(0, min(width - 1, x2))
    y2 = max(0, min(height - 1, y2))
    return x1, y1, x2, y2


def _draw_label(image: np.ndarray, text: str, x: int, y: int, color: tuple[int, int, int]) -> None:
    font = cv2.FONT_HERSHEY_SIMPLEX
    scale = 0.5
    thickness = 1
    (text_width, text_height), baseline = cv2.getTextSize(text, font, scale, thickness)
    label_y = max(text_height + 8, y)

    cv2.rectangle(
        image,
        (x, label_y - text_height - baseline - 6),
        (x + text_width + 6, label_y + baseline),
        color,
        -1,
    )
    cv2.putText(image, text, (x + 3, label_y - 4), font, scale, (255, 255, 255), thickness, cv2.LINE_AA)


def _draw_counts(image: np.ndarray, counts: dict[str, int]) -> None:
    font = cv2.FONT_HERSHEY_SIMPLEX
    y = 24
    lines = [f"{label}: {count}" for label, count in sorted(counts.items())]
    for line in lines[:10]:
        cv2.putText(image, line, (12, y), font, 0.6, (255, 255, 255), 3, cv2.LINE_AA)
        cv2.putText(image, line, (12, y), font, 0.6, (20, 20, 20), 1, cv2.LINE_AA)
        y += 24


def _color_for_label(label: str) -> tuple[int, int, int]:
    value = abs(hash(label))
    return (
        64 + value % 160,
        64 + (value // 7) % 160,
        64 + (value // 13) % 160,
    )

