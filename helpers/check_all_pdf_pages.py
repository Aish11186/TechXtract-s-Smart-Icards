import fitz
import glob
import os
import re

print("=== CHECKING ALL PDFS FOR ALL MEMBER QUOTES ===")

pdf_paths = glob.glob("Design/*.pdf") + glob.glob("C:/Users/hp/.gemini/antigravity/brain/eb9f39fc-79b5-4440-9d41-1b8ce71411a3/.user_uploaded/*.pdf")
print("PDFs found:", pdf_paths)

# Let's inspect each PDF
all_pdf_data = []

for pdf_path in set(pdf_paths):
    if not os.path.exists(pdf_path):
        continue
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Error opening {pdf_path}: {e}")
        continue
    print(f"\nScanning {pdf_path} (Total pages: {len(doc)})")
    
    for page_idx in range(len(doc)):
        text = doc[page_idx].get_text()
        if not text.strip():
            continue
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        
        # Check if page has member name and/or quote
        # In these PDFs, typically lines contain: Name, Branch, Batch, Quote, etc.
        # Let's print out what fields exist
        all_pdf_data.append({
            "pdf": os.path.basename(pdf_path),
            "page": page_idx + 1,
            "lines": lines
        })

print(f"\nTotal non-empty pages scanned across all PDFs: {len(all_pdf_data)}")
