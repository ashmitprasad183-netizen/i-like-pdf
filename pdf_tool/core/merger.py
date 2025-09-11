from typing import List
from pypdf import PdfWriter


class Merger:
    def merge(self, input_files: List[str], output_file: str) -> None:
        merger = PdfWriter()
        for path in input_files:
            merger.append(path)
        with open(output_file, "wb") as f_out:
            merger.write(f_out)
        merger.close()


