# Tree Counting Demo

RF-DETR is developed by Roboflow. This demo shows how to structure a tree counting workflow around RF-DETR.

## What this demo does

Processes drone image or video input, runs detection through the RF-DETR adapter, draws boxes, and exports counts by label.

## Expected input

Drone images or videos where trees or canopy objects are visible from above.

## Example command

```bash
python scripts/run_demo.py --input assets/tree_sample.mp4 --use-case tree-counting --tracking --save-json --save-video
```

## Expected output

- Annotated image or video in `outputs/`
- JSON report with frame count, object records when tracking is enabled, and counts by label

## Limitations

Dense canopy overlap, shadows, seasonal variation, and flight altitude can affect detection quality. The included tracker is not production tracking.

## Next steps

- Fine-tune or select a model for your tree/canopy labels
- Add geospatial metadata
- Add zone or plot-level aggregation

