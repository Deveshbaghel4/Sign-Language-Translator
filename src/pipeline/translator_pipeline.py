"""Runtime inference pipeline orchestration (detection → preprocessing → prediction → formatting)."""

from collections import Counter, deque
from typing import Any, Deque, List, Tuple


class TranslatorPipeline:
    """Orchestrates the static gesture translation pipeline."""

    def __init__(self, detector, processor, predictor, formatter) -> None:
        self._detector = detector
        self._processor = processor
        self._predictor = predictor
        self._formatter = formatter

        # Assumption: predictor was initialized with the global config.
        config = getattr(predictor, "_config", {}) or {}
        inference_cfg = config.get("inference") or {}
        smoothing_window = int(inference_cfg.get("smoothing_window", 1))
        if smoothing_window < 1:
            smoothing_window = 1

        self._smoothing_window: int = smoothing_window
        self._buffer: Deque[Tuple[int, float]] = deque(maxlen=self._smoothing_window)

    def process_frame(self, frame) -> str:
        """Process a single frame and return the smoothed, formatted prediction text."""
        cropped = self._detector.detect(frame)
        if cropped is None:
            return ""

        tensor = self._processor.preprocess(cropped)
        class_index, confidence = self._predictor.predict(tensor)

        self._buffer.append((class_index, confidence))
        if not self._buffer:
            return ""

        labels: List[int] = [c for c, _ in self._buffer]
        majority_label = Counter(labels).most_common(1)[0][0]

        confidences_for_label = [conf for c, conf in self._buffer if c == majority_label]
        if confidences_for_label:
            final_confidence = float(sum(confidences_for_label) / len(confidences_for_label))
        else:
            final_confidence = float(confidence)

        return self._formatter.format_with_confidence(majority_label, final_confidence)

    def run(self) -> None:
        """Placeholder for the real-time loop, which is controlled by the application."""
        return None

    def shutdown(self) -> None:
        """Clean internal resources."""
        self._buffer.clear()
        self._detector = None
        self._processor = None
        self._predictor = None
        self._formatter = None

