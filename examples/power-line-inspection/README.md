# Power Line Inspection Demo

RF-DETR is developed by Roboflow. This demo shows how to structure a power line and infrastructure review workflow around RF-DETR.

## What this demo does

Processes drone inspection media, runs detections through the RF-DETR adapter, annotates visible infrastructure components, and writes reports.

## Expected input

Drone footage or images of poles, cables, towers, substations, or related infrastructure.

## Example command

```bash
python scripts/run_demo.py --input assets/power_line_sample.mp4 --use-case power-line-inspection --save-json --save-video
```

## Expected output

- Annotated inspection media
- JSON report with component detections and counts

## Limitations

Operational infrastructure inspection needs expert review, safety procedures, geospatial context, and validated models for target defect classes.

## Next steps

- Add geospatial metadata
- Add vegetation clearance zones
- Add review status and issue severity fields

