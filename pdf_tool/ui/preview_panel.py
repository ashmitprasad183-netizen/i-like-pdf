import io
import os
import threading
import customtkinter as ctk
from tkinter import ttk
from PIL import Image, ImageTk

from pdf_tool.core.previewer import Previewer
from pdf_tool.utils.file_dialogs import ask_open_pdf
from pdf_tool.utils.logger import StatusBus
from pdf_tool.utils.config import AppConfig


class PreviewPanel(ctk.CTkFrame):
    def __init__(self, master, status_bus: StatusBus, config: AppConfig):
        super().__init__(master)
        self.status_bus = status_bus
        self.config = config
        self.input_file: str = ""
        self._images_tk = []
        self._build()

    def _build(self) -> None:
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        top = ctk.CTkFrame(self)
        top.grid(row=0, column=0, sticky="ew")
        btn_open = ctk.CTkButton(top, text="Open PDF", command=self._open)
        btn_open.pack(side="left", padx=5, pady=5)

        self.meta_var = ctk.StringVar(value="No file")
        meta = ctk.CTkLabel(top, textvariable=self.meta_var)
        meta.pack(side="left", padx=10)

        self.canvas = ctk.CTkScrollableFrame(self)
        self.canvas.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)

    def _open(self) -> None:
        path = ask_open_pdf()
        if not path:
            return
        self.input_file = path
        self._render()

    def _render(self) -> None:
    def task():
        try:
            prev = Previewer()
            # If self.input_files is a list of selected files, else make it a list with the single file
            files = getattr(self, "input_files", [self.input_file])
            meta_strings = []
            thumbs = []
            for file in files:
                meta = prev.get_metadata(file)
                meta_strings.append(f"{os.path.basename(file)} — {meta.pages} pages")
                # Only render and take the first page's thumbnail
                file_thumbs = prev.render_thumbnails(file)
                if file_thumbs:
                    thumbs.append(file_thumbs[0])
            self.meta_var.set("\n".join(meta_strings))
            self._show_thumbs(thumbs)
            self.status_bus.publish("Previews ready")
        except Exception as e:
            self.status_bus.publish(f"Error: {e}")
    threading.Thread(target=task, daemon=True).start()

def _show_thumbs(self, pil_images):
    for w in self.canvas.winfo_children():
        w.destroy()
    self._images_tk.clear()
    for i, img in enumerate(pil_images, start=1):
        tkimg = ImageTk.PhotoImage(img)
        self._images_tk.append(tkimg)
        lbl = ctk.CTkLabel(self.canvas, image=tkimg, text=f"File {i} (Page 1)", compound="top")
        lbl.pack(padx=6, pady=6)

    def _show_thumbs(self, pil_images):
        for w in self.canvas.winfo_children():
            w.destroy()
        self._images_tk.clear()
        for i, img in enumerate(pil_images, start=1):
            tkimg = ImageTk.PhotoImage(img)
            self._images_tk.append(tkimg)
            lbl = ctk.CTkLabel(self.canvas, image=tkimg, text=f"Page {i}", compound="top")
            lbl.pack(padx=6, pady=6)


