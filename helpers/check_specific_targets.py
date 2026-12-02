import os
import re

targets_members = [
    "TXT_PR_01_Devesh.html",
    "TXT_OT_03_Rohan.html",
    "TXT_TH_A_002_Aarush_Chugh.html",
    "TXT_TH_A_004_Aryan_Bansal.html",
    "TXT_TH_D_003_Kanha.html",
    "TXT_OT_004_Aadit_Parti.html",
    "TXT_TH_F_006_Tanishk_Lakhina.html",
    "TXT_PR_0019_Yash_Bajaj.html",
    "TXT_GP_007_Devesh_Maan.html",
    "TXT_OT_0013_Vedansh_Sharma.html",
    "Aditya_Singh_Chauhan.html",
    "Kushagra_Chhabra.html",
    "Shoham_Goyal.html",
    "Jiya_Kumari.html"
]

targets_design = [
    "devesh.html",
    "rohan.html",
    "aarush_chugh.html",
    "aryan_bansal.html",
    "kanha.html",
    "tanishk_lakhina.html",
    "yash.html",
    "vedansh_sharma.html",
    "aditya_singh_chauhan.html",
    "kushagra_chhabra.html",
    "shoham_goyal.html",
    "jiya_kumari.html"
]

print("--- MEMBERS TARGETS CURRENT CONTENT ---")
for tm in targets_members:
    p = os.path.join("Members", tm)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            c = f.read()
        qm = re.search(r'<p class="quote-text">(.*?)</p>', c, re.DOTALL)
        q = qm.group(1).strip() if qm else "NO QUOTE"
        print(f"{tm}: {q}")
    else:
        print(f"{tm}: FILE NOT FOUND")

print("\n--- DESIGN TARGETS CURRENT CONTENT ---")
for td in targets_design:
    p = os.path.join("Design", td)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            c = f.read()
        qm = re.search(r'<p class="quote-text">(.*?)</p>', c, re.DOTALL)
        if not qm:
            qm = re.search(r'<p class="quote">(.*?)</p>', c, re.DOTALL)
        q = qm.group(1).strip() if qm else "NO QUOTE"
        print(f"{td}: {q}")
    else:
        print(f"{td}: FILE NOT FOUND")
