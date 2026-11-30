import os
import shutil
import re

print("=== STARTING USER UPDATES ===")

# -------------------------------------------------------------
# 1. Update the 16 Previous Batch files in Members/ and Design/
# -------------------------------------------------------------
previous_members = [
    "Hari_Shankar", "Kaif", "Md_Faiz_Ashraf",
    "Aayush_Awasthi", "Alok_Kumar", "Bhoomika_Singla", "Madhur_Sharma",
    "Mohit_Kumar", "Prateek_Singh", "Priyanshu_Gautam", "Shubham_Raj", "Smarth_Chhabra",
    "Mudit_Rawat", "Dishant_Bajaj", "Harshit", "Kshitiz_Jain"
]

for name in previous_members:
    for folder in ["Members", "Design"]:
        html_path = os.path.join(folder, f"{name}.html")
        if os.path.exists(html_path):
            with open(html_path, "r", encoding="utf-8") as f:
                c = f.read()
            # Replace Mentor with Previous Batch
            c = c.replace(f"| Mentor - TechXtract", f"| Previous Batch - TechXtract")
            c = c.replace(f"— Mentor, TechXtract", f"— Previous Batch, TechXtract")
            c = c.replace(f"- Mentor\"", f"- Previous Batch\"")
            c = c.replace(f"<p class=\"member-position\">Mentor</p>", f"<p class=\"member-position\">Previous Batch</p>")
            c = c.replace(f"title=\"Contact Mentor\"", f"title=\"Contact Member\"")
            c = c.replace(f"<span class=\"btn-label\">Contact Mentor</span>", f"<span class=\"btn-label\">Contact Member</span>")
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(c)

print("Updated 16 member profile pages from 'Mentor' to 'Previous Batch'!")

# -------------------------------------------------------------
# 2. Update index.html
# -------------------------------------------------------------
with open("index.html", "r", encoding="utf-8") as f:
    index_content = f.read()

# Change Mentors section to Previous Batch at the bottom
index_content = index_content.replace('data-team="Mentors"', 'data-team="Previous Batch"')
index_content = index_content.replace('<h2 class="team-title">Mentors (16)</h2>', '<h2 class="team-title">Previous Batch (16)</h2>')

for name in previous_members:
    # replace in cards
    index_content = re.sub(
        rf'<div class="card-dept">Mentors \((.*?)\)</div>\s*<div class="card-pos">Mentor</div>',
        r'<div class="card-dept">Previous Batch (\1)</div>\n                    <div class="card-pos">Previous Batch</div>',
        index_content
    )
    # also update data-search
    index_content = index_content.replace("mentor previous batch", "previous batch")

# Remove .card-qr-btn from index.html cards so index.html cards are clean
index_content = re.sub(r'\s*<div class="card-qr-btn"[^>]*>[\s\S]*?</div>', '', index_content)

# Add prominent "Click here to view the page with QRs" link below header in index.html
link_html = """        <div style="margin-top: 14px; margin-bottom: 6px;">
            <a href="indexwithQRs.html" style="display: inline-flex; align-items: center; gap: 6px; background: #000000; color: #ffffff; padding: 10px 20px; border-radius: 6px; font-weight: 600; font-size: 0.95rem; text-decoration: none; transition: background 0.2s;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
                <span>Click here to view the page with QRs &rarr;</span>
            </a>
        </div>"""

# Replace the previous qrs.html link if present, or add to header
if '<a href="qrs.html"' in index_content:
    index_content = re.sub(r'<div style="margin-top: 12px;">\s*<a href="qrs\.html".*?</div>', link_html, index_content, flags=re.DOTALL)
else:
    index_content = index_content.replace('</header>', f'{link_html}\n    </header>')

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_content)

print("Updated index.html: cards clean, Mentors -> Previous Batch, added link to indexwithQRs.html!")

# -------------------------------------------------------------
# 3. Create indexwithQRs.html (and indewithQRs.html)
# -------------------------------------------------------------
# Exact copy of index.html, with QR code displayed inside each member card below the info
with open("index.html", "r", encoding="utf-8") as f:
    with_qrs_content = f.read()

