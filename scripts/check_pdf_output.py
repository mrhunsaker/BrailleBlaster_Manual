#!/usr/bin/env python3
"""Validate the generated training PDF before it is published as an artifact.

This checks file integrity and text extraction. It does not validate visual
layout, braille output, application behavior, or screen-reader usability.
"""
from pathlib import Path
import re
import subprocess
import sys

MIN_PAGES = 10
MIN_TEXT_CHARACTERS = 15000
REQUIRED_SECTIONS = (
    "BrailleBlaster Click-by-Click Training Guide",
    "Accessibility and navigation conventions",
    "Unit 1",
    "Unit 5",
    "Labs and capstone workflows",
    "Verification register",
)


def run(command):
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    return result.stdout


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: check_pdf_output.py PATH_TO_PDF")

    pdf = Path(sys.argv[1])
    if not pdf.is_file() or pdf.stat().st_size == 0:
        raise SystemExit(f"PDF is missing or empty: {pdf}")

    with pdf.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise SystemExit(f"Output does not have a PDF signature: {pdf}")

    info = run(["pdfinfo", str(pdf)])
    pages_match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.M)
    if not pages_match:
        raise SystemExit("pdfinfo did not report a page count.")
    pages = int(pages_match.group(1))
    if pages < MIN_PAGES:
        raise SystemExit(f"PDF has only {pages} pages; expected at least {MIN_PAGES}.")

    extracted = run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"])
    normalized = re.sub(r"\s+", " ", extracted).casefold()
    if len(normalized) < MIN_TEXT_CHARACTERS:
        raise SystemExit(
            f"PDF text extraction returned only {len(normalized)} characters; "
            f"expected at least {MIN_TEXT_CHARACTERS}."
        )

    missing = [section for section in REQUIRED_SECTIONS if section.casefold() not in normalized]
    if missing:
        raise SystemExit("PDF text is missing required section text: " + ", ".join(missing))

    print(
        f"PDF output passed: {pages} pages, {len(normalized)} extracted text "
        f"characters, and all {len(REQUIRED_SECTIONS)} required section markers."
    )
    print("Note: this automated check does not replace visual, braille, or screen-reader review.")


if __name__ == "__main__":
    main()
