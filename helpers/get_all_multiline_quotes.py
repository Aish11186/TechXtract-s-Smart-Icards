import re

with open("C:/Users/hp/.gemini/antigravity/brain/eb9f39fc-79b5-4440-9d41-1b8ce71411a3/.system_generated/steps/2074/output.txt", "r", encoding="utf-8") as f:
    text = f.read()

pages = text.split("--- Page ")

for p in pages[1:]:
    p_lines = p.splitlines()
    p_num = p_lines[0].split()[0]
    
    # Check lines of this page
    for i, line in enumerate(p_lines):
        if "Quote" in line or "QUOTE" in line or "“" in line or '"' in line:
            # print this page number and the lines around the quote
            print(f"Page {p_num}:")
            for sub in p_lines[1:]:
                if "|" in sub:
                    print(" ", sub.strip())
            break
