# import pypdf
# import pytesseract
# import PIL


# print("pypdf version:", pypdf.__version__)
# print("pytesseract version:", pytesseract.__version__)
# print("PIL version:", PIL.__version__)

# print(dir(pypdf))
# print(dir(pytesseract))
# print(dir(PIL))


import argparse
from pathlib import Path

from pypdf import PdfReader


parser = argparse.ArgumentParser(description="Extract text from a PDF.")
parser.add_argument(
    "pdf_path",
    nargs="?",
    type=Path,
    default=Path(__file__).resolve().parent / "Sample.pdf" / "sample.pdf",
    help="PDF to read (defaults to Sample.pdf/sample.pdf)",
)
args = parser.parse_args()

reader = PdfReader(args.pdf_path)
print(len(reader.pages))

for page_number, page in enumerate(reader.pages, start=1):
    print(f"--- Page {page_number} ---")
    print(page.extract_text() or "")