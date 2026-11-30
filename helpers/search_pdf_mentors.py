import fitz
import glob

for pdf in glob.glob("Design/*.pdf"):
    print(f"\n--- Checking {pdf} ---")
    doc = fitz.open(pdf)
    for page_num in range(len(doc)):
        text = doc[page_num].get_text()
        if "mentor" in text.lower():
            print(f"Page {page_num + 1} has 'mentor':")
            for line in text.splitlines():
                if "mentor" in line.lower() or "name" in line.lower():
                    print("  ", line)
