## pdf_tool

Minimalist desktop PDF processing tool built with Python 3.9+, CustomTkinter, and pypdf.

### Features
- Merge PDFs (reorder, drag-and-drop via file dialog initially)
- Split PDFs (ranges and selected pages)
- Compress PDFs (basic size reduction)
- Preview PDFs (thumbnails, metadata) via PyMuPDF or Pillow
- Light/Dark mode, status bar, threaded operations

### Requirements
See `requirements.txt`.

### Setup
```bash
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
python main.py
```

### Project Structure
See the repository tree for `pdf_tool/`, `pdf_tool/ui/`, `pdf_tool/core/`, `pdf_tool/utils/`, and `tests/`.

### Notes
- Long-running tasks are dispatched to threads to keep the UI responsive.
- User preferences are saved to a JSON file in the user config directory.
- Preview uses PyMuPDF (`fitz`) if available; falls back to Pillow when feasible.


