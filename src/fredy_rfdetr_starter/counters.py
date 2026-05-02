from collections import Counter
from typing import Iterable


def count_objects(detections: Iterable[dict]) -> dict[str, int]:
    counts = Counter()
    for detection in detections:
        counts[str(detection.get("label", "object"))] += 1
    return dict(sorted(counts.items()))


def merge_counts(left: dict[str, int], right: dict[str, int]) -> dict[str, int]:
    merged = Counter(left)
    merged.update(right)
    return dict(sorted(merged.items()))

