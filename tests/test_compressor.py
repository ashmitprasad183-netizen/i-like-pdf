import os
from pypdf import PdfWriter, PdfReader
from pdf_tool.core.compressor import Compressor


def _make_pdf(path: str, pages: int = 2) -> None:
    w = PdfWriter()
    for _ in range(pages):
        w.add_blank_page(width=200, height=200)
    with open(path, "wb") as f:
        w.write(f)


def test_compress(tmp_path):
    src = tmp_path / "src.pdf"
    out = tmp_path / "out.pdf"
    _make_pdf(str(src))
    Compressor().compress(str(src), str(out), 70)
    assert os.path.exists(out)
    assert len(PdfReader(str(out)).pages) == len(PdfReader(str(src)).pages)


