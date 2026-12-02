import fitz
import glob
import os
import re

print("=== PARSING ALL PDF PAGES FOR NAMES AND QUOTES ===")

# Unique PDFs
pdf_paths = [
    "Design/Techxtract website information full.pdf",
    "Design/Techxtract website information (2).pdf",
    "Design/Techxtract website information (3).pdf",
    "Design/Techxtract website information.pdf"
]

extracted = []

for pdf_path in pdf_paths:
    if not os.path.exists(pdf_path):
        continue
    doc = fitz.open(pdf_path)
    for p_num in range(len(doc)):
        text = doc[p_num].get_text()
        if not text.strip():
            continue
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        
        # Check if this page has member details
        # Usually top line has member name or code, or somewhere has "Quote:"
        name = lines[0] if lines else ""
        
        # Look for quote
        quote_lines = []
        q_idx = -1
        for idx, line in enumerate(lines):
            # check if line starts with quote: or has quote
            if re.match(r'^quote\s*[:\-]', line, re.IGNORECASE) or line.lower() == 'quote:' or line.lower() == 'quote':
                q_idx = idx
                break
        
        if q_idx != -1:
            raw_q = lines[q_idx]
            # Strip "Quote:" prefix
            content_q = re.sub(r'^quote\s*[:\-]\s*', '', raw_q, flags=re.IGNORECASE).strip()
            quote_parts = [content_q] if content_q else []
            
            # Look at following lines until next section header
            # Known headers: Branch, Batch, Team, Cluster, Department, LinkedIn, GitHub, LeetCode, CodeChef, HackerRank, Instagram, Portfolio, Contact, Email, Phone
            stop_headers = ['branch', 'batch', 'team', 'cluster', 'department', 'vertical', 'linkedin', 'github', 'leetcode', 'codechef', 'hackerrank', 'instagram', 'portfolio', 'contact', 'email', 'phone', 'role', 'designation', 'year']
            
            for next_line in lines[q_idx+1:]:
                # check if next_line starts with any stop header
                is_header = False
                for sh in stop_headers:
                    if re.match(rf'^{sh}\s*[:\-]', next_line, re.IGNORECASE) or next_line.lower() == sh:
                        is_header = True
                        break
                if is_header:
                    break
                # Also if it's a URL or contains http / www
                if 'http' in next_line.lower() or 'www.' in next_line.lower() or 'linkedin.com' in next_line.lower() or 'github.com' in next_line.lower():
                    break
                quote_parts.append(next_line)
            
            full_quote = " ".join([p for p in quote_parts if p]).strip()
            # clean up quotes surrounding
            clean_quote = full_quote.strip('“"”\'')
            extracted.append({
                "pdf": os.path.basename(pdf_path),
                "page": p_num + 1,
                "first_line": lines[0],
                "all_lines": lines,
                "quote_parts": quote_parts,
                "full_quote": full_quote,
                "clean_quote": clean_quote
            })

print(f"Extracted {len(extracted)} quotes from PDFs.\n")

# Let's inspect any quotes that have multiple parts (multi-line quotes)
multiline_quotes = [e for e in extracted if len(e['quote_parts']) > 1]
print(f"Found {len(multiline_quotes)} multi-line quotes:")
for m in multiline_quotes:
    print(f"\nPDF: {m['pdf']} | P.{m['page']} | Header: {m['first_line']}")
    print(f"  Parts: {m['quote_parts']}")
    print(f"  Joined: {m['clean_quote']}")
