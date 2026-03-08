"""Resize, normalize, and convert images to model-compatible tensors. Uses TensorFlow/Keras."""

import cv2
import numpy as np
import tensorflow as tf
from keras.applications.efficientnet import preprocess_input as efficientnet_preprocess


class ImageProcessor:
    """Resizes images, normalizes pixel values, and converts to tf.Tensor."""

    def __init__(self, config) -> None:
        model_cfg = config.get("model") or {}
        preproc_cfg = config.get("preprocessing") or {}
        self._input_size = int(model_cfg.get("input_size", 224))
        self._use_model_preprocessing = bool(preproc_cfg.get("use_model_preprocessing", False))

    def resize(self, image: "CroppedImage") -> "Image":
        """Convert BGR to RGB and resize to (input_size, input_size). Input is NumPy array (OpenCV BGR)."""
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        resized = cv2.resize(rgb, (self._input_size, self._input_size))
        return resized

    def normalize(self, image: "Image") -> "Image":
        """Normalize pixel values: EfficientNet preprocessing if enabled, else scale to [0, 1]."""
        if self._use_model_preprocessing:
            return efficientnet_preprocess(np.copy(image))
        return image.astype(np.float32) / 255.0

    def to_tensor(self, image: "Image") -> tf.Tensor:
        """Add batch dimension and convert to tf.Tensor."""
        expanded = np.expand_dims(image, axis=0)
        return tf.convert_to_tensor(expanded, dtype=tf.float32)

    def preprocess(self, image: "CroppedImage") -> tf.Tensor:
        """Full pipeline: resize -> normalize -> to_tensor. Returns tf.Tensor with batch size 1."""
        resized = self.resize(image)
        normalized = self.normalize(resized)
        return self.to_tensor(normalized)
