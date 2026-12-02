import fitz
import glob
import os
import re

print("=== PARSING ALL PDFS FOR COMPLETE MEMBER QUOTES ===")

# Function to clean quote
def clean_quote(text):
    # Remove leading/trailing quotes and spaces
    t = text.strip()
    t = re.sub(r'^[“"”\']+|[“"”\']+$', '', t).strip()
    return t

member_quotes = {}

# Process PDFs in order, with 'full.pdf' being primary
pdf_list = [
    "Design/Techxtract website information.pdf",
    "Design/Techxtract website information (2).pdf",
    "Design/Techxtract website information (3).pdf",
    "Design/Techxtract website information full.pdf"
]

stop_keywords = [
    r'^branch\b', r'^batch\b', r'^linkedin\b', r'^github\b', r'^portfolio\b',
    r'^leetcode\b', r'^\(any other', r'^technical\b', r'^dsa\b', r'^frontend\b',
    r'^backend\b', r'^graphics\b', r'^operations\b', r'^public\b', r'^social\b',
    r'^name\s*[-:]', r'^quote\b'
]

def is_stop_line(line):
    l = line.strip().lower()
    if not l:
        return True
    for pat in stop_keywords:
        if re.search(pat, l):
            return True
    return False

for pdf_path in pdf_list:
    if not os.path.exists(pdf_path):
        continue
    doc = fitz.open(pdf_path)
    print(f"\nProcessing {pdf_path} ({len(doc)} pages)...")
    
    for page_idx in range(len(doc)):
        page_text = doc[page_idx].get_text()
        if not page_text.strip():
            continue
        
        lines = [l.strip() for l in page_text.splitlines() if l.strip()]
        
        # Look for member name on page
        # Usually one of the first few non-empty lines that doesn't start with Branch, Batch, etc.
        # Let's find quote index
        q_start_idx = -1
        for idx, l in enumerate(lines):
            if re.search(r'^(quote\s*[-:]|quote\b)', l, re.IGNORECASE):
                q_start_idx = idx
                break
                
        if q_start_idx == -1:
            continue
            
        # Extract quote text
        first_q_line = lines[q_start_idx]
        # Remove 'Quote:' prefix
        q_body = re.sub(r'^(quote\s*[-:]+|quote\b\s*[-:]*)\s*', '', first_q_line, flags=re.IGNORECASE).strip()
        
        collected_lines = [q_body] if q_body else []
        
        # Check subsequent lines
        has_closed = False
        if q_body:
            # Check if quote started with " or “ and ended with " or ”
            if (q_body.startswith('“') or q_body.startswith('"')) and (q_body.endswith('”') or q_body.endswith('"')) and len(q_body) > 2:
                has_closed = True
                
        if not has_closed:
            for next_line in lines[q_start_idx + 1:]:
                if is_stop_line(next_line):
                    break
                # If next line looks like a person's name or title
                if re.match(r'^[A-Z][a-z]+ [A-Z][a-z]+$', next_line) and len(collected_lines) > 0 and (collected_lines[-1].endswith('.') or collected_lines[-1].endswith('”') or collected_lines[-1].endswith('"')):
                    break
                collected_lines.append(next_line)
                if next_line.endswith('”') or next_line.endswith('"'):
                    break
                    
        full_quote_text = " ".join([cl for cl in collected_lines if cl]).strip()
        
        # Find person's name on this page
        # It's usually in lines before q_start_idx
        # Candidates:
        person_name = None
        for l in lines[:q_start_idx]:
            l_clean = l.replace('\u200b', '').strip()
            # Skip designations, instructions, headers
            if is_stop_line(l_clean) or "picture" in l_clean.lower() or "background" in l_clean.lower() or "team" in l_clean.lower() or "head" in l_clean.lower() or "lead" in l_clean.lower() or "cluster" in l_clean.lower() or "member" in l_clean.lower():
                continue
            if len(l_clean) > 2 and len(l_clean) < 40:
                person_name = l_clean
                break
                
        # If not found before, check if name is in lines after quote or on preceding page
        if not person_name:
            # check line 0
            person_name = lines[0].replace('\u200b', '').strip()
            
        if person_name and full_quote_text:
            # Clean name
            person_name = re.sub(r'^(name\s*[-:]+|mr\.|ms\.)\s*', '', person_name, flags=re.IGNORECASE).strip()
            # Clean quote
            clean_q = clean_quote(full_quote_text)
            member_quotes[person_name] = clean_q
            print(f"  Page {page_idx+1}: [{person_name}] -> \"{clean_q}\"")

print(f"\nTotal distinct member quotes extracted: {len(member_quotes)}")
