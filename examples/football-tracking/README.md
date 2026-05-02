# Football Tracking Demo

RF-DETR is developed by Roboflow. This demo shows how to structure a sports tracking workflow around RF-DETR.

## What this demo does

Processes match or training footage, runs player/object detection through the RF-DETR adapter, assigns temporary demo IDs, and exports annotated footage.

## Expected input

Match, training, tactical camera, or permitted drone footage where players are visible.

## Example command

```bash
python scripts/run_demo.py --input assets/football_sample.mp4 --use-case football-tracking --tracking --save-json --save-video
```

## Expected output

- Annotated video with boxes, labels, confidences, and temporary IDs
- JSON report with object records and counts

## Limitations

This demo does not solve player identity, team assignment, ball tracking, camera calibration, or tactical event recognition.

## Next steps

- Train for player, referee, goalkeeper, and ball classes
- Add team color classification
- Add pitch calibration and trajectory export

