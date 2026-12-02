import fitz
import os
import re

print("=== CHECKING ALL PAGES OF FULL PDF ===")

doc = fitz.open("Design/Techxtract website information full.pdf")

# We want to identify for every page what member it is and what quote it has
pages_data = []

current_person = None

for i in range(len(doc)):
    page_text = doc[i].get_text()
    if not page_text.strip():
        continue
    
    lines = [l.strip() for l in page_text.splitlines() if l.strip()]
    
    # Let's print out pages with quote
    q_indices = [idx for idx, l in enumerate(lines) if re.search(r'^(quote\s*[-:]|quote\b|“|")', l, re.IGNORECASE) and not l.startswith('“Vienna')]
    
    # Check if 'Quote' appears anywhere
    has_quote_word = any('quote' in l.lower() for l in lines)
    if has_quote_word or any('“' in l or '"' in l for l in lines):
        pages_data.append((i + 1, lines))

print(f"Total pages with text/quotes: {len(pages_data)}")
for p_num, lines in pages_data:
    print(f"\n--- Page {p_num} ---")
    for l in lines:
        print("  ", l)
