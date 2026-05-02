# Solar Panel Inspection Demo

RF-DETR is developed by Roboflow. This demo shows how to structure a solar farm inspection workflow around RF-DETR.

## What this demo does

Processes solar farm imagery, detects configured visual targets through the RF-DETR adapter, draws annotations, and exports counts and reports.

## Expected input

Drone images or videos over solar rows, panel arrays, or inspection routes.

## Example command

```bash
python scripts/run_demo.py --input assets/solar_sample.mp4 --use-case solar-panel-inspection --save-json --save-video
```

## Expected output

- Annotated inspection footage or image
- JSON report with panel/component counts

## Limitations

This demo is not fault diagnosis software. Thermal analysis, electrical measurements, defect taxonomy, and expert review require additional workflow design.

## Next steps

- Add thermal or multispectral metadata
- Add panel row grouping
- Add review status fields for maintenance teams

