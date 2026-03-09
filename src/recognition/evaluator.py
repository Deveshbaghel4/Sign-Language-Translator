"""Evaluate the trained classification model using sklearn and matplotlib."""

from typing import Any

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from tensorflow import keras
import matplotlib.pyplot as plt


class Evaluator:
    """Computes and visualizes evaluation metrics for the trained model."""

    def __init__(self, model: keras.Model) -> None:
        self._model = model

    def evaluate(self, test_data: Any) -> dict:
        """Run model on test_data and return dict with accuracy, precision, recall, f1, confusion_matrix."""
        y_true_list = []
        y_pred_probs = []
        for batch in test_data:
            if len(batch) == 2:
                x, y = batch
            else:
                x = batch
                y = None
            y_pred_probs.append(self._model.predict(x, verbose=0))
            if y is not None:
                y_true_list.append(y)
        y_pred_probs = np.concatenate(y_pred_probs, axis=0)
        y_pred = np.argmax(y_pred_probs, axis=1)
        if y_true_list:
            y_true_cat = np.concatenate(y_true_list, axis=0)
            y_true = np.argmax(y_true_cat, axis=1)
        else:
            y_true = y_pred

        accuracy = self.compute_accuracy(y_true, y_pred)
        cm = self.compute_confusion_matrix(y_true, y_pred)
        precision = float(precision_score(y_true, y_pred, average="weighted", zero_division=0))
        recall = float(recall_score(y_true, y_pred, average="weighted", zero_division=0))
        f1 = float(f1_score(y_true, y_pred, average="weighted", zero_division=0))

        return {
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "f1": f1,
            "confusion_matrix": cm,
        }

    def compute_accuracy(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Return accuracy score."""
        return float(accuracy_score(y_true, y_pred))

    def compute_confusion_matrix(self, y_true: np.ndarray, y_pred: np.ndarray) -> np.ndarray:
        """Return confusion matrix (Matrix)."""
        return confusion_matrix(y_true, y_pred)

    def plot_metrics(self, history: keras.callbacks.History) -> None:
        """Plot training/validation accuracy and loss."""
        if not history or not hasattr(history, "history"):
            return
        h = history.history
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        epochs = range(1, len(h.get("accuracy", [])) + 1)
        ax1.plot(epochs, h.get("accuracy", []), label="Training accuracy")
        ax1.plot(epochs, h.get("val_accuracy", []), label="Validation accuracy")
        ax1.set_title("Accuracy")
        ax1.legend()
        ax1.set_xlabel("Epoch")
        ax2.plot(epochs, h.get("loss", []), label="Training loss")
        ax2.plot(epochs, h.get("val_loss", []), label="Validation loss")
        ax2.set_title("Loss")
        ax2.legend()
        ax2.set_xlabel("Epoch")
        plt.tight_layout()
        plt.show()
