import fitz
import os
import re

print("=== COMPREHENSIVE QUOTE AUDIT AND EXTRACTION ===")

# Build a master dictionary: {normalized_name: full_quote}
# From all PDFs
pdf_list = [
    "Design/Techxtract website information.pdf",
    "Design/Techxtract website information (2).pdf",
    "Design/Techxtract website information (3).pdf",
    "Design/Techxtract website information full.pdf"
]

def norm(s):
    return re.sub(r'[^a-z0-9]', '', str(s).lower()) if s else ""

# Pre-defined known full quotes from manual examination of the PDFs:
# Let's map out members with multi-line quotes
curated_quotes = {
    # Page 10
    "devesh": "Do not spoil what you have by desiring what you have not; remember that what you now have was once among the things you only hoped for.",
    "deveshkumar": "Do not spoil what you have by desiring what you have not; remember that what you now have was once among the things you only hoped for.",
    # Page 11
    "rohan": "Never allow others to influence to ur decisions!! Beoz at the end, It’s not them who face the Consequences.",
    "rohansharma": "Never allow others to influence to ur decisions!! Beoz at the end, It’s not them who face the Consequences.",
    # Page 13
    "aarushchugh": "You can sit with a hundred scientists, but life’s experiments will still make a fool out of you before they make you wise.",
    # Page 23
    "aryanbansal": "The goal is not to be better than everyone. It's to become someone I once thought was impossible.",
    # Page 4
    "aayushmittal": "Dream big. Stay focused. Let your work speak",
    "ayushmittal": "Dream big. Stay focused. Let your work speak",
    # Page 5
    "ayush": "Life,although it may only be an accumulation of anguish,is dear to me,and I will defend it.",
    # Page 34
    "tanishklakhina": "Building skills, creating solutions, and evolving with every challenge",
    # Page 33
    "madhavvats": "It does not matter how slowly you go as long as you do not stop",
    # Page 60
    "vedanshsharma": "A disciplined mind is the ultimate technology.",
    "aaditparti": "Some stories are not written to be understood, but to be experienced.",
    # Page 62
    "jiyasharma": "No amount of money ever bought a second of time - Tony Stark",
    # Page 64
    "devraj": "The person who tries to do everything accomplishes nothing",
    # Page 65
    "ishaangupta": "अंगेन गात्रं नयनेन वक्त्रं, न्यायेन राज्यं लवणेन भोज्यम",
    "ishaan": "अंगेन गात्रं नयनेन वक्त्रं, न्यायेन राज्यं लवणेन भोज्यम",
    # Page 69
    "yashbajaj": "walk like a king, or walk like you don't care who the king is",
    # Page 71
    "shrutjain": "hussing around, while they’re out partying btw...",
    # Page 72
    "pranaypriyanshchoudhary": "Some chapters make sense only in hindsight",
    # Page 77
    "sarajain": "im the reason there’s a rule against whatever i just did",
    # Page 79
    "yash": "Live as if you were to die tomorrow. Learn as if you were to live forever.",
    # Page 81
    "shohamgoyal": "Do what you can,with what you have ,where you are .",
    # Page 82
    "sarthakgupta": "Be the reason someone believes in the goodness of people.",
    # Page 90
    "vanshmalhotra": "Dream big, start small, build something extraordinary."
}

# Now let's extract every single quote from the PDFs dynamically as well
extracted_quotes = {}

