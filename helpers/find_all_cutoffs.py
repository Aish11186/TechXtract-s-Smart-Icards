import fitz
import re

doc = fitz.open("Design/Techxtract website information full.pdf")

print("=== CHECKING ALL PAGES WITH QUOTES FOR POTENTIAL CUT-OFFS ===")

for p_num in range(len(doc)):
    text = doc[p_num].get_text()
    if not text.strip():
        continue
    
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    
    # Find any line with Quote
    for i, line in enumerate(lines):
        if re.search(r'quote', line, re.IGNORECASE) or re.search(r'^[“"].{10,}', line):
            print(f"\n--- Page {p_num + 1} ---")
            print("  Full page lines:")
            for l in lines:
                print("    |", l)
            break
