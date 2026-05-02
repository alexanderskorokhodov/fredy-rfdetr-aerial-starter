# Warehouse Inspection Demo

RF-DETR is developed by Roboflow. This demo shows how to structure a warehouse or yard inspection workflow around RF-DETR.

## What this demo does

Processes aerial, elevated, indoor, or yard footage, detects configured inventory or equipment classes, and exports annotated outputs and counts.

## Expected input

Images or videos from warehouses, yards, loading docks, storage lots, or elevated inspection cameras.

## Example command

```bash
python scripts/run_demo.py --input assets/warehouse_sample.mp4 --use-case warehouse-inspection --tracking --save-json --save-video
```

## Expected output

- Annotated video or image in `outputs/`
- JSON report with object counts and temporary tracked records when tracking is enabled

## Limitations

Inventory reconciliation, SKU matching, site-specific labels, and occlusion handling require additional application logic.

## Next steps

- Add site-specific labels
- Add location zones
- Export CSV rows for inventory review

