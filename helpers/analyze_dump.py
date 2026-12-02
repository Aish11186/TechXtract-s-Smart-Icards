import re

with open("helpers/pdf_full_dump.txt", "r", encoding="utf-8") as f:
    text = f.read()

pages = text.split("=== PAGE ")

print(f"Total pages in dump: {len(pages)-1}")

parsed_members = []

for p in pages[1:]:
    lines = [l.strip() for l in p.splitlines() if l.strip()]
    if not lines:
        continue
    page_num = lines[0].split(" ===")[0]
    page_body = lines[1:]
    
    # Let's inspect page_body
    # We want to identify the person's name and quote
    parsed_members.append((page_num, page_body))

# Let's look for all pages that mention quotes or have member names
for page_num, lines in parsed_members:
    # check if 'quote' or '“' or '"' in lines
    q_indices = [i for i, l in enumerate(lines) if 'quote' in l.lower() or l.startswith('“') or l.startswith('"')]
    if q_indices:
        print(f"\n--- PAGE {page_num} ---")
        for i, l in enumerate(lines):
            prefix = ">>> " if i in q_indices else "    "
            print(f"{prefix}{l}")
