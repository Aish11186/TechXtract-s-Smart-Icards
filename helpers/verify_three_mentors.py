import os
import re
import shutil

print("=== VERIFYING THREE MENTORS ===")

mentors = ["Kanishka_Narang", "Vansh_Puri", "Arpit_Tiwari"]

# 1. Check files on disk
for m in mentors:
    for folder in ["Members", "Design"]:
        p = os.path.join(folder, f"{m}.html" if folder == "Members" else f"{m.lower()}.html")
        assert os.path.exists(p), f"Missing {p}"
    
    for qdir in ["QRs", "qrcodes"]:
        qp = os.path.join(qdir, f"{m}.png")
        assert os.path.exists(qp), f"Missing {qp}"

print("All HTML files and QR images exist on disk!")

# 2. Check index.html
with open("index.html", "r", encoding="utf-8") as f:
    idx_c = f.read()

assert 'data-team="Mentors"' in idx_c, "Missing Mentors section in index.html"
for m in mentors:
    assert f"Members/{m}.html" in idx_c, f"Missing {m} in index.html"

print("index.html contains Mentors section and all 3 mentor cards!")

# 3. Check indexwithQRs.html and indewithQRs.html
for page in ["indexwithQRs.html", "indewithQRs.html"]:
    with open(page, "r", encoding="utf-8") as f:
        c = f.read()
    assert 'data-team="Mentors"' in c, f"Missing Mentors in {page}"
    for m in mentors:
        assert f"QRs/{m}.png" in c, f"Missing QR for {m} in {page}"

print("indexwithQRs.html & indewithQRs.html contain Mentors section with inline QRs!")

# 4. Check qrs.html and QRs/index.html
with open("qrs.html", "r", encoding="utf-8") as f:
    qrs_c = f.read()
for m in mentors:
    assert f"QRs/{m}.png" in qrs_c, f"Missing {m} in qrs.html"

with open("QRs/index.html", "r", encoding="utf-8") as f:
    qrs_sub_c = f.read()
for m in mentors:
    assert f"{m}.png" in qrs_sub_c, f"Missing {m} in QRs/index.html"

print("qrs.html and QRs/index.html contain all 3 mentors!")

# Clean up script files by moving to helpers/
if os.path.exists("add_three_mentors.py"):
    shutil.move("add_three_mentors.py", os.path.join("helpers", "add_three_mentors.py"))

print("=== VERIFICATION 100% SUCCESSFUL ===")
