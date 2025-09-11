import os
from pypdf import PdfWriter
from pdf_tool.core.merger import Merger


def _make_pdf(path: str, pages: int = 1) -> None:
    w = PdfWriter()
    for _ in range(pages):
        w.add_blank_page(width=200, height=200)
    with open(path, "wb") as f:
        w.write(f)


def test_merge_tmp(tmp_path):
    a = tmp_path / "a.pdf"
    b = tmp_path / "b.pdf"
    out = tmp_path / "out.pdf"
    _make_pdf(str(a), 1)
    _make_pdf(str(b), 2)
    Merger().merge([str(a), str(b)], str(out))
    assert os.path.exists(out)


