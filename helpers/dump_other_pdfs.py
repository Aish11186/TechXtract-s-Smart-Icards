import fitz

for name in [
    "Design/Techxtract website information (2).pdf",
    "Design/Techxtract website information (3).pdf",
    "Design/Techxtract website information.pdf"
]:
    doc = fitz.open(name)
    print(f"\n=================== {name} ({len(doc)} pages) ===================")
    for i in range(len(doc)):
        text = doc[i].get_text()
        if text.strip():
            print(f"--- PAGE {i+1} ---")
            for l in text.splitlines():
                if l.strip():
                    print("  ", l.strip())
