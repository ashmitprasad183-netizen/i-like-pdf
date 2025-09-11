import os
import threading
import customtkinter as ctk
from typing import List

from pdf_tool.core.merger import Merger
from pdf_tool.utils.file_dialogs import ask_open_pdfs, ask_save_pdf
from pdf_tool.utils.logger import StatusBus
from pdf_tool.utils.config import AppConfig


class MergePanel(ctk.CTkFrame):
    def __init__(self, master, status_bus: StatusBus, config: AppConfig):
        super().__init__(master)
        self.status_bus = status_bus
        self.config = config
        self._files: List[str] = []
        self._build()

    def _build(self) -> None:
        self.grid_columnconfigure(1, weight=1)

        btn_add = ctk.CTkButton(self, text="Add PDFs", command=self._add_files)
        btn_up = ctk.CTkButton(self, text="▲", width=40, command=lambda: self._move(-1))
        btn_down = ctk.CTkButton(self, text="▼", width=40, command=lambda: self._move(1))
        btn_merge = ctk.CTkButton(self, text="Merge", command=self._merge)

        btn_add.grid(row=0, column=0, padx=5, pady=5)
        btn_up.grid(row=0, column=1, padx=5, pady=5, sticky="w")
        btn_down.grid(row=0, column=1, padx=60, pady=5, sticky="w")
        btn_merge.grid(row=0, column=2, padx=5, pady=5)

        self.listbox = ctk.CTkTextbox(self, width=400, height=400)
        self.listbox.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")

    def _refresh(self) -> None:
        self.listbox.configure(state="normal")
        self.listbox.delete("1.0", "end")
        for i, f in enumerate(self._files, start=1):
            self.listbox.insert("end", f"{i}. {os.path.basename(f)}\n")
        self.listbox.configure(state="disabled")

    def _add_files(self) -> None:
        files = ask_open_pdfs()
        if not files:
            return
        self._files.extend(files)
        self._refresh()
        self.status_bus.publish(f"Added {len(files)} file(s)")

    def _move(self, delta: int) -> None:
        # Simple move last item for placeholder UX (no selection yet)
        if not self._files:
            return
        idx = len(self._files) - 1
        new_idx = max(0, min(len(self._files) - 1, idx + delta))
        if new_idx == idx:
            return
        self._files[idx], self._files[new_idx] = self._files[new_idx], self._files[idx]
        self._refresh()

    def _merge(self) -> None:
        if not self._files:
            self.status_bus.publish("No files to merge")
            return
        out = ask_save_pdf("merged.pdf")
        if not out:
            return

        def task():
            try:
                self.status_bus.publish("Merging...")
                Merger().merge(self._files, out)
                self.status_bus.publish(f"Saved: {out}")
            except Exception as e:
                self.status_bus.publish(f"Error: {e}")

        threading.Thread(target=task, daemon=True).start()


