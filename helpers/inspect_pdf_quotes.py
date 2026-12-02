import fitz
import glob
import re

for pdf_path in glob.glob("Design/*.pdf"):
    print(f"\n=======================================================")
    print(f"FILE: {pdf_path}")
    print(f"=======================================================")
    doc = fitz.open(pdf_path)
    print(f"Total pages: {len(doc)}")
    
    # Check first 5 non-empty pages
    count = 0
    for page_idx in range(len(doc)):
        text = doc[page_idx].get_text().strip()
        if not text:
            continue
        print(f"\n--- PAGE {page_idx + 1} ---")
        lines = text.splitlines()
        for l in lines:
            print("  ", l)
        count += 1
        if count >= 4:
            break
