from tkinter import filedialog
from typing import List, Optional


def ask_open_pdfs() -> List[str]:
    return list(
        filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf")],
        )
    )


def ask_open_pdf() -> Optional[str]:
    path = filedialog.askopenfilename(
        title="Select a PDF file",
        filetypes=[("PDF files", "*.pdf")],
    )
    return path or None


def ask_save_pdf(initialfile: str = "output.pdf") -> Optional[str]:
    path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        initialfile=initialfile,
        filetypes=[("PDF files", "*.pdf")],
    )
    return path or None


def ask_directory() -> Optional[str]:
    path = filedialog.askdirectory(title="Select output folder")
    return path or None


