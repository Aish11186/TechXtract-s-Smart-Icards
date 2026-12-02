import os
import re

print("=== CHECKING FILES IN MEMBERS AND DESIGN ===")

members_files = sorted([f for f in os.listdir("Members") if f.endswith(".html")])
design_files = sorted([f for f in os.listdir("Design") if f.endswith(".html")])

print(f"Total HTML files in Members: {len(members_files)}")
print(f"Total HTML files in Design: {len(design_files)}")

# Let's inspect all files in Members and Design to see current quotes
def get_quote(path):
    with open(path, "r", encoding="utf-8") as f:
        c = f.read()
    m = re.search(r'<p class="quote-text">(.*?)</p>', c, re.DOTALL)
    if m:
        return m.group(1).strip()
    m2 = re.search(r'<p class="quote">(.*?)</p>', c, re.DOTALL)
    if m2:
        return m2.group(1).strip()
    return "NO QUOTE"

print("\n--- SAMPLE QUOTES IN MEMBERS ---")
for f in members_files[:10]:
    print(f"{f}: {get_quote(os.path.join('Members', f))}")

print("\n--- SAMPLE QUOTES IN DESIGN ---")
for f in design_files[:10]:
    print(f"{f}: {get_quote(os.path.join('Design', f))}")
