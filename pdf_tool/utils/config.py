import json
import os
from dataclasses import dataclass, asdict
from typing import Optional


CONFIG_DIR_NAME = ".pdf_tool"
CONFIG_FILE_NAME = "config.json"


def _get_config_dir() -> str:
    home = os.path.expanduser("~")
    config_dir = os.path.join(home, CONFIG_DIR_NAME)
    os.makedirs(config_dir, exist_ok=True)
    return config_dir


def _get_config_path() -> str:
    return os.path.join(_get_config_dir(), CONFIG_FILE_NAME)


@dataclass
class AppConfig:
    default_output_dir: Optional[str] = None
    appearance_mode: Optional[str] = None  # "Light" | "Dark" | "System"

    @staticmethod
    def load() -> "AppConfig":
        path = _get_config_path()
        if not os.path.exists(path):
            return AppConfig()
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return AppConfig(**data)
        except Exception:
            return AppConfig()

    def save(self) -> None:
        path = _get_config_path()
        with open(path, "w", encoding="utf-8") as f:
            json.dump(asdict(self), f, indent=2)


