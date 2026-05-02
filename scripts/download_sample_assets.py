#!/usr/bin/env python
from __future__ import annotations

from pathlib import Path


ASSETS_README = """# Sample assets

This starter kit does not download copyrighted videos or datasets.

Put your own test images or videos here, for example:

- assets/sample.mp4
- assets/sample.jpg

Use media you own, media with clear redistribution rights, or internal evaluation footage you are allowed to process.

RF-DETR is developed by Roboflow:
https://github.com/roboflow/rf-detr
"""


def main() -> int:
    project_root = Path(__file__).resolve().parents[1]
    assets_dir = project_root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    readme_path = assets_dir / "README.md"
    readme_path.write_text(ASSETS_README, encoding="utf-8")

    print("No copyrighted sample assets were downloaded.")
    print("Place your own sample image/video into assets/ or pass --input path/to/file.")
    print(f"Wrote placeholder instructions to {readme_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

