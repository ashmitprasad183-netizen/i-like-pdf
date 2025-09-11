import os
from typing import Optional
from pypdf import PdfReader, PdfWriter


class Compressor:
    def compress(self, input_file: str, output_file: str, quality: int = 75) -> None:
        # Note: pypdf doesn't recompress images. This is a placeholder that
        # drops metadata and incremental updates to reduce size somewhat.
        reader = PdfReader(input_file)
        writer = PdfWriter()
        for page in reader.pages:
            writer.add_page(page)
        # Remove metadata
        writer.add_metadata({})
        with open(output_file, "wb") as f_out:
            writer.write(f_out)

    @staticmethod
    def file_size(path: str) -> Optional[int]:
        try:
            return os.path.getsize(path)
        except OSError:
            return None


