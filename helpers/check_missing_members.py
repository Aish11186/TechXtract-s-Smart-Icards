import os

with open("helpers/pdf_full_dump.txt", "r", encoding="utf-8") as f:
    pdf_text = f.read().lower()

placeholder_files = [
    "TXT_GNRL_SECR_Sachin_Gautam.html",
    "TXT_GP_007_Devesh_Maan.html",
    "TXT_GP_008_Dhairya.html",
    "TXT_GP_011_Parth_Agarwal.html",
    "TXT_GP_012_Raghvendra_Singh.html",
    "TXT_GP_01_Saksham_Sonker.html",
    "TXT_OT_0011_Ryan_Prince.html",
    "TXT_OT_0012_Shubham.html",
    "TXT_OT_0014_Vansh_Jethwani.html",
    "TXT_OT_004_Aadit_Parti.html",
    "TXT_OT_009_Palak_Kumar.html",
    "TXT_OT_01_Aditya_Bansal.html",
    "TXT_PRESIDENT_HITESH_TYAGI.html",
    "TXT_PR_0010_Nalin_Kumar_Sharma.html",
    "TXT_PR_0020_Sarthak.html",
    "TXT_PR_007_Gaurav_Kumar_Jha.html",
    "TXT_PR_011_Pratham_Jha.html",
    "TXT_PR_02_Jatin.html",
    "TXT_PR_03_Ashish.html",
    "TXT_SM_003_Anand_Raj_Pathak.html",
    "TXT_SM_004_Saksham.html",
    "TXT_SM_005_Bhavuk_Gupta.html",
    "TXT_SM_006_Saksham_Jain.html",
    "TXT_SM_01_Tanuj_Kumar.html",
    "TXT_TH_005_Ishaan_Choudhary.html",
    "TXT_TH_006_Ishita_Garg.html",
    "TXT_TH_007_Ishitya_Aggarwal.html",
    "TXT_TH_008_Kaushik_Upadhyayula.html",
    "TXT_TH_010_Kunal_Kapoor.html",
    "TXT_TH_011_Manya_Jain.html",
    "TXT_TH_012_Mudit_Bhatia.html",
    "TXT_TH_013_Navya_Jain.html",
    "TXT_TH_015_Saaransh.html",
    "TXT_TH_016_Sanchit_Ramola.html",
    "TXT_TH_017_Vihaan_Goyal.html",
    "TXT_TH_018_Vinayak_Gupta.html",
    "TXT_TH_A_007_Mohammad_Shaya.html",
    "TXT_TH_A_01_Tanishq.html",
    "TXT_TH_B_004_Shashwat_Khanduja.html",
    "TXT_TH_D_004_Lavish.html",
    "TXT_TH_F_008_Krishna_Goyal.html",
    "TXT_VICE_PRESIDENT_Yaniya.html"
]

print("Checking if any of the 42 placeholder members appear in the PDF:")
for pf in placeholder_files:
    # clean name
    clean = pf.replace(".html", "").replace("TXT_", "").replace("TH_", "").replace("GP_", "").replace("OT_", "").replace("PR_", "").replace("SM_", "")
    # remove leading numbers
    parts = clean.split("_")
    name_parts = [p for p in parts if not p.isdigit() and len(p) > 2 and p not in ['a', 'b', 'd', 'f', 'gnrl', 'secr', 'president', 'vice']]
    full_name = " ".join(name_parts).lower()
    
    # check if full_name in pdf_text
    found = False
    if full_name and full_name in pdf_text:
        found = True
    elif any(np in pdf_text for np in name_parts if len(np) > 4):
        # check
        pass
    if found:
        print(f"FOUND IN PDF: {pf} -> {full_name}")
    else:
        # check each name part
        for np in name_parts:
            if len(np) > 3 and np in pdf_text:
                print(f"  Partial match for {pf}: '{np}' in PDF")
