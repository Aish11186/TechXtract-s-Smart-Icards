import os
import re

new_mentors = [
    {
        "name": "Kanishka Narang",
        "file_prefix": "Kanishka_Narang",
        "img_prefix": "kanishka_narang-portrait",
        "search": "kanishka narang mentor techxtract",
        "email": "kanishka.narang@techxtract.org"
    },
    {
        "name": "Vansh Puri",
        "file_prefix": "Vansh_Puri",
        "img_prefix": "vansh_puri-portrait",
        "search": "vansh puri mentor techxtract",
        "email": "vansh.puri@techxtract.org"
    },
    {
        "name": "Arpit Tiwari",
        "file_prefix": "Arpit_Tiwari",
        "img_prefix": "arpit_tiwari-portrait",
        "search": "arpit tiwari mentor techxtract",
        "email": "arpit.tiwari@techxtract.org"
    }
]

# Read Hari_Shankar.html as base template
with open("Members/Hari_Shankar.html", "r", encoding="utf-8") as f:
    base_template = f.read()

# -------------------------------------------------------------
# 1. Generate HTML Profile Pages for Members/ and Design/
# -------------------------------------------------------------
for m in new_mentors:
    content = base_template
    # Replace metadata
    content = content.replace("Hari Shankar | Previous Batch", f"{m['name']} | Mentor")
    content = content.replace("Hari Shankar — Previous Batch", f"{m['name']} — Mentor")
    content = content.replace("hari_shankar-portrait", m['img_prefix'])
    content = content.replace("Hari Shankar - Previous Batch", f"{m['name']} - Mentor")
    content = content.replace("<h1 class=\"member-name\">Hari Shankar</h1>", f"<h1 class=\"member-name\">{m['name']}</h1>")
    content = content.replace("<p class=\"member-position\">Previous Batch</p>", "<p class=\"member-position\">Mentor</p>")
    content = content.replace("mailto:hsab.167088@gmail.com", f"mailto:{m['email']}")
    content = content.replace("title=\"Contact Member\"", "title=\"Contact Mentor\"")
    content = content.replace("<span class=\"btn-label\">Contact Member</span>", "<span class=\"btn-label\">Contact Mentor</span>")
    content = content.replace("&ldquo;Guide the present, shape the future.&rdquo;", "&ldquo;Inspiring excellence, guiding innovation.&rdquo;")
    
    # Save in Members/
    mem_path = os.path.join("Members", f"{m['file_prefix']}.html")
    with open(mem_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Save in Design/
    design_path = os.path.join("Design", f"{m['file_prefix'].lower()}.html")
    with open(design_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Created profile pages: {mem_path} & {design_path}")

# -------------------------------------------------------------
# 2. Insert Mentors Section into index.html
# -------------------------------------------------------------
with open("index.html", "r", encoding="utf-8") as f:
    idx_content = f.read()

# Check if Mentors section already present
if 'data-team="Mentors"' not in idx_content:
    mentor_cards_idx = ""
    for m in new_mentors:
        mentor_cards_idx += f'''
                <a href="Members/{m['file_prefix']}.html" class="member-card" data-search="{m['search']}">
                    <div class="card-name">{m['name']}</div>
                    <div class="card-dept">Mentors</div>
                    <div class="card-pos">Mentor</div>
                </a>
'''

    mentors_section_idx = f"""
        <div class="team-section" data-team="Mentors">
            <h2 class="team-title">Mentors ({len(new_mentors)})</h2>
            <div class="grid">
{mentor_cards_idx}
            </div>
        </div>
"""

    core_pattern = r'(<div class="team-section" data-team="Core Team">[\s\S]*?</div>\s*</div>)'
    m_core = re.search(core_pattern, idx_content)
    if m_core:
        idx_content = idx_content[:m_core.end()] + "\n" + mentors_section_idx + idx_content[m_core.end():]
        print("Inserted Mentors section right after Core Team in index.html!")
    else:
        idx_content = idx_content.replace('<div class="team-section" data-team="PR Team">', f"{mentors_section_idx}\n        <div class=\"team-section\" data-team=\"PR Team\">")
        print("Inserted Mentors section before PR Team in index.html!")

# Update counts in index.html
total_members_idx = len(re.findall(r'<a href="Members/', idx_content))
all_depts_idx = len(re.findall(r'<div class="team-section" data-team="', idx_content))

idx_content = re.sub(r'<span class="stat-badge">Total Members: \d+</span>', f'<span class="stat-badge">Total Members: {total_members_idx}</span>', idx_content)
idx_content = re.sub(r'<span class="stat-badge">Departments: \d+</span>', f'<span class="stat-badge">Departments: {all_depts_idx}</span>', idx_content)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(idx_content)

print(f"Updated index.html: {total_members_idx} members across {all_depts_idx} departments!")

# -------------------------------------------------------------
# 3. Insert Mentors Section into indexwithQRs.html & indewithQRs.html
# -------------------------------------------------------------
for page in ["indexwithQRs.html", "indewithQRs.html"]:
    with open(page, "r", encoding="utf-8") as f:
        wq_content = f.read()

    if 'data-team="Mentors"' not in wq_content:
        mentor_cards_wq = ""
        for m in new_mentors:
            mentor_cards_wq += f'''
                <a href="Members/{m['file_prefix']}.html" class="member-card" data-search="{m['search']}">
                    <div class="card-name">{m['name']}</div>
                    <div class="card-dept">Mentors</div>
                    <div class="card-pos">Mentor</div>
                    <div class="card-qr-box">
                        <img src="QRs/{m['file_prefix']}.png" alt="QR code for {m['name']}" class="card-qr-img" loading="lazy">
                        <span class="card-qr-caption">Scan for Smart ID</span>
                    </div>
                </a>
'''

        mentors_section_wq = f"""
        <div class="team-section" data-team="Mentors">
            <h2 class="team-title">Mentors ({len(new_mentors)})</h2>
            <div class="grid">
{mentor_cards_wq}
            </div>
        </div>
"""

        core_pattern = r'(<div class="team-section" data-team="Core Team">[\s\S]*?</div>\s*</div>)'
        m_core_wq = re.search(core_pattern, wq_content)
        if m_core_wq:
            wq_content = wq_content[:m_core_wq.end()] + "\n" + mentors_section_wq + wq_content[m_core_wq.end():]
        else:
            wq_content = wq_content.replace('<div class="team-section" data-team="PR Team">', f"{mentors_section_wq}\n        <div class=\"team-section\" data-team=\"PR Team\">")

    wq_members = len(re.findall(r'<a href="Members/', wq_content))
    wq_depts = len(re.findall(r'<div class="team-section" data-team="', wq_content))

    wq_content = re.sub(r'<span class="stat-badge">Total Members: \d+</span>', f'<span class="stat-badge">Total Members: {wq_members}</span>', wq_content)
    wq_content = re.sub(r'<span class="stat-badge">Departments: \d+</span>', f'<span class="stat-badge">Departments: {wq_depts}</span>', wq_content)

    with open(page, "w", encoding="utf-8") as f:
        f.write(wq_content)

    print(f"Updated {page}: {wq_members} members with inline QRs!")

# -------------------------------------------------------------
# 4. Update qrs.html and QRs/index.html
# -------------------------------------------------------------
with open("qrs.html", "r", encoding="utf-8") as f:
    qrs_content = f.read()

new_qr_cards_root = ""
for m in new_mentors:
    if f"{m['file_prefix']}.png" not in qrs_content:
        new_qr_cards_root += f"""        <div class="qr-card" data-search="{m['name'].lower()} {m['file_prefix'].lower()}.png mentors mentor">
            <div class="qr-preview-box">
                <img src="QRs/{m['file_prefix']}.png" alt="QR code for {m['name']}" class="qr-image" loading="lazy">
            </div>
            <h3 class="qr-name">{m['name']}</h3>
            <p class="qr-file">{m['file_prefix']}.png</p>
            <div class="qr-actions">
                <a href="Members/{m['file_prefix']}.html" target="_blank" class="action-btn btn-view">View Profile</a>
                <a href="QRs/{m['file_prefix']}.png" download="{m['file_prefix']}.png" class="action-btn btn-download">Download QR</a>
            </div>
        </div>\n\n"""

if new_qr_cards_root:
    qrs_content = qrs_content.replace('<div class="qr-grid" id="qrContainer">', f'<div class="qr-grid" id="qrContainer">\n\n{new_qr_cards_root}')

total_qrs_root = len(re.findall(r'<div class="qr-card"', qrs_content))
qrs_content = re.sub(r'Total QRs Available: \d+', f'Total QRs Available: {total_qrs_root}', qrs_content)

with open("qrs.html", "w", encoding="utf-8") as f:
    f.write(qrs_content)

print(f"Updated qrs.html: {total_qrs_root} QR cards!")

with open("QRs/index.html", "r", encoding="utf-8") as f:
    qrs_sub_content = f.read()

new_qr_cards_sub = ""
for m in new_mentors:
    if f"{m['file_prefix']}.png" not in qrs_sub_content:
        new_qr_cards_sub += f"""        <div class="qr-card" data-search="{m['name'].lower()} {m['file_prefix'].lower()}.png mentors mentor">
            <div class="qr-preview-box">
                <img src="{m['file_prefix']}.png" alt="QR code for {m['name']}" class="qr-image" loading="lazy">
            </div>
            <h3 class="qr-name">{m['name']}</h3>
            <p class="qr-file">{m['file_prefix']}.png</p>
            <div class="qr-actions">
                <a href="../Members/{m['file_prefix']}.html" target="_blank" class="action-btn btn-view">View Profile</a>
                <a href="{m['file_prefix']}.png" download="{m['file_prefix']}.png" class="action-btn btn-download">Download QR</a>
            </div>
        </div>\n\n"""

if new_qr_cards_sub:
    qrs_sub_content = qrs_sub_content.replace('<div class="qr-grid" id="qrContainer">', f'<div class="qr-grid" id="qrContainer">\n\n{new_qr_cards_sub}')

total_qrs_sub = len(re.findall(r'<div class="qr-card"', qrs_sub_content))
qrs_sub_content = re.sub(r'Total QRs Available: \d+', f'Total QRs Available: {total_qrs_sub}', qrs_sub_content)

with open("QRs/index.html", "w", encoding="utf-8") as f:
    f.write(qrs_sub_content)

print(f"Updated QRs/index.html: {total_qrs_sub} QR cards!")
print("=== ALL DONE ===")
