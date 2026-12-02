import fitz

doc = fitz.open("Design/Techxtract website information full.pdf")

with open("helpers/pdf_full_dump.txt", "w", encoding="utf-8") as f:
    for i in range(len(doc)):
        text = doc[i].get_text()
        f.write(f"=== PAGE {i+1} ===\n")
        f.write(text.strip())
        f.write("\n\n")

print(f"Dumped {len(doc)} pages to helpers/pdf_full_dump.txt")
