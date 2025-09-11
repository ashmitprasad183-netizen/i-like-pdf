import os
from pypdf import PdfWriter
from pdf_tool.core.splitter import Splitter, parse_ranges


def _make_pdf(path: str, pages: int = 3) -> None:
    w = PdfWriter()
    for _ in range(pages):
        w.add_blank_page(width=200, height=200)
    with open(path, "wb") as f:
        w.write(f)


def test_parse_ranges():
    assert parse_ranges("1-3,5", 10) == [(1, 3), (5, 5)]


def test_split_ranges(tmp_path):
    src = tmp_path / "src.pdf"
    _make_pdf(str(src), 5)
    outputs = Splitter().split_by_ranges(str(src), [(1, 2), (3, 5)], str(tmp_path / "out_{index}_{start}-{end}.pdf"))
    assert len(outputs) == 2
    for p in outputs:
        assert os.path.exists(p)


