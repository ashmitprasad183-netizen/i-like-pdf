from dataclasses import dataclass
from typing import List, Optional, Tuple


try:
    import fitz  # PyMuPDF
except Exception:  # pragma: no cover - optional dependency
    fitz = None  # type: ignore

try:
    from PIL import Image
except Exception:  # pragma: no cover - optional dependency
    Image = None  # type: ignore


@dataclass
class PdfMetadata:
    title: Optional[str]
    pages: int


class Previewer:
    def get_metadata(self, pdf_path: str) -> PdfMetadata:
        if fitz is None:
            # Fallback without reading metadata beyond pages
            try:
                import pypdf

                reader = pypdf.PdfReader(pdf_path)
                title = None
                if reader.metadata and "/Title" in reader.metadata:
                    title = reader.metadata.get("/Title")
                return PdfMetadata(title=title, pages=len(reader.pages))
            except Exception:
                return PdfMetadata(title=None, pages=0)
        doc = fitz.open(pdf_path)
        title = doc.metadata.get("title") if doc.metadata else None
        pages = doc.page_count
        doc.close()
        return PdfMetadata(title=title, pages=pages)

    def render_thumbnails(self, pdf_path: str, max_size: Tuple[int, int] = (200, 250)) -> List["Image.Image"]:
        images: List["Image.Image"] = []
        if fitz is None or Image is None:
            return images
        doc = fitz.open(pdf_path)
        try:
            for page in doc:
                pix = page.get_pixmap(matrix=fitz.Matrix(1, 1))
                img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                img.thumbnail(max_size)
                images.append(img)
        finally:
            doc.close()
        return images


