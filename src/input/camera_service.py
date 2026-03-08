"""Webcam access management using OpenCV."""

from typing import Optional, Tuple

import cv2
import numpy as np


class CameraService:
    """Manages webcam lifecycle and frame capture."""

    def __init__(self, camera_index: int, resolution: tuple) -> None:
        self._camera_index: int = camera_index
        self._resolution: Tuple[int, int] = (int(resolution[0]), int(resolution[1]))
        self._capture: Optional[cv2.VideoCapture] = None

    def start(self) -> None:
        """Initialize the camera and apply resolution settings."""
        if self._capture is not None:
            self.release()

        self._capture = cv2.VideoCapture(self._camera_index)
        width, height = self._resolution
        self._capture.set(cv2.CAP_PROP_FRAME_WIDTH, float(width))
        self._capture.set(cv2.CAP_PROP_FRAME_HEIGHT, float(height))

    def read_frame(self):
        """Read a single frame from the camera. Returns a NumPy array or None on failure."""
        if not self.is_open():
            return None
        ret, frame = self._capture.read()
        if not ret:
            return None
        return frame

    def is_open(self) -> bool:
        """Return True if the camera is currently open."""
        return self._capture is not None and bool(self._capture.isOpened())

    def stop(self) -> None:
        """Stop frame capture."""
        self.release()

    def release(self) -> None:
        """Release the underlying camera resource."""
        if self._capture is not None:
            self._capture.release()
            self._capture = None

