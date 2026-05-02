from pathlib import Path
from typing import Any

import cv2

from .config import PipelineConfig
from .counters import count_objects
from .detector import RFDETRAdapterError, RFDETRDetector
from .tracker import SimpleTracker
from .utils import build_report, detections_to_objects, write_json
from .visualization import draw_detections


def run_image_pipeline(config: PipelineConfig) -> dict[str, Any]:
    input_path = Path(config.input_path)
    if not input_path.exists():
        return {
            "success": False,
            "message": "Input file not found. Put your sample video/image into assets/ or pass --input path/to/file.",
        }

    image = cv2.imread(str(input_path))
    if image is None:
        return {"success": False, "message": f"Could not read image: {input_path}"}

    output_dir = config.ensure_output_dir()
    detector = RFDETRDetector(confidence_threshold=config.confidence_threshold)

    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    try:
        detections = detector.predict(rgb_image)
    except RFDETRAdapterError as exc:
        return {"success": False, "message": str(exc)}

    if config.enable_tracking:
        detections = SimpleTracker().update(detections)

    counts = count_objects(detections)
    annotated = draw_detections(image, detections, counts)

    annotated_path = output_dir / f"{input_path.stem}_{config.use_case}_annotated.jpg"
    cv2.imwrite(str(annotated_path), annotated)

    report_path: Path | None = None
    report = build_report(
        source=str(input_path),
        use_case=config.use_case,
        frames_processed=1,
        objects=detections_to_objects(detections, frame_index=0),
        counts=counts,
    )
    if config.save_json:
        report_path = write_json(output_dir / f"{input_path.stem}_{config.use_case}_report.json", report)

    return {
        "success": True,
        "message": "Image pipeline completed.",
        "annotated_image": str(annotated_path),
        "json_report": str(report_path) if report_path else None,
        "counts": counts,
    }
