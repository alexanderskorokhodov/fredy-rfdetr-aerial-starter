#!/usr/bin/env python
from __future__ import annotations

import argparse
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run an aerial detection demo through the RF-DETR adapter.",
    )
    parser.add_argument("--input", required=True, help="Path to an image or video file.")
    parser.add_argument("--use-case", default="traffic-monitoring", help="Use-case slug for output names.")
    parser.add_argument("--output-dir", default="outputs", help="Directory for annotated outputs and reports.")
    parser.add_argument("--confidence", type=float, default=0.5, help="Detection confidence threshold.")
    parser.add_argument("--tracking", action="store_true", help="Enable simple demo tracking.")
    parser.add_argument("--save-json", action="store_true", help="Write a JSON report.")
    parser.add_argument("--save-video", action="store_true", help="Write an annotated video for video inputs.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path = Path(args.input)

    if not input_path.exists():
        print("Input file not found. Put your sample video/image into assets/ or pass --input path/to/file.")
        return 1

    try:
        from fredy_rfdetr_starter.config import PipelineConfig
        from fredy_rfdetr_starter.image_pipeline import run_image_pipeline
        from fredy_rfdetr_starter.utils import is_image_file, is_video_file
        from fredy_rfdetr_starter.video_pipeline import run_video_pipeline
    except ModuleNotFoundError as exc:
        print(f"Missing dependency: {exc.name}. Run: pip install -r requirements.txt")
        return 1

    config = PipelineConfig(
        input_path=input_path,
        output_dir=Path(args.output_dir),
        use_case=args.use_case,
        confidence_threshold=args.confidence,
        enable_tracking=args.tracking,
        save_json=args.save_json,
        save_video=args.save_video,
    )

    if is_image_file(input_path):
        result = run_image_pipeline(config)
    elif is_video_file(input_path):
        result = run_video_pipeline(config)
    else:
        print(f"Unsupported input extension: {input_path.suffix}")
        print("Supported images: .jpg, .jpeg, .png, .bmp, .tif, .tiff, .webp")
        print("Supported videos: .mp4, .mov, .avi, .mkv, .webm, .m4v")
        return 1

    print(result.get("message", "Done."))
    if result.get("annotated_image"):
        print(f"Annotated image: {result['annotated_image']}")
    if result.get("annotated_video"):
        print(f"Annotated video: {result['annotated_video']}")
    if result.get("json_report"):
        print(f"JSON report: {result['json_report']}")
    if result.get("counts"):
        print(f"Counts: {result['counts']}")

    return 0 if result.get("success") else 1


if __name__ == "__main__":
    raise SystemExit(main())

