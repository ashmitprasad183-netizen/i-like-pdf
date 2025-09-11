import customtkinter as ctk
from typing import Callable

from pdf_tool.utils.config import AppConfig
from pdf_tool.utils.logger import StatusBus


class SettingsPanel(ctk.CTkFrame):
    def __init__(self, master, status_bus: StatusBus, config: AppConfig, on_change: Callable[[], None]):
        super().__init__(master)
        self.status_bus = status_bus
        self.config = config
        self.on_change = on_change
        self._build()

    def _build(self) -> None:
        modes = ["System", "Light", "Dark"]
        self.mode_menu = ctk.CTkOptionMenu(self, values=modes, command=self._set_mode)
        self.mode_menu.set(self.config.appearance_mode or "System")
        self.mode_menu.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        save = ctk.CTkButton(self, text="Save Settings", command=self._save)
        save.grid(row=1, column=0, padx=10, pady=10, sticky="w")

    def _set_mode(self, value: str) -> None:
        self.config.appearance_mode = value
        self.on_change()

    def _save(self) -> None:
        self.config.save()
        self.status_bus.publish("Settings saved")


