import fitz
import re

doc = fitz.open("Design/Techxtract website information full.pdf")

print("Checking all 97 pages:")
for i in range(len(doc)):
    text = doc[i].get_text().strip()
    if not text:
        print(f"Page {i+1}: [EMPTY]")
    else:
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        first_few = " | ".join(lines[:3])
        has_quote = any('quote' in l.lower() or l.startswith('“') or l.startswith('"') for l in lines)
        q_mark = " [HAS QUOTE]" if has_quote else ""
        print(f"Page {i+1}: {first_few}{q_mark}")
