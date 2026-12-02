import os
import re

print("=== APPLYING QUOTE FIXES TO MEMBERS AND DESIGN FILES ===")

# Explicit list of replacements:
# (file_path, old_pattern_or_search, new_quote_html)
replacements = [
    # 1. Devesh Kumar
    ("Members/TXT_PR_01_Devesh.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Do not spoil what you have by desiring what you have not; remember that what you now have was once among the things you only hoped for.&rdquo;</p>'),
    ("Design/devesh.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Do not spoil what you have by desiring what you have not; remember that what you now have was once among the things you only hoped for.&rdquo;</p>'),

    # 2. Rohan Sharma
    ("Members/TXT_OT_03_Rohan.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Never allow others to influence to ur decisions!! Beoz at the end, It’s not them who face the Consequences.&rdquo;</p>'),
    ("Design/rohan.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Never allow others to influence to ur decisions!! Beoz at the end, It’s not them who face the Consequences.&rdquo;</p>'),

    # 3. Aarush Chugh
    ("Members/TXT_TH_A_002_Aarush_Chugh.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;You can sit with a hundred scientists, but life’s experiments will still make a fool out of you before they make you wise.&rdquo;</p>'),
    ("Design/aarush_chugh.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;You can sit with a hundred scientists, but life’s experiments will still make a fool out of you before they make you wise.&rdquo;</p>'),

    # 4. Aryan Bansal
    ("Members/TXT_TH_A_004_Aryan_Bansal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;The goal is not to be better than everyone. It&#x27;s to become someone I once thought was impossible.&rdquo;</p>'),
    ("Design/aryan_bansal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;The goal is not to be better than everyone. It&#x27;s to become someone I once thought was impossible.&rdquo;</p>'),

    # 5. Kanha Gupta
    ("Members/TXT_TH_D_003_Kanha.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Never give up!&rdquo;</p>'),
    ("Design/kanha.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Never give up!&rdquo;</p>'),

    # 6. Tanishk Lakhina
    ("Members/TXT_TH_F_006_Tanishk_Lakhina.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Building skills, creating solutions, and evolving with every challenge&rdquo;</p>'),
    ("Design/tanishk_lakhina.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Building skills, creating solutions, and evolving with every challenge&rdquo;</p>'),

    # 7. Ayush Mittal
    ("Members/TXT_TH_02_Ayush_Mittal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Dream big. Stay focused. Let your work speak.&rdquo;</p>'),
    ("Design/ayush_mittal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Dream big. Stay focused. Let your work speak.&rdquo;</p>'),

    # 8. Ayush Prakash
    ("Members/TXT_OT_005_Ayush_Prakash.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Code is like humor. When you have to explain it, it’s bad.&rdquo;</p>'),
    ("Design/ayush_prakash.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Code is like humor. When you have to explain it, it’s bad.&rdquo;</p>'),

    # 9. Agam Pandey
    ("Members/TXT_TH_F_002_Agam_Pandey.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Growth begins when you stop allowing negativity to define you.&rdquo;</p>'),
    ("Design/agam_pandey.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Growth begins when you stop allowing negativity to define you.&rdquo;</p>'),

    # 10. Madhav Vats
    ("Members/TXT_TH_F_004_Madhav_Vats.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;It does not matter how slowly you go as long as you do not stop.&rdquo;</p>'),
    ("Design/madhav_vats.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;It does not matter how slowly you go as long as you do not stop.&rdquo;</p>'),

    # 11. Dev Raj
    ("Members/TXT_PR_006_Dev_Raj.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;The person who tries to do everything accomplishes nothing.&rdquo;</p>'),
    ("Design/dev_raj.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;The person who tries to do everything accomplishes nothing.&rdquo;</p>'),

    # 12. Sara Jain
    ("Members/TXT_PR_0015_Sara_Jain.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;im the reason there’s a rule against whatever i just did&rdquo;</p>'),
    ("Design/sara_jain.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;im the reason there’s a rule against whatever i just did&rdquo;</p>'),

    # 13. Tanvi Nagar
    ("Members/TXT_TH_F_007_Tanvi_Nagar.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;everything you lose is a step you take&rdquo;</p>'),
    ("Design/tanvi_nagar.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;everything you lose is a step you take&rdquo;</p>'),

    # 14. Harshita Agarwal
    ("Members/TXT_OT_007_Harshita_Agarwal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Accept reality, don&#x27;t expect perfection.&rdquo;</p>'),
    ("Design/harshita_agarwal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Accept reality, don&#x27;t expect perfection.&rdquo;</p>'),

    # 15. Shoham Goyal
    ("Members/Shoham_Goyal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Do what you can, with what you have, where you are.&rdquo;</p>'),
    ("Design/shoham_goyal.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;Do what you can, with what you have, where you are.&rdquo;</p>'),

    # 16. Yash Bajaj
    ("Members/TXT_PR_0019_Yash_Bajaj.html",
     r'<p class="quote-text">.*?</p>',
     '<p class="quote-text">&ldquo;walk like a king, or walk like you don&#x27;t care who the king is&rdquo;</p>')
]

for file_path, pattern, new_tag in replacements:
    if not os.path.exists(file_path):
        print(f"[SKIP] File not found: {file_path}")
        continue
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    if re.search(pattern, content, re.DOTALL):
        updated = re.sub(pattern, new_tag, content, count=1, flags=re.DOTALL)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(updated)
        print(f"[UPDATED] {file_path}")
    else:
        print(f"[NOT MATCHED] {file_path} pattern: {pattern}")

# Special update for Yash Bajaj (TXT_PR_0019_Yash_Bajaj.html) to ensure his name/dept are also correct
yb_path = "Members/TXT_PR_0019_Yash_Bajaj.html"
if os.path.exists(yb_path):
    with open(yb_path, "r", encoding="utf-8") as f:
        yb_content = f.read()
    yb_content = re.sub(r'<h1 class="member-name">.*?</h1>', '<h1 class="member-name">Yash Bajaj</h1>', yb_content)
    yb_content = re.sub(r'<p class="member-position">.*?</p>', '<p class="member-position">Public Relations</p>', yb_content)
    yb_content = re.sub(r'<span class="meta-value">CSE</span>', '<span class="meta-value">CST</span>', yb_content)
    yb_content = re.sub(r'<span class="meta-value">2026–2030</span>', '<span class="meta-value">2025–2029</span>', yb_content)
    yb_content = re.sub(r'href="https://www\.linkedin\.com/in/yash-beniwal-3ba02b430/"', 'href="https://www.linkedin.com/in/yash-bajaj-12a35a418?utm_source=share_via&utm_content=profile&utm_medium=member_android"', yb_content)
    with open(yb_path, "w", encoding="utf-8") as f:
        f.write(yb_content)
    print("[UPDATED YASH BAJAJ DETAILS] Members/TXT_PR_0019_Yash_Bajaj.html")

print("\nFinished applying specific quote updates.")
