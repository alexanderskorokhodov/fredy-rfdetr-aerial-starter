from pathlib import Path
from typing import Any

import cv2
from tqdm import tqdm

from .config import PipelineConfig
from .counters import count_objects, merge_counts
from .detector import RFDETRAdapterError, RFDETRDetector
from .tracker import SimpleTracker
from .utils import build_report, write_json
from .visualization import draw_detections


def run_video_pipeline(config: PipelineConfig) -> dict[str, Any]:
    input_path = Path(config.input_path)
    if not input_path.exists():
        return {
            "success": False,
            "message": "Input file not found. Put your sample video/image into assets/ or pass --input path/to/file.",
        }

    capture = cv2.VideoCapture(str(input_path))
    if not capture.isOpened():
        return {"success": False, "message": f"Could not open video: {input_path}"}

    output_dir = config.ensure_output_dir()
    detector = RFDETRDetector(confidence_threshold=config.confidence_threshold)
    tracker = SimpleTracker() if config.enable_tracking else None

    fps = capture.get(cv2.CAP_PROP_FPS) or 25.0
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH) or 0)
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT) or 0)
    total_frames = int(capture.get(cv2.CAP_PROP_FRAME_COUNT) or 0)

    video_path: Path | None = None
    writer: cv2.VideoWriter | None = None
    if config.save_video:
        if width <= 0 or height <= 0:
            capture.release()
            return {"success": False, "message": f"Could not determine video dimensions: {input_path}"}
        video_path = output_dir / f"{input_path.stem}_{config.use_case}_annotated.mp4"
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(str(video_path), fourcc, fps, (width, height))

    frame_index = 0
    aggregate_counts: dict[str, int] = {}
    object_records: dict[str, dict[str, Any]] = {}

    try:
        with tqdm(total=total_frames if total_frames > 0 else None, desc="Processing video", unit="frame") as progress:
            while True:
                ok, frame = capture.read()
                if not ok:
                    break

                rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

                try:
                    detections = detector.predict(rgb_frame)
                except RFDETRAdapterError as exc:
                    return {"success": False, "message": str(exc), "frames_processed": frame_index}

                if tracker:
                    detections = tracker.update(detections)
                    _update_object_records(object_records, detections, frame_index)
                    overlay_counts = count_objects(object_records.values())
                else:
                    frame_counts = count_objects(detections)
                    aggregate_counts = merge_counts(aggregate_counts, frame_counts)
                    overlay_counts = frame_counts

                if writer:
                    writer.write(draw_detections(frame, detections, overlay_counts))

                frame_index += 1
                progress.update(1)
    finally:
        capture.release()
        if writer:
            writer.release()

    counts = count_objects(object_records.values()) if tracker else aggregate_counts
    objects = list(object_records.values()) if tracker else []

    report_path: Path | None = None
    report = build_report(
        source=str(input_path),
        use_case=config.use_case,
        frames_processed=frame_index,
        objects=objects,
        counts=counts,
    )
    if config.save_json:
        report_path = write_json(output_dir / f"{input_path.stem}_{config.use_case}_report.json", report)

    if frame_index == 0:
        return {"success": False, "message": f"No frames were read from video: {input_path}"}

    return {
        "success": True,
        "message": "Video pipeline completed.",
        "annotated_video": str(video_path) if video_path else None,
        "json_report": str(report_path) if report_path else None,
        "frames_processed": frame_index,
        "counts": counts,
    }


def _update_object_records(
    records: dict[str, dict[str, Any]],
    detections: list[dict[str, Any]],
    frame_index: int,
) -> None:
    for detection in detections:
        object_id = str(detection.get("id", "object"))
        confidence = float(detection.get("confidence", 0.0))
        if object_id not in records:
            records[object_id] = {
                "id": object_id,
                "label": str(detection.get("label", "object")),
                "confidence": confidence,
                "first_seen_frame": frame_index,
                "last_seen_frame": frame_index,
            }
        else:
            records[object_id]["confidence"] = max(float(records[object_id]["confidence"]), confidence)
            records[object_id]["last_seen_frame"] = frame_index
