import os
import threading
import customtkinter as ctk
from pdf_tool.core.compressor import Compressor
from pdf_tool.utils.file_dialogs import ask_open_pdf, ask_save_pdf
from pdf_tool.utils.logger import StatusBus
from pdf_tool.utils.config import AppConfig


class CompressPanel(ctk.CTkFrame):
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

        self.slider = ctk.CTkSlider(self, from_=30, to=95, number_of_steps=65)
        self.slider.set(75)
        self.slider.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        btn_compress = ctk.CTkButton(self, text="Compress", command=self._compress)
        btn_compress.grid(row=0, column=2, padx=5, pady=5)

        self.info_var = ctk.StringVar(value="")
        info = ctk.CTkLabel(self, textvariable=self.info_var)
        info.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="w")

    def _open(self) -> None:
        path = ask_open_pdf()
        if path:
            self.input_file = path
            size = Compressor.file_size(path)
            self.info_var.set(f"Input: {os.path.basename(path)} ({size} bytes)")
            self.status_bus.publish("Ready to compress")

    def _compress(self) -> None:
        if not self.input_file:
            self.status_bus.publish("Select a PDF first")
            return
        out = ask_save_pdf("compressed.pdf")
        if not out:
            return
        quality = int(self.slider.get())

        def task():
            try:
                self.status_bus.publish("Compressing...")
                before = Compressor.file_size(self.input_file)
                Compressor().compress(self.input_file, out, quality)
                after = Compressor.file_size(out)
                self.info_var.set(f"Before: {before} bytes → After: {after} bytes")
                self.status_bus.publish(f"Saved: {out}")
            except Exception as e:
                self.status_bus.publish(f"Error: {e}")

        threading.Thread(target=task, daemon=True).start()


