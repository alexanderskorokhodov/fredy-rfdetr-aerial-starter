# RF-DETR Aerial Detection Starter Kit

A practical starter kit for turning RF-DETR into aerial monitoring workflows: trees, traffic, sports, solar panels, warehouses, and infrastructure inspection.

> This is not the official RF-DETR repository.  
> RF-DETR is developed by Roboflow.  
> This repository adds practical demos, configs, scripts, and use-case documentation around RF-DETR.  
> Original repository: https://github.com/roboflow/rf-detr

## What this is

This repo is a practical wrapper and demo starter kit around RF-DETR.

It helps you:

- prepare image/video inputs
- run detection through an adapter
- optionally attach simple object tracking
- count detected objects
- export annotated videos/images
- export JSON reports
- understand business use cases for aerial monitoring

## What this is not

- Not the official RF-DETR repo
- Not a new model
- Not a replacement for Roboflow's repo
- Not legal advice
- Not production-ready inspection software out of the box
- Not a guarantee that every RF-DETR model/weight is free for every commercial scenario

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/fredy-rfdetr-aerial-starter.git
cd fredy-rfdetr-aerial-starter

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Install RF-DETR

Please install RF-DETR using the official Roboflow instructions:
https://github.com/roboflow/rf-detr

As of May 2, 2026, the official Roboflow repository documents:

```bash
pip install rfdetr
```

RF-DETR currently requires Python >= 3.10. The official repository also documents source installation from the Roboflow GitHub repo for development builds. Check the upstream README before pinning this in a long-lived project.

Because the RF-DETR package/API may change, this starter kit keeps the detector adapter isolated in:

```text
src/fredy_rfdetr_starter/detector.py
```

## Quickstart

```bash
python scripts/check_install.py
```

```bash
python scripts/run_demo.py --input assets/sample.mp4 --use-case traffic-monitoring --tracking --save-json --save-video
```

If `assets/sample.mp4` does not exist, the script prints a friendly message and exits without a Python stacktrace.

## Use cases

| Use case | Input | Output | Business value |
| --- | --- | --- | --- |
| Tree counting | drone image/video | tree count + boxes | forestry analytics |
| Traffic monitoring | intersection/drone footage | vehicle count + flow | road/city analysis |
| Football tracking | match footage | players + movement | sports analytics |
| Solar inspection | solar farm footage | panel/component detections | maintenance workflow |
| Warehouse inspection | aerial/indoor footage | object counts | inventory/yard monitoring |
| Power line inspection | drone footage | poles/cables/components | infrastructure review |

## Pipeline architecture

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

The included tracker is intentionally simple and is not production tracking. Use it as a placeholder for wiring a workflow together. For serious multi-object tracking, integrate ByteTrack, DeepSORT, or another tracker that fits your target data.

## Example output JSON

```json
{
  "source": "assets/sample.mp4",
  "use_case": "traffic-monitoring",
  "frames_processed": 1200,
  "objects": [
    {
      "id": "vehicle_001",
      "label": "car",
      "confidence": 0.92,
      "first_seen_frame": 12,
      "last_seen_frame": 340
    }
  ],
  "counts": {
    "car": 14,
    "truck": 3,
    "bus": 1
  }
}
```

## License Notes

This repository is a starter kit around RF-DETR.
RF-DETR is developed by Roboflow.
Check the original RF-DETR license before commercial use.
Some model weights or extensions may have separate terms.
Preserve original copyright notices.
This repository does not provide legal advice.

The upstream RF-DETR repository currently states that the open-source `rfdetr` package and Apache-designated model weights are Apache 2.0, while Plus components such as `rfdetr_plus` and RF-DETR-XL / RF-DETR-2XL detection models are licensed under PML 1.0. Verify the current terms in the official repository before distribution or commercial deployment.

## Credits

RF-DETR by Roboflow:
https://github.com/roboflow/rf-detr

This project is not affiliated with Roboflow.

## Roadmap

- Add real sample videos
- Add Colab notebook
- Add ByteTrack/DeepSORT integration
- Add zone-based counting
- Add Streamlit dashboard
- Add CSV/JSON export improvements
- Add drone inspection templates
- Add benchmark examples

