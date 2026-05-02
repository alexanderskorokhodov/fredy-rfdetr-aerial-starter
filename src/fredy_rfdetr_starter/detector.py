import importlib
from typing import Any


RFDETR_NOT_AVAILABLE_MESSAGE = (
    "RF-DETR is not installed or the API has changed. Install it from the "
    "official repo and update the adapter in detector.py."
)


class RFDETRAdapterError(RuntimeError):
    """Controlled adapter error for RF-DETR installation/API issues."""


class RFDETRDetector:
    """Lazy adapter around RF-DETR by Roboflow.

    RF-DETR source code is not included in this repository. The only upstream
    API assumptions live here so pipeline code can stay stable if the package
    changes.
    """

    def __init__(self, confidence_threshold: float = 0.5, model_class_name: str = "RFDETRMedium") -> None:
        self.confidence_threshold = confidence_threshold
        self.model_class_name = model_class_name
        self.model: Any | None = None
        self.class_names: Any | None = None

    @staticmethod
    def check_available(model_class_name: str = "RFDETRMedium") -> tuple[bool, str]:
        try:
            rfdetr_module = importlib.import_module("rfdetr")
        except ImportError:
            return False, RFDETR_NOT_AVAILABLE_MESSAGE

        if not hasattr(rfdetr_module, model_class_name):
            return False, RFDETR_NOT_AVAILABLE_MESSAGE

        return True, f"RF-DETR import OK. Found rfdetr.{model_class_name}."

    def load_model(self) -> Any:
        if self.model is not None:
            return self.model

        try:
            rfdetr_module = importlib.import_module("rfdetr")
        except ImportError:
            raise RFDETRAdapterError(RFDETR_NOT_AVAILABLE_MESSAGE) from None

        model_class = getattr(rfdetr_module, self.model_class_name, None)
        if model_class is None:
            raise RFDETRAdapterError(RFDETR_NOT_AVAILABLE_MESSAGE) from None

        try:
            self.model = model_class()
        except Exception as exc:
            raise RFDETRAdapterError(f"{RFDETR_NOT_AVAILABLE_MESSAGE} Model construction failed: {exc}") from None

        self.class_names = self._load_class_names()
        return self.model

    def predict(self, image: Any) -> list[dict[str, Any]]:
        model = self.load_model()

        try:
            raw_detections = model.predict(image, threshold=self.confidence_threshold)
        except TypeError:
            try:
                raw_detections = model.predict(image, confidence=self.confidence_threshold)
            except Exception as exc:
                raise RFDETRAdapterError(f"{RFDETR_NOT_AVAILABLE_MESSAGE} Prediction failed: {exc}") from None
        except Exception as exc:
            raise RFDETRAdapterError(f"{RFDETR_NOT_AVAILABLE_MESSAGE} Prediction failed: {exc}") from None

        return self._normalize_detections(raw_detections)

    def _load_class_names(self) -> Any | None:
        try:
            coco_module = importlib.import_module("rfdetr.assets.coco_classes")
            return getattr(coco_module, "COCO_CLASSES", None)
        except Exception:
            return None

    def _normalize_detections(self, raw_detections: Any) -> list[dict[str, Any]]:
        # TODO: Keep RF-DETR API-specific conversion here if upstream changes.
        if hasattr(raw_detections, "xyxy"):
            boxes = _as_list(raw_detections.xyxy)
            confidences = _as_list(getattr(raw_detections, "confidence", []))
            class_ids = _as_list(getattr(raw_detections, "class_id", []))

            detections: list[dict[str, Any]] = []
            for index, box in enumerate(boxes):
                confidence = confidences[index] if index < len(confidences) else 0.0
                class_id = class_ids[index] if index < len(class_ids) else None
                detections.append(
                    {
                        "label": self._label_from_class_id(class_id),
                        "confidence": float(confidence),
                        "box": _box_to_list(box),
                    }
                )
            return detections

        if isinstance(raw_detections, (list, tuple)):
            detections = []
            for item in raw_detections:
                if not isinstance(item, dict):
                    raise RFDETRAdapterError(
                        f"{RFDETR_NOT_AVAILABLE_MESSAGE} Unsupported detection item returned by RF-DETR."
                    ) from None
                detections.append(
                    {
                        "label": str(item.get("label", "object")),
                        "confidence": float(item.get("confidence", item.get("score", 0.0))),
                        "box": _box_to_list(item.get("box", item.get("bbox", []))),
                    }
                )
            return detections

        raise RFDETRAdapterError(
            f"{RFDETR_NOT_AVAILABLE_MESSAGE} Unsupported detections object returned by RF-DETR."
        ) from None

    def _label_from_class_id(self, class_id: Any) -> str:
        if class_id is None:
            return "object"

        try:
            class_index = int(class_id)
        except (TypeError, ValueError):
            return str(class_id)

        if isinstance(self.class_names, dict):
            return str(self.class_names.get(class_index, f"class_{class_index}"))

        if isinstance(self.class_names, (list, tuple)) and 0 <= class_index < len(self.class_names):
            return str(self.class_names[class_index])

        return f"class_{class_index}"


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if hasattr(value, "tolist"):
        return value.tolist()
    return list(value)


def _box_to_list(box: Any) -> list[float]:
    values = _as_list(box)
    if len(values) != 4:
        raise RFDETRAdapterError(f"{RFDETR_NOT_AVAILABLE_MESSAGE} Expected boxes as [x1, y1, x2, y2].") from None
    return [float(value) for value in values]

