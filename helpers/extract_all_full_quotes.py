import fitz
import glob
import os
import re

print("=== EXTRACTING ALL QUOTES FROM ALL PDFS ===")

pdf_files = [
    "Design/Techxtract website information full.pdf",
    "Design/Techxtract website information (2).pdf",
    "Design/Techxtract website information (3).pdf",
    "Design/Techxtract website information.pdf"
]

# We will collect: {member_identifier: full_quote}
# Let's inspect all pages in Techxtract website information full.pdf first.

doc = fitz.open("Design/Techxtract website information full.pdf")
print(f"Total pages in full.pdf: {len(doc)}")

results = []

for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    if not text.strip():
        continue
    
    # Let's see what is on this page
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    
    # Find quote index
    quote_idx = -1
    for idx, l in enumerate(lines):
        if re.match(r'^(quote\s*:|quote\b)', l, re.IGNORECASE):
            quote_idx = idx
            break
            
    if quote_idx != -1:
        # All lines starting from quote_idx
        q_lines = lines[quote_idx:]
        results.append({
            "page": page_num + 1,
            "all_lines": lines,
            "quote_lines": q_lines
        })

print(f"Found {len(results)} pages with Quote in full.pdf")

# Print all of them to analyze quote boundaries
for r in results:
    header = r["all_lines"][:3]
    # Check lines after quote
    first_q = r["quote_lines"][0]
    subsequent = r["quote_lines"][1:]
    print(f"\nPage {r['page']} | Header: {header}")
    print(f"  First quote line: {first_q}")
    if subsequent:
        print(f"  Subsequent lines: {subsequent}")