# Add CSS for card QR image box in indexwithQRs.html
qr_image_css = """
        .card-qr-box {
            margin-top: 14px;
            padding-top: 12px;
            border-top: 1px dashed #e5e7eb;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }
        .card-qr-img {
            width: 140px;
            height: 140px;
            object-fit: contain;
            border-radius: 6px;
            border: 1px solid #e2e8f0;
            background: #ffffff;
            padding: 6px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .card-qr-img:hover {
            transform: scale(1.05);
            box-shadow: 0 4px 12px rgba(0,0,0,0.12);
        }
        .card-qr-caption {
            margin-top: 6px;
            font-size: 0.72rem;
            color: #64748b;
            font-weight: 500;
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }
        .grid {
            grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)) !important;
        }
"""
with_qrs_content = with_qrs_content.replace("    </style>", f"{qr_image_css}\n    </style>")

# In header, change link to go back to index.html
back_link_html = """        <div style="margin-top: 14px; margin-bottom: 6px;">
            <a href="index.html" style="display: inline-flex; align-items: center; gap: 6px; background: #f1f5f9; color: #0f172a; border: 1px solid #cbd5e1; padding: 10px 20px; border-radius: 6px; font-weight: 600; font-size: 0.95rem; text-decoration: none; transition: background 0.2s;">
                <span>&larr; Click here to return to Member Directory (without QRs)</span>
            </a>
        </div>"""

with_qrs_content = with_qrs_content.replace(link_html, back_link_html)
with_qrs_content = with_qrs_content.replace('<p class="subtitle">Member Directory</p>', '<p class="subtitle">Member Directory (with Scannable ID QRs)</p>')

available_qrs = set(os.listdir("QRs"))

def attach_inline_qr(match):
    full_card = match.group(0)
    href = match.group(1)
    base = os.path.splitext(href)[0]
    
    qr_filename = None
    if f"{base}.png" in available_qrs:
        qr_filename = f"{base}.png"
    else:
        for q in available_qrs:
            if q.lower() == f"{base.lower()}.png":
                qr_filename = q
                break
    if not qr_filename:
        qr_filename = f"{base}.png"
        
    qr_markup = f'''
                    <div class="card-qr-box">
                        <img src="QRs/{qr_filename}" alt="QR code for {base}" class="card-qr-img" loading="lazy">
                        <span class="card-qr-caption">Scan for Smart ID</span>
                    </div>'''
                    
    closing_idx = full_card.rfind('</a>')
    if closing_idx != -1:
        return full_card[:closing_idx] + qr_markup + "\n                " + full_card[closing_idx:]
    return full_card

with_qrs_content = re.sub(r'<a href="Members/(.*?)" class="member-card".*?</a>', attach_inline_qr, with_qrs_content, flags=re.DOTALL)

with open("indexwithQRs.html", "w", encoding="utf-8") as f:
    f.write(with_qrs_content)

# Also create indewithQRs.html (exact match to prompt spelling)
with open("indewithQRs.html", "w", encoding="utf-8") as f:
    f.write(with_qrs_content)

print(f"Created indexwithQRs.html and indewithQRs.html with all 138 inline QR codes!")

# -------------------------------------------------------------
# 4. Create helpers folder and move helper files
# -------------------------------------------------------------
os.makedirs("helpers", exist_ok=True)

helpers_to_move = [
    "generate_qrs.py",
    "HOW_TO_GENERATE_QRS.txt",
    "code generate_new_qrs.py",
    "check_mentors_excel.py",
    "find_pdfs.py",
    "inspect_excel_full.py",
    "list_root_files.py",
    "search_mentor_all.py",
    "search_mentors_repo.py",
    "search_pdf_mentors.py",
    "inspect_index_header.py",
    "inspect_index_body.py"
]

for h in helpers_to_move:
    if os.path.exists(h):
        dst = os.path.join("helpers", h)
        shutil.move(h, dst)
        print(f"Moved {h} -> helpers/{h}")

# Also keep a copy of the Excel sheet in helpers/
if os.path.exists("techxtract_all_members_only.xlsx"):
    shutil.copy2("techxtract_all_members_only.xlsx", os.path.join("helpers", "techxtract_all_members_only.xlsx"))
    print("Copied techxtract_all_members_only.xlsx to helpers/")

print("=== USER UPDATES COMPLETE ===")
