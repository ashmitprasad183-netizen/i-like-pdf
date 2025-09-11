import os
import pytest
from pypdf import PdfWriter
from pdf_tool.core.previewer import Previewer


def _make_pdf(path: str, pages: int = 2) -> None:
    w = PdfWriter()
    for _ in range(pages):
        w.add_blank_page(width=200, height=200)
    with open(path, "wb") as f:
        w.write(f)


def test_metadata(tmp_path):
    src = tmp_path / "src.pdf"
    _make_pdf(str(src))
    meta = Previewer().get_metadata(str(src))
    assert meta.pages == 2


@pytest.mark.optionalhook
def test_thumbnails(tmp_path):
    src = tmp_path / "src.pdf"
    _make_pdf(str(src))
    thumbs = Previewer().render_thumbnails(str(src))
    # If PyMuPDF not installed, thumbs can be empty; the call shouldn't crash
    assert isinstance(thumbs, list)


