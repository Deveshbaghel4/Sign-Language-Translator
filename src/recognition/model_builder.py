"""Build and configure classification models for static gesture recognition."""

import os
from typing import Any

import tensorflow as tf
from tensorflow.keras import layers, models, optimizers, losses
from tensorflow.keras.applications import EfficientNetB0


class ModelBuilder:
    """Constructs and compiles models based on configuration."""

    def __init__(self, config: dict[str, Any]) -> None:
        self._config = config or {}
        model_cfg = self._config.get("model") or {}
        self._model_type: str = str(model_cfg.get("type", "scratch")).lower()
        self._num_classes: int = int(model_cfg.get("num_classes", 0))
        self._input_size: int = int(model_cfg.get("input_size", 224))

    def build_model(self) -> tf.keras.Model:
        """Build a model according to the configured model type."""
        if self._model_type == "scratch":
            model = self._build_scratch_cnn()
        elif self._model_type == "efficientnet":
            model = self._build_efficientnet_b0()
        else:
            raise ValueError(f"Unsupported model type: {self._model_type!r}")
        return model

    def compile_model(self, model: tf.keras.Model) -> tf.keras.Model:
        """Compile the given model with standard settings."""
        optimizer = optimizers.Adam()
        loss = losses.CategoricalCrossentropy()
        model.compile(optimizer=optimizer, loss=loss, metrics=["accuracy"])
        return model

    def load_weights(self, model: tf.keras.Model, path: str) -> tf.keras.Model:
        """Load model weights from the given path if it exists."""
        if path and os.path.exists(path):
            model.load_weights(path)
        return model

    def save_model(self, model: tf.keras.Model, path: str) -> None:
        """Save the full model to the given path."""
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        model.save(path)

    # Internal helpers (not part of the public interface)

    def _build_scratch_cnn(self) -> tf.keras.Model:
        """Build the baseline scratch CNN architecture."""
        input_shape = (self._input_size, self._input_size, 3)
        inputs = layers.Input(shape=input_shape)

        # Block 1
        x = layers.Conv2D(32, (3, 3), activation="relu", padding="same")(inputs)
        x = layers.BatchNormalization()(x)
        x = layers.Conv2D(32, (3, 3), activation="relu", padding="same")(x)
        x = layers.MaxPooling2D()(x)
        x = layers.Dropout(0.25)(x)

        # Block 2
        x = layers.Conv2D(64, (3, 3), activation="relu", padding="same")(x)
        x = layers.BatchNormalization()(x)
        x = layers.Conv2D(64, (3, 3), activation="relu", padding="same")(x)
        x = layers.MaxPooling2D()(x)
        x = layers.Dropout(0.25)(x)

        # Block 3
        x = layers.Conv2D(128, (3, 3), activation="relu", padding="same")(x)
        x = layers.BatchNormalization()(x)
        x = layers.Conv2D(128, (3, 3), activation="relu", padding="same")(x)
        x = layers.MaxPooling2D()(x)
        x = layers.Dropout(0.30)(x)

        # Block 4
        x = layers.Conv2D(256, (3, 3), activation="relu", padding="same")(x)
        x = layers.BatchNormalization()(x)
        x = layers.MaxPooling2D()(x)
        x = layers.Dropout(0.40)(x)

        # Classifier
        x = layers.Flatten()(x)
        x = layers.Dense(256, activation="relu")(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dropout(0.50)(x)
        outputs = layers.Dense(self._num_classes, activation="softmax")(x)

        model = models.Model(inputs=inputs, outputs=outputs, name="scratch_cnn_classifier")
        return model

    def _build_efficientnet_b0(self) -> tf.keras.Model:
        """Build the EfficientNetB0-based transfer learning model."""
        input_shape = (self._input_size, self._input_size, 3)
        base_model = EfficientNetB0(
            include_top=False,
            weights="imagenet",
            input_shape=input_shape,
        )
        base_model.trainable = False

        x = base_model.output
        x = layers.GlobalAveragePooling2D()(x)
        x = layers.Dense(256, activation="relu")(x)
        x = layers.Dropout(0.5)(x)
        outputs = layers.Dense(self._num_classes, activation="softmax")(x)

        model = models.Model(inputs=base_model.input, outputs=outputs, name="efficientnetb0_classifier")
        return model

