"""Visual display of frames and prediction text using OpenCV."""

from typing import Optional

import cv2
import numpy as np


class DisplayService:
    """Handles rendering frames and overlaying prediction text."""

    def __init__(self, window_name: str) -> None:
        self._window_name: str = window_name
        cv2.namedWindow(self._window_name, cv2.WINDOW_NORMAL)

    def render(self, frame, prediction_text: str) -> None:
        """Overlay prediction text on the frame and display it."""
        if frame is None:
            return

        overlay = frame.copy()
        if prediction_text:
            cv2.putText(
                overlay,
                prediction_text,
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2,
                cv2.LINE_AA,
            )
        cv2.imshow(self._window_name, overlay)
        cv2.waitKey(1)

    def show(self, frame) -> None:
        """Display the frame without additional text."""
        if frame is None:
            return
        cv2.imshow(self._window_name, frame)
        cv2.waitKey(1)

    def close(self) -> None:
        """Close the underlying OpenCV window."""
        cv2.destroyWindow(self._window_name)

