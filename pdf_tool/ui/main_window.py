import threading
import customtkinter as ctk
from tkinter import ttk

from pdf_tool.ui.merge_panel import MergePanel
from pdf_tool.ui.split_panel import SplitPanel
from pdf_tool.ui.compress_panel import CompressPanel
from pdf_tool.ui.preview_panel import PreviewPanel
from pdf_tool.ui.settings_panel import SettingsPanel
from pdf_tool.utils.config import AppConfig
from pdf_tool.utils.logger import StatusBus, setup_logger


class MainWindow(ctk.CTk):
    def __init__(self, config: AppConfig) -> None:
        super().__init__()
        self.title("pdf_tool")
        self.geometry("980x640")
        self.minsize(900, 600)

        self.config_model = config
        self.logger = setup_logger()
        self.status_bus = StatusBus()
        self.status_bus.subscribe(self._on_status)

        self._build_layout()
        self._show_panel("merge")

    def _build_layout(self) -> None:
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        navbar = ctk.CTkFrame(self)
        navbar.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 0))
        navbar.grid_columnconfigure((0, 1, 2, 3, 4), weight=1)

        self.btn_merge = ctk.CTkButton(navbar, text="Merge", command=lambda: self._show_panel("merge"))
        self.btn_split = ctk.CTkButton(navbar, text="Split", command=lambda: self._show_panel("split"))
        self.btn_compress = ctk.CTkButton(navbar, text="Compress", command=lambda: self._show_panel("compress"))
        self.btn_preview = ctk.CTkButton(navbar, text="Preview", command=lambda: self._show_panel("preview"))
        self.btn_settings = ctk.CTkButton(navbar, text="Settings", command=lambda: self._show_panel("settings"))

        self.btn_merge.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        self.btn_split.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        self.btn_compress.grid(row=0, column=2, padx=5, pady=5, sticky="ew")
        self.btn_preview.grid(row=0, column=3, padx=5, pady=5, sticky="ew")
        self.btn_settings.grid(row=0, column=4, padx=5, pady=5, sticky="ew")

        self.container = ctk.CTkFrame(self)
        self.container.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.status_var = ctk.StringVar(value="Ready")
        status_bar = ctk.CTkLabel(self, textvariable=self.status_var, anchor="w")
        status_bar.grid(row=2, column=0, sticky="ew", padx=10, pady=(0, 10))

        # Panels
        self.panels = {
            "merge": MergePanel(self.container, self.status_bus, self.config_model),
            "split": SplitPanel(self.container, self.status_bus, self.config_model),
            "compress": CompressPanel(self.container, self.status_bus, self.config_model),
            "preview": PreviewPanel(self.container, self.status_bus, self.config_model),
            "settings": SettingsPanel(self.container, self.status_bus, self.config_model, on_change=self._on_settings_change),
        }
        for p in self.panels.values():
            p.grid(row=0, column=0, sticky="nsew")

    def _show_panel(self, name: str) -> None:
        for key, panel in self.panels.items():
            panel.grid_remove()
        self.panels[name].grid()
        self.status_var.set(f"Viewing {name}")

    def _on_status(self, message: str) -> None:
        self.status_var.set(message)

    def _on_settings_change(self) -> None:
        # Apply appearance immediately
        if self.config_model.appearance_mode:
            ctk.set_appearance_mode(self.config_model.appearance_mode)