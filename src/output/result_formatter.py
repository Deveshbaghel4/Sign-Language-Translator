"""Map class index to label and format prediction output. No dependencies on other project modules."""

import json


class ResultFormatter:
    """Maps numeric class index to alphabet/word and formats output strings."""

    def __init__(self, label_map_path: str) -> None:
        self._label_map_path = label_map_path
        self._labels: dict[int, str] = {}

    def load_labels(self) -> dict:
        """Read the label map from the JSON file. Returns a dict mapping class index (int) to label (str)."""
        with open(self._label_map_path, "r", encoding="utf-8") as f:
            raw = f.read()
        try:
            data = json.loads(raw) if raw.strip() else {}
        except json.JSONDecodeError:
            data = {}
        if isinstance(data, list):
            self._labels = {i: str(v) for i, v in enumerate(data)}
        else:
            self._labels = {int(k): str(v) for k, v in data.items()} if data else {}
        return self._labels

    def format(self, class_index: int) -> str:
        """Return the label string for the given class index."""
        if not self._labels:
            self.load_labels()
        return self._labels.get(class_index, "?")

    def format_with_confidence(self, class_index: int, confidence: float) -> str:
        """Return label and confidence in the form 'LABEL (0.95)'."""
        label = self.format(class_index)
        return f"{label} ({confidence:.2f})"
