import os
import sys

try:
    import customtkinter as ctk
except ImportError as exc:
    raise RuntimeError("customtkinter is required. Install dependencies from requirements.txt") from exc

from pdf_tool.ui.main_window import MainWindow
from pdf_tool.utils.config import AppConfig


def main() -> None:
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    app_config = AppConfig.load()
    if app_config.appearance_mode:
        ctk.set_appearance_mode(app_config.appearance_mode)

    app = MainWindow(app_config)
    app.mainloop()


if __name__ == "__main__":
    main()


