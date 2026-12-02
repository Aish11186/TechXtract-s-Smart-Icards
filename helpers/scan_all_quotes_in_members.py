import os
import re

print("=== ALL QUOTES IN MEMBERS FOLDER ===")

files = sorted([f for f in os.listdir("Members") if f.endswith(".html")])

for f in files:
    path = os.path.join("Members", f)
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
    
    name_m = re.search(r'<h1 class="member-name">(.*?)</h1>', content)
    name = name_m.group(1).strip() if name_m else f
    
    quote_m = re.search(r'<p class="quote-text">(.*?)</p>', content)
    quote = quote_m.group(1).strip() if quote_m else "NO QUOTE FOUND"
    
    # Check if quote looks suspicious or cut off
    clean_q = re.sub(r'&[a-z]+;|[“"”\']', '', quote).strip()
    words = clean_q.split()
    last_word = words[-1].lower() if words else ""
    
    is_suspicious = False
    if last_word in ['the', 'of', 'and', 'that', 'which', 'to', 'for', 'in', 'on', 'with', 'as', 'at', 'ur', 'a', 'an']:
        is_suspicious = True
    elif not clean_q.endswith(('.', '!', '?', '"', '”', '’', '~', '”', '😋', 'etc')):
        is_suspicious = True
        
    marker = " [*** SUSPICIOUS / CUT OFF ***]" if is_suspicious else ""
    print(f"{f} | {name} | {quote}{marker}")
