# Architecture

This repository is intentionally small. RF-DETR remains an external dependency developed by Roboflow.

```text
[Image / Video / Drone Footage]
        |
        v
[RF-DETR Adapter]
        |
        v
[Detections]
        |
        v
[Optional Tracker]
        |
        v
[Labels + IDs + Counters]
        |
        v
[Annotated Output + JSON Report]
```

## RF-DETR adapter

The adapter lives in `src/fredy_rfdetr_starter/detector.py`.

It is the only place where this starter kit directly imports `rfdetr`. The import is lazy so the project can still show helpful instructions when RF-DETR is not installed.

The adapter returns normalized detections:

```json
{
  "label": "car",
  "confidence": 0.92,
  "box": [120, 80, 220, 160]
}
```

If the upstream RF-DETR API changes, update the conversion logic in the adapter rather than spreading API-specific assumptions through the pipelines.

## Image pipeline

`src/fredy_rfdetr_starter/image_pipeline.py` loads an image with OpenCV, calls the detector adapter, optionally applies the simple tracker, counts detections by label, writes an annotated image, and optionally writes a JSON report.

OpenCV reads images in BGR order. The pipeline converts frames to RGB before calling RF-DETR and keeps the original BGR image for OpenCV visualization.

## Video pipeline

`src/fredy_rfdetr_starter/video_pipeline.py` opens a video with OpenCV, processes frames with tqdm progress, calls the detector adapter per frame, optionally applies temporary tracking IDs, writes an annotated video when requested, and optionally writes a JSON report.

Each frame is converted from BGR to RGB before detection because the upstream RF-DETR API documents RGB input for NumPy arrays.

## Tracking layer

`src/fredy_rfdetr_starter/tracker.py` contains `SimpleTracker`. It performs basic IoU matching and temporary ID assignment. It is not production tracking.

TODO: Replace or extend this layer with ByteTrack, DeepSORT, or another tracker suitable for the target camera geometry and object motion.

## Counters

`src/fredy_rfdetr_starter/counters.py` contains small helpers for counting detections by label and merging counts.

For video, the current pipeline can count frame observations or approximate unique tracked IDs depending on whether tracking is enabled.

## Visualization

`src/fredy_rfdetr_starter/visualization.py` draws boxes, labels, confidences, optional IDs, and count overlays using OpenCV.

## Reports

Reports are JSON files written under `outputs/` by default. The schema is intentionally simple so it can be adapted for dashboards, CSV exports, data warehouses, or geospatial tools.
