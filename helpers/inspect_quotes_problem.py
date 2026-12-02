import os
import re

print("--- CSS Quote Inspection ---")
for css_file in ["Members/style.css", "Design/style.css"]:
    if os.path.exists(css_file):
        with open(css_file, "r", encoding="utf-8") as f:
            css = f.read()
        print(f"\nIn {css_file}:")
        for m in re.finditer(r'(\.quote[^{]*\{[^}]*\})', css):
            print(m.group(1))

print("\n--- Sample Quotes from Member Pages ---")
sample_files = [f for f in os.listdir("Members") if f.endswith(".html")][:10]
for sf in sample_files:
    with open(os.path.join("Members", sf), "r", encoding="utf-8") as f:
        c = f.read()
    qm = re.search(r'<div class="quote-bottom">([\s\S]*?)</div>', c)
    if qm:
        print(f"{sf}: {qm.group(1).strip()}")
