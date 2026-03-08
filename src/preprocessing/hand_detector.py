"""Hand region detection using MediaPipe Hands."""

from typing import Any, Optional, Tuple

import cv2
import mediapipe as mp
import numpy as np


class HandDetector:
    """Detects hand region and returns cropped OpenCV images."""

    def __init__(self, config: Any) -> None:
        preprocessing_cfg = (config or {}).get("preprocessing") or {}
        hand_cfg = preprocessing_cfg.get("hand_detection") or {}

        max_num_hands = int(hand_cfg.get("max_num_hands", 1))
        min_detection_confidence = float(hand_cfg.get("min_detection_confidence", 0.5))
        min_tracking_confidence = float(hand_cfg.get("min_tracking_confidence", 0.5))

        self._mp_hands = mp.solutions.hands
        self._hands = self._mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    def detect(self, frame) -> Optional[np.ndarray]:
        """Detect hand and return cropped BGR image, or None if no hand detected."""
        bbox = self.get_bounding_box(frame)
        if bbox is None:
            return None

        x_min, y_min, x_max, y_max = bbox
        cropped = frame[y_min:y_max, x_min:x_max]
        if cropped.size == 0:
            return None
        return cropped

    def get_bounding_box(self, frame) -> Optional[Tuple[int, int, int, int]]:
        """Return (x_min, y_min, x_max, y_max) for the first detected hand, or None."""
        if frame is None or frame.size == 0:
            return None

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self._hands.process(rgb)
        if not results.multi_hand_landmarks:
            return None

        landmarks = results.multi_hand_landmarks[0]
        height, width, _ = frame.shape

        xs = [lm.x * width for lm in landmarks.landmark]
        ys = [lm.y * height for lm in landmarks.landmark]

        padding = 20

        x_min = max(int(min(xs)) - padding, 0)
        y_min = max(int(min(ys)) - padding, 0)
        x_max = min(int(max(xs)) + padding, width - 1)
        y_max = min(int(max(ys)) + padding, height - 1)

        if x_max <= x_min or y_max <= y_min:
            return None

        return x_min, y_min, x_max, y_max

