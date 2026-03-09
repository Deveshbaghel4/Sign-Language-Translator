"""Train the static gesture classification model using TensorFlow."""

import os
from typing import Any, Tuple

import tensorflow as tf
from tensorflow import keras


class Trainer:
    """Loads data, trains the model, and saves checkpoints."""

    def __init__(self, model: keras.Model, config: Any) -> None:
        self._model = model
        self._config = config or {}
        model_cfg = self._config.get("model") or {}
        train_cfg = self._config.get("training") or {}
        self._input_size = int(model_cfg.get("input_size", 224))
        self._batch_size = int(train_cfg.get("batch_size", 32))
        self._validation_split = float(train_cfg.get("validation_split", 0.2))
        self._epochs = int(train_cfg.get("epochs", 20))
        self._patience = int(train_cfg.get("early_stopping", 5))
        self._checkpoint_dir = str(train_cfg.get("checkpoint_dir", "models/checkpoints"))

    def load_dataset(self, dataset_path: str) -> tf.data.Dataset:
        """Load image dataset from directory (e.g. asl_alphabet_train/) with categorical labels."""
        return keras.preprocessing.image_dataset_from_directory(
            dataset_path,
            image_size=(self._input_size, self._input_size),
            batch_size=self._batch_size,
            label_mode="categorical",
            shuffle=True,
            seed=42,
        )

    def split_dataset(self, dataset: tf.data.Dataset) -> Tuple[tf.data.Dataset, tf.data.Dataset]:
        """Split dataset into train and validation by ratio."""
        n = int(dataset.cardinality())
        if n <= 0:
            n = 1
        train_n = max(1, int((1 - self._validation_split) * n))
        train_data = dataset.take(train_n)
        val_data = dataset.skip(train_n)
        return (train_data, val_data)

    def train(self, train_data: tf.data.Dataset, val_data: tf.data.Dataset) -> keras.callbacks.History:
        """Train the model with augmentation, EarlyStopping, and ModelCheckpoint."""
        augmentation = keras.Sequential(
            [
                keras.layers.RandomRotation(0.1),
                keras.layers.RandomZoom(0.1),
                keras.layers.RandomTranslation(0.1, 0.1),
            ],
            name="trainer_augmentation",
        )

        def augment(x: tf.Tensor, y: tf.Tensor) -> Tuple[tf.Tensor, tf.Tensor]:
            return augmentation(x, training=True), y

        train_data = train_data.map(augment, num_parallel_calls=tf.data.AUTOTUNE).prefetch(tf.data.AUTOTUNE)
        val_data = val_data.prefetch(tf.data.AUTOTUNE)

        os.makedirs(self._checkpoint_dir, exist_ok=True)
        checkpoint_path = os.path.join(self._checkpoint_dir, "best.keras")

        callbacks = [
            keras.callbacks.EarlyStopping(
                monitor="val_loss",
                patience=self._patience,
                restore_best_weights=True,
            ),
            keras.callbacks.ModelCheckpoint(
                checkpoint_path,
                monitor="val_loss",
                save_best_only=True,
            ),
        ]

        return self._model.fit(
            train_data,
            validation_data=val_data,
            epochs=self._epochs,
            callbacks=callbacks,
        )

    def save_checkpoint(self, model: keras.Model, path: str) -> None:
        """Save the full model to the given path."""
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        model.save(path)