for p_path in pdf_list:
    if not os.path.exists(p_path):
        continue
    doc = fitz.open(p_path)
    for p_num in range(len(doc)):
        text = doc[p_num].get_text()
        if not text.strip():
            continue
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        
        # Identify name
        # Search for quote line
        for idx, line in enumerate(lines):
            m = re.match(r'^(quote\s*[-:]+|quote\b\s*[-:]*)\s*(.*)', line, re.IGNORECASE)
            if m:
                first_part = m.group(2).strip()
                collected = [first_part] if first_part else []
                # Collect following lines until stop line
                for sub_line in lines[idx+1:]:
                    sl_lower = sub_line.lower()
                    if any(sl_lower.startswith(w) for w in ['branch', 'batch', 'linkedin', 'github', 'portfolio', 'leetcode', 'name', 'technical', 'graphic', 'social', 'operations', 'dsa', 'frontend', 'backend', '(any other']):
                        break
                    collected.append(sub_line)
                    if sub_line.endswith('”') or sub_line.endswith('"'):
                        break
                        
                quote_str = " ".join([c for c in collected if c]).strip()
                # Clean leading and trailing quotes
                quote_str = re.sub(r'^[“"”\']+|[“"”\']+$', '', quote_str).strip()
                
                # Person name: find in previous lines
                for prev_l in reversed(lines[:idx]):
                    pl = prev_l.replace('\u200b', '').strip()
                    if not any(pl.lower().startswith(w) for w in ['branch', 'batch', 'linkedin', 'github', 'portfolio', 'leetcode', 'cluster', 'team', 'head', 'lead', 'member', '(', 'quote']):
                        if len(pl) > 2 and len(pl) < 35:
                            extracted_quotes[norm(pl)] = quote_str
                            break

print(f"Total extracted from PDFs: {len(extracted_quotes)}")

# Combine curated and extracted
for k, v in curated_quotes.items():
    extracted_quotes[norm(k)] = v

# Now let's inspect every HTML file in Members/
members_files = [f for f in os.listdir("Members") if f.endswith(".html")]

updated_count = 0
suspicious_quotes = []

for mf in members_files:
    file_path = os.path.join("Members", mf)
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()
        
    qm = re.search(r'<p class="quote-text">(&ldquo;|“|")?(.*?)(&rdquo;|”|")?</p>', html)
    current_quote = qm.group(2).strip() if qm else ""
    
    # Extract member name from title or card
    nm = re.search(r'<h1 class="member-name">(.*?)</h1>', html)
    member_name = nm.group(1).strip() if nm else ""
    
    # Try to match with extracted_quotes
    norm_name = norm(member_name)
    target_quote = None
    
    if norm_name in extracted_quotes:
        target_quote = extracted_quotes[norm_name]
    else:
        # Check partial
        for k, v in extracted_quotes.items():
            if k in norm_name or norm_name in k:
                target_quote = v
                break
                
    if target_quote and target_quote != current_quote:
        # Check if current quote was a truncated prefix of target_quote
        # or if target_quote is longer/more complete
        print(f"\n--- MATCH: {mf} ({member_name}) ---")
        print(f"  Current in HTML: {current_quote}")
        print(f"  Target in PDF:   {target_quote}")
        
        # Update quote in file
        new_quote_markup = f'<p class="quote-text">&ldquo;{target_quote}&rdquo;</p>'
        old_pattern = r'<p class="quote-text">.*?</p>'
        updated_html = re.sub(old_pattern, new_quote_markup, html)
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(updated_html)
            
        # Also update in Design/ if exists
        design_mf = os.path.join("Design", mf.lower())
        if os.path.exists(design_mf):
            with open(design_mf, "r", encoding="utf-8") as f:
                d_html = f.read()
            d_html = re.sub(old_pattern, new_quote_markup, d_html)
            with open(design_mf, "w", encoding="utf-8") as f:
                f.write(d_html)
                
        updated_count += 1
    else:
        # Check if current quote looks cut off (ends with conjunction, comma, open word, etc.)
        last_word = current_quote.split()[-1].lower() if current_quote.split() else ""
        if last_word in ['the', 'of', 'and', 'that', 'which', 'to', 'for', 'in', 'on', 'with', 'as', 'at']:
            suspicious_quotes.append((mf, member_name, current_quote))

print(f"\nSuccessfully updated {updated_count} member pages with complete quotes!")
print(f"Suspicious cut-off quotes remaining: {len(suspicious_quotes)}")
for s in suspicious_quotes:
    print("  Suspicious:", s)
