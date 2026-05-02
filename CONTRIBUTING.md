# Contributing

Pull requests are welcome.

Please follow these rules:

- Preserve attribution to Roboflow and the official RF-DETR repository.
- Do not add copyrighted datasets, videos, images, or sample assets unless you have clear rights to distribute them.
- Keep RF-DETR integration isolated in `src/fredy_rfdetr_starter/detector.py` unless there is a strong reason to change the boundary.
- Explain the use case your PR improves.
- Include a small config, example command, or documentation update when adding a new workflow.
- Keep claims honest: this repo is an experimental starter kit and practical wrapper around RF-DETR by Roboflow.

Before opening a PR, run:

```bash
python scripts/check_install.py
python scripts/run_demo.py --help
```

