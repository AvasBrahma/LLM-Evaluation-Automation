from pymupdf import open
import re
from typing import List
from pathlib import Path


def extract_paragraphs(pdf_path: str | Path)-> List[str]:
    """Extracts paragraphs from a PDF file and returns them as a list of strings."""
    doc = open(pdf_path)
    paragraphs = []
    for page in doc:
        blocks = page.get_text("blocks")
        blocks= sorted(blocks, key=lambda b: (b[1], b[0]))  # Sort by vertical position, then horizontal position
        for block in blocks:
            text = block[4].strip()
            text = re.sub(r'\s+', ' ', text)  # Replace multiple whitespace with a single space
            if text:  # Only add non-empty paragraphs
                paragraphs.append(text)
    return paragraphs


print(len(extract_paragraphs("../dataFile/pdf/YourEssentialGuidetoCoffee.pdf")))