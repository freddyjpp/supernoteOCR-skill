#!/usr/bin/env python3
"""Convert a Supernote .note file to PNG pages + a PDF copy, emit metadata as JSON.

Usage:
    convert_note.py <input.note> <output_dir>

Output:
    Writes page_0.png, page_1.png, ... and note.pdf to <output_dir>.
    Prints one JSON line to stdout:
        {"file_id": "F...", "page_count": N,
         "pages": ["<abs_path>", ...], "pdf": "<abs_path>"}

Requires:
    pip install supernotelib   (or `uv tool install supernotelib`)
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path


def check_tool() -> None:
    """Fail fast with a clear message if supernote-tool isn't installed."""
    if shutil.which("supernote-tool") is None:
        sys.stderr.write(
            "error: supernote-tool not found on PATH.\n"
            "install with: pip install supernotelib\n"
        )
        sys.exit(127)


def extract_file_id(note_path: Path) -> str:
    """Read the FILE_ID from the .note header via `supernote-tool analyze`."""
    result = subprocess.run(
        ["supernote-tool", "analyze", str(note_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    meta = json.loads(result.stdout)
    return meta.get("__header__", {}).get("FILE_ID", "")


def convert_pages(note_path: Path, output_dir: Path) -> list[Path]:
    """Convert all pages to PNG. Returns sorted list of output paths.

    supernote-tool's convert command takes an output *template* like
    `out.png` and produces `out_0.png`, `out_1.png`, etc.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    template = output_dir / "page.png"

    subprocess.run(
        [
            "supernote-tool", "convert",
            "-a",                # all pages
            "-t", "png",
            str(note_path),
            str(template),
        ],
        check=True,
    )

    return sorted(output_dir.glob("page_*.png"))


def convert_pdf(note_path: Path, output_dir: Path) -> Path:
    """Render the note to a single PDF in output_dir. Returns the PDF path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = output_dir / "note.pdf"

    subprocess.run(
        [
            "supernote-tool", "convert",
            "-a",                # all pages
            "-t", "pdf",
            str(note_path),
            str(pdf_path),
        ],
        check=True,
    )

    return pdf_path


def main() -> int:
    if len(sys.argv) != 3:
        sys.stderr.write("usage: convert_note.py <input.note> <output_dir>\n")
        return 2

    check_tool()

    note_path = Path(sys.argv[1]).expanduser().resolve()
    output_dir = Path(sys.argv[2]).expanduser().resolve()

    if not note_path.is_file():
        sys.stderr.write(f"error: input not found: {note_path}\n")
        return 1

    file_id = extract_file_id(note_path)
    pages = convert_pages(note_path, output_dir)
    pdf = convert_pdf(note_path, output_dir)

    print(json.dumps({
        "file_id": file_id,
        "page_count": len(pages),
        "pages": [str(p) for p in pages],
        "pdf": str(pdf),
    }))
    return 0


if __name__ == "__main__":
    sys.exit(main())
