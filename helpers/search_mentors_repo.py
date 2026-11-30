import os
import re

for root, dirs, files in os.walk('.'):
    # skip .git or node_modules
    if '.git' in root:
        continue
    for f in files:
        if f.endswith(('.html', '.txt', '.json', '.pdf')):
            path = os.path.join(root, f)
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as file:
                    content = file.read()
                    if 'mentor' in content.lower():
                        matches = re.findall(r'.{0,40}mentor.{0,40}', content, re.IGNORECASE)
                        print(f"File {path}: {len(matches)} matches")
                        for m in matches[:5]:
                            print(f"   {m.strip()}")
            except Exception as e:
                pass
