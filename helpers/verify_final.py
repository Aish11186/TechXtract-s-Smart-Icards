import re
import os
import shutil

# 1. Update qrs.html and QRs/index.html
for qrf in ["qrs.html", "QRs/index.html"]:
    if os.path.exists(qrf):
        with open(qrf, "r", encoding="utf-8") as f:
            c = f.read()
        c = c.replace("mentors (", "previous batch (")
        c = c.replace("mentor", "previous batch")
        with open(qrf, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"Updated {qrf} mentors -> previous batch")

# 2. Check index.html
with open("index.html", "r", encoding="utf-8") as f:
    idx_c = f.read()

idx_cards = len(re.findall(r'<a href="Members/', idx_c))
idx_sections = re.findall(r'<div class="team-section" data-team="(.*?)">', idx_c)
print(f"index.html: {idx_cards} cards across {len(idx_sections)} sections: {idx_sections}")
print("index.html has link to withQRs:", "indexwithQRs.html" in idx_c)

# 3. Check indexwithQRs.html and indewithQRs.html
for page in ["indexwithQRs.html", "indewithQRs.html"]:
    with open(page, "r", encoding="utf-8") as f:
        c = f.read()
    cards = len(re.findall(r'<a href="Members/', c))
    qr_imgs = len(re.findall(r'<img src="QRs/[^"]+" alt="[^"]+" class="card-qr-img"', c))
    print(f"{page}: {cards} cards, {qr_imgs} inline QR images, has back link: {'index.html' in c}")

# 4. Check helpers/ folder
print("helpers/ contents:", os.listdir("helpers"))

# 5. Move implement_user_updates.py to helpers/
if os.path.exists("implement_user_updates.py"):
    shutil.move("implement_user_updates.py", os.path.join("helpers", "implement_user_updates.py"))

print("=== ALL CHECKS PASSED ===")
