#!/usr/bin/env python
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


REQUIRED_MODULES = {
    "cv2": "opencv-python",
    "numpy": "numpy",
    "pydantic": "pydantic",
    "yaml": "pyyaml",
    "tqdm": "tqdm",
}


def main() -> int:
    exit_code = 0
    version = sys.version_info

    print(f"Python: {version.major}.{version.minor}.{version.micro}")
    if version < (3, 10):
        print("ERROR: RF-DETR currently requires Python >= 3.10.")
        exit_code = 1
    else:
        print("Python version: OK")

    print("\nRequired starter-kit dependencies:")
    for module_name, package_name in REQUIRED_MODULES.items():
        if importlib.util.find_spec(module_name) is None:
            print(f"  MISSING: {package_name}")
            exit_code = 1
        else:
            print(f"  OK: {package_name}")

    print("\nRF-DETR adapter check:")
    try:
        from fredy_rfdetr_starter.detector import RFDETRDetector
    except Exception as exc:
        print(f"  ERROR: Could not import starter-kit adapter: {exc}")
        return 1

    available, message = RFDETRDetector.check_available()
    if available:
        print(f"  OK: {message}")
    else:
        print(f"  WARNING: {message}")
        print("  This is not a failure for the starter kit. Install RF-DETR from:")
        print("  https://github.com/roboflow/rf-detr")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())

