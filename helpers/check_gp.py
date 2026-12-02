import os
import re

for f in sorted(os.listdir('Members')):
    if f.startswith('TXT_GP_'):
        with open('Members/' + f, 'r', encoding='utf-8') as file:
            c = file.read()
        nm = re.search(r'<h1[^>]*>(.*?)</h1>', c)
        name = nm.group(1).strip() if nm else 'NO NAME'
        qm = re.search(r'<p class="quote[^"]*">(.*?)</p>', c)
        q = qm.group(1).strip() if qm else 'NO QUOTE'
        print(f'{f}: {name} | {q}')
