# Traffic Monitoring Demo

RF-DETR is developed by Roboflow. This demo shows how to structure a traffic monitoring workflow around RF-DETR.

## What this demo does

Processes intersection, road, drone, or yard footage, runs detection through the RF-DETR adapter, optionally adds temporary IDs, and reports vehicle counts.

## Expected input

Video from an intersection, road segment, parking area, drone survey, or yard camera.

## Example command

```bash
python scripts/run_demo.py --input assets/traffic_sample.mp4 --use-case traffic-monitoring --tracking --save-json --save-video
```

## Expected output

- Annotated video in `outputs/`
- JSON report with counts and tracked object summaries when tracking is enabled

## Limitations

This demo does not include lane logic, zone-based counting, speed estimation, or production-grade multi-object tracking.

## Next steps

- Add entry/exit zones
- Add line crossing counts
- Replace `SimpleTracker` with ByteTrack or DeepSORT

