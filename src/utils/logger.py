"""Standardized logging to a directory. No dependencies on other project modules."""

import logging
import os


class Logger:
    """Writes log messages to a file and console in the given directory."""

    def __init__(self, log_dir: str) -> None:
        """Configure logging to write to a file under log_dir and to console."""
        self._log_dir = log_dir
        os.makedirs(log_dir, exist_ok=True)

        log_path = os.path.join(log_dir, "app.log")

        self._logger = logging.getLogger("sign_language_translator")
        self._logger.setLevel(logging.DEBUG)
        self._logger.handlers.clear()

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        # File handler
        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        self._logger.addHandler(file_handler)

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(formatter)
        self._logger.addHandler(console_handler)

    def info(self, message: str) -> None:
        self._logger.info(message)

    def warning(self, message: str) -> None:
        self._logger.warning(message)

    def error(self, message: str) -> None:
        self._logger.error(message)

    def debug(self, message: str) -> None:
        self._logger.debug(message)