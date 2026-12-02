import os
import re

for d in ["Design", "Members"]:
    for f in os.listdir(d):
        if not f.endswith(".html"):
            continue
        if any(x in f.lower() for x in ["yash", "aadit", "devesh", "kanha", "rohan", "aarush", "aryan"]):
            p = os.path.join(d, f)
            with open(p, "r", encoding="utf-8", errors="ignore") as file:
                c = file.read()
            nm = re.search(r'<h1[^>]*>(.*?)</h1>', c)
            name = nm.group(1).strip() if nm else "NO NAME"
            qm = re.search(r'<p class="quote[^"]*">(.*?)</p>', c)
            quote = qm.group(1).strip() if qm else "NO QUOTE"
            print(f"{p} -> Name: {name} | Quote: {quote}")
