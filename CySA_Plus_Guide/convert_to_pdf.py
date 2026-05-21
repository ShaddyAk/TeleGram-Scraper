#!/usr/bin/env python3
"""Convert all Markdown files in this directory to PDF using markdown + weasyprint."""

import os
import glob
import markdown
from weasyprint import HTML

CSS = """
@page {
    size: A4;
    margin: 2cm;
}
body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #1a1a1a;
}
h1 {
    color: #1a237e;
    border-bottom: 3px solid #1a237e;
    padding-bottom: 10px;
    font-size: 24pt;
    page-break-before: auto;
}
h2 {
    color: #283593;
    border-bottom: 1px solid #c5cae9;
    padding-bottom: 5px;
    font-size: 18pt;
    margin-top: 30px;
}
h3 {
    color: #3949ab;
    font-size: 14pt;
    margin-top: 20px;
}
h4 {
    color: #5c6bc0;
    font-size: 12pt;
}
table {
    border-collapse: collapse;
    width: 100%;
    margin: 15px 0;
    font-size: 10pt;
}
th {
    background-color: #1a237e;
    color: white;
    padding: 8px 12px;
    text-align: left;
    border: 1px solid #1a237e;
}
td {
    padding: 6px 12px;
    border: 1px solid #c5cae9;
}
tr:nth-child(even) {
    background-color: #e8eaf6;
}
code {
    background-color: #f5f5f5;
    padding: 2px 6px;
    border-radius: 3px;
    font-family: 'Courier New', Courier, monospace;
    font-size: 9pt;
}
pre {
    background-color: #263238;
    color: #e0e0e0;
    padding: 15px;
    border-radius: 5px;
    overflow-x: auto;
    font-size: 9pt;
    line-height: 1.4;
}
pre code {
    background-color: transparent;
    color: #e0e0e0;
    padding: 0;
}
blockquote {
    border-left: 4px solid #1a237e;
    margin: 10px 0;
    padding: 10px 20px;
    background-color: #e8eaf6;
}
strong {
    color: #1a237e;
}
hr {
    border: none;
    border-top: 2px solid #c5cae9;
    margin: 30px 0;
}
ul, ol {
    margin: 10px 0;
    padding-left: 25px;
}
li {
    margin: 5px 0;
}
"""

def convert_md_to_pdf(md_path, pdf_path):
    """Convert a single markdown file to PDF."""
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convert markdown to HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['tables', 'fenced_code', 'codehilite', 'toc']
    )
    
    # Wrap in full HTML document with CSS
    full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>{CSS}</style>
</head>
<body>
{html_content}
</body>
</html>"""
    
    # Convert to PDF
    HTML(string=full_html).write_pdf(pdf_path)
    print(f"  ✓ Created: {pdf_path}")


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_dir = os.path.join(script_dir, "PDF")
    os.makedirs(pdf_dir, exist_ok=True)
    
    # Find all markdown files and sort them
    md_files = sorted(glob.glob(os.path.join(script_dir, "Section_*.md")))
    
    print(f"Found {len(md_files)} markdown files to convert.\n")
    print("Converting to PDF...")
    print("-" * 50)
    
    for md_file in md_files:
        basename = os.path.basename(md_file).replace('.md', '.pdf')
        pdf_path = os.path.join(pdf_dir, basename)
        try:
            convert_md_to_pdf(md_file, pdf_path)
        except Exception as e:
            print(f"  ✗ FAILED: {basename} — {e}")
    
    # Also create a combined PDF
    print("\n" + "-" * 50)
    print("Creating combined PDF (all sections)...")
    
    combined_html = ""
    for md_file in md_files:
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        html_content = markdown.markdown(
            md_content,
            extensions=['tables', 'fenced_code', 'codehilite', 'toc']
        )
        combined_html += html_content + '<div style="page-break-after: always;"></div>\n'
    
    full_combined = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>{CSS}</style>
</head>
<body>
<h1 style="text-align:center; font-size:32pt; border:none; margin-top:200px;">CompTIA CySA+ Master Guide</h1>
<h2 style="text-align:center; border:none; color:#5c6bc0;">Sections 21-39: Complete Study Reference</h2>
<p style="text-align:center; font-size:14pt; margin-top:50px;">From Zero to SOC L1 Analyst</p>
<p style="text-align:center; font-size:11pt; color:#666;">Comprehensive exam preparation with mnemonics, practice questions, and SOC analogies</p>
<div style="page-break-after: always;"></div>
{combined_html}
</body>
</html>"""
    
    combined_pdf_path = os.path.join(pdf_dir, "CySA_Plus_Complete_Guide_Sections_21-39.pdf")
    HTML(string=full_combined).write_pdf(combined_pdf_path)
    print(f"  ✓ Created: {combined_pdf_path}")
    
    print("\n" + "=" * 50)
    print(f"DONE! {len(md_files)} individual PDFs + 1 combined PDF created in: {pdf_dir}")


if __name__ == "__main__":
    main()
