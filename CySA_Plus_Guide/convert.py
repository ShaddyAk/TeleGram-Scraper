#!/usr/bin/env python3
"""Convert all markdown files in ./markdown/ into individual PDFs in ./pdfs/."""
import os
import sys
from pathlib import Path
from markdown_pdf import MarkdownPdf, Section

BASE = Path(__file__).parent
MD_DIR = BASE / "markdown"
PDF_DIR = BASE / "pdfs"
PDF_DIR.mkdir(exist_ok=True)

# Stylesheet for textbook-quality output
CSS = """
body { font-family: Georgia, 'Times New Roman', serif; font-size: 11pt; line-height: 1.45; color: #1a1a1a; }
h1 { font-family: 'Helvetica', Arial, sans-serif; font-size: 22pt; color: #0b3d91; border-bottom: 3px solid #0b3d91; padding-bottom: 6px; margin-top: 0; }
h2 { font-family: 'Helvetica', Arial, sans-serif; font-size: 16pt; color: #0b3d91; border-bottom: 1px solid #999; padding-bottom: 3px; margin-top: 18px; }
h3 { font-family: 'Helvetica', Arial, sans-serif; font-size: 13pt; color: #b22222; margin-top: 14px; }
h4 { font-family: 'Helvetica', Arial, sans-serif; font-size: 11.5pt; color: #333; margin-top: 10px; }
strong { color: #b22222; }
code { background: #f2f2f2; padding: 1px 4px; border-radius: 3px; font-family: Consolas, 'Courier New', monospace; font-size: 10pt; }
pre { background: #f4f4f4; padding: 8px; border-left: 3px solid #0b3d91; overflow-x: auto; font-size: 9.5pt; }
blockquote { border-left: 4px solid #b22222; background: #fff8e1; margin: 8px 0; padding: 6px 12px; font-style: italic; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 10pt; }
th, td { border: 1px solid #888; padding: 5px 8px; text-align: left; }
th { background: #0b3d91; color: #fff; }
ul, ol { margin: 4px 0 8px 0; }
li { margin-bottom: 3px; }
hr { border: none; border-top: 2px dashed #888; margin: 14px 0; }
"""

files = sorted(MD_DIR.glob("Section_*.md"))
if not files:
    print("No markdown files found.")
    sys.exit(1)

for md_file in files:
    text = md_file.read_text(encoding="utf-8")
    pdf = MarkdownPdf(toc_level=2, optimize=True)
    pdf.add_section(Section(text, toc=True), user_css=CSS)
    pdf.meta["title"] = md_file.stem.replace("_", " ")
    pdf.meta["author"] = "CySA+ Master Instructor Guide"
    out = PDF_DIR / f"{md_file.stem}.pdf"
    pdf.save(str(out))
    size_kb = out.stat().st_size / 1024
    print(f"  [OK] {out.name} ({size_kb:.1f} KB)")

print(f"\nGenerated {len(files)} PDF(s) in {PDF_DIR}")
