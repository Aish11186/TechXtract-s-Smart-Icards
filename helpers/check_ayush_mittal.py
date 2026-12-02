import fitz

doc = fitz.open("Design/Techxtract website information full.pdf")
print("Page 4 raw text:\n", doc[3].get_text())
print("Page 5 raw text:\n", doc[4].get_text())

with open("Members/TXT_TH_02_Ayush_Mittal.html", "r", encoding="utf-8") as f:
    for line in f:
        if "quote" in line.lower():
            print("Current in Ayush_Mittal.html:", line.strip())
