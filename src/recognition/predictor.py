"""Model inference utilities for static gesture recognition."""

from typing import Any, List, Tuple

import numpy as np


class Predictor:
    """Runs inference on tensors using a provided model."""

    def __init__(self, model: Any, config: Any) -> None:
        self._model = model
        self._config = config

    def predict(self, tensor: Any) -> tuple:
        """Run inference on a single tensor and return (class_index, confidence_score)."""
        predictions = self._model.predict(tensor, verbose=0)
        vector = np.asarray(predictions)[0]
        class_index = int(np.argmax(vector))
        confidence = float(self.get_confidence(vector))
        return class_index, confidence

    def predict_batch(self, tensors: list) -> list:
        """Run inference on a batch of tensors and return a list of (class_index, confidence_score)."""
        batch_array = np.concatenate([np.asarray(t) for t in tensors], axis=0)
        predictions = self._model.predict(batch_array, verbose=0)
        predictions_array = np.asarray(predictions)

        results: List[Tuple[int, float]] = []
        for vector in predictions_array:
            class_index = int(np.argmax(vector))
            confidence = float(self.get_confidence(vector))
            results.append((class_index, confidence))
        return results

    def get_confidence(self, prediction_vector: Any) -> float:
        """Return the maximum probability from a prediction vector."""
        vector = np.asarray(prediction_vector, dtype=np.float32).ravel()
        if vector.size == 0:
            return 0.0
        return float(vector.max())

