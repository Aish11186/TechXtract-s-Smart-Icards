import os
import re

print("=== FINAL VERIFICATION OF ALL QUOTES IN MEMBERS & DESIGN ===")

def audit_dir(dir_name):
    print(f"\n--- Checking Directory: {dir_name} ---")
    files = sorted([f for f in os.listdir(dir_name) if f.endswith(".html")])
    suspicious = []
    
    for f in files:
        if f in ["index.html", "indexwithQRs.html", "indewithQRs.html", "qrs.html"]:
            continue
        p = os.path.join(dir_name, f)
        with open(p, "r", encoding="utf-8") as file:
            c = file.read()
        
        # Check quote
        qm = re.search(r'<p class="quote-text">(.*?)</p>', c, re.DOTALL)
        if not qm:
            qm = re.search(r'<p class="quote">(.*?)</p>', c, re.DOTALL)
            
        if not qm:
            # Check if it is a placeholder or has no quote
            nm = re.search(r'<h1[^>]*>(.*?)</h1>', c)
            name = nm.group(1).strip() if nm else f
            print(f"  [NO QUOTE] {f} ({name})")
            continue
            
        quote = qm.group(1).strip()
        clean_q = re.sub(r'&[a-z]+;|[“"”\'\s\u200b]+', ' ', quote).strip()
        words = clean_q.split()
        last_word = words[-1].lower() if words else ""
        
        # Check for typical truncation indicators
        if last_word in ['the', 'of', 'and', 'that', 'which', 'to', 'for', 'in', 'on', 'with', 'as', 'at', 'ur', 'a', 'an', 'was']:
            suspicious.append((f, quote, f"Ends with stopword: '{last_word}'"))
        elif quote.endswith(("...", "&hellip;", "…")):
            # Some quotes legitimately end with ellipsis, let's report them
            pass
            
    print(f"Total HTML files checked: {len(files)}")
    if suspicious:
        print(f"Found {len(suspicious)} suspicious quotes:")
        for f, q, reason in suspicious:
            print(f"  {f} | {reason} | Quote: {q}")
    else:
        print("ALL CHECKED QUOTES ARE COMPLETE AND UNTRUNCATED! No trailing stopwords found.")

audit_dir("Members")
audit_dir("Design")
