"""Load YAML configuration. No dependencies on other project modules."""

import yaml


class ConfigLoader:
    """Loads and provides access to YAML configuration."""

    def __init__(self, config_path: str) -> None:
        self._config_path = config_path
        self._config: dict = {}

    def load(self) -> dict:
        """Load configuration from the YAML file. Returns the full config as a dict."""
        with open(self._config_path, "r", encoding="utf-8") as f:
            self._config = yaml.safe_load(f)
        if self._config is None:
            self._config = {}
        return self._config

    def get(self, key: str):
        """Return the value for the given key. Supports dotted keys for nested access."""
        keys = key.split(".")
        value = self._config
        for k in keys:
            value = value.get(k) if isinstance(value, dict) else None
            if value is None:
                break
        return value
