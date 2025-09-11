import os
import threading
import customtkinter as ctk
from typing import List

from pdf_tool.core.splitter import Splitter, parse_ranges
from pdf_tool.utils.file_dialogs import ask_open_pdf, ask_directory
from pdf_tool.utils.logger import StatusBus
from pdf_tool.utils.config import AppConfig


class SplitPanel(ctk.CTkFrame):
    def __init__(self, master, status_bus: StatusBus, config: AppConfig):
        super().__init__(master)
        self.status_bus = status_bus
        self.config = config
        self.input_file: str = ""
        self._build()

    def _build(self) -> None:
        self.grid_columnconfigure(1, weight=1)

        btn_open = ctk.CTkButton(self, text="Open PDF", command=self._open)
        btn_open.grid(row=0, column=0, padx=5, pady=5)

        self.entry_ranges = ctk.CTkEntry(self, placeholder_text="Ranges e.g. 1-3,5,7-9")
        self.entry_ranges.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        btn_split = ctk.CTkButton(self, text="Split", command=self._split)
        btn_split.grid(row=0, column=2, padx=5, pady=5)

        self.output_label = ctk.CTkTextbox(self, width=400, height=400)
        self.output_label.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")
        self.output_label.configure(state="disabled")

    def _open(self) -> None:
        path = ask_open_pdf()
        if path:
            self.input_file = path
            self.status_bus.publish(f"Selected: {os.path.basename(path)}")

    def _split(self) -> None:
        if not self.input_file:
            self.status_bus.publish("Select a PDF first")
            return
        out_dir = ask_directory()
        if not out_dir:
            return
        ranges_text = self.entry_ranges.get().strip() or "1-9999"

        def task():
            try:
                self.status_bus.publish("Splitting...")
                from pypdf import PdfReader

                num_pages = len(PdfReader(self.input_file).pages)
                ranges = parse_ranges(ranges_text, num_pages)
                pattern = os.path.join(out_dir, "split_{index}_{start}-{end}.pdf")
                outputs = Splitter().split_by_ranges(self.input_file, ranges, pattern)
                self._show_outputs(outputs)
                self.status_bus.publish(f"Created {len(outputs)} file(s)")
            except Exception as e:
                self.status_bus.publish(f"Error: {e}")

        threading.Thread(target=task, daemon=True).start()

    def _show_outputs(self, paths: List[str]) -> None:
        self.output_label.configure(state="normal")
        self.output_label.delete("1.0", "end")
        for p in paths:
            self.output_label.insert("end", p + "\n")
        self.output_label.configure(state="disabled")


