import fitz
import re

doc = fitz.open("Design/Techxtract website information full.pdf")

print(f"Total pages: {len(doc)}")

multi_line_quotes = []
all_quotes = []

for i in range(len(doc)):
    text = doc[i].get_text()
    if not text.strip():
        continue
    
    # Find quote
    # Look for Quote: or quote:
    q_match = re.search(r'Quote\s*:\s*(.*)', text, re.DOTALL | re.IGNORECASE)
    if q_match:
        raw_quote_section = q_match.group(1).strip()
        # Look at lines after Quote:
        lines = [l.strip() for l in raw_quote_section.splitlines() if l.strip()]
        
        # Determine the member name
        # Often the first line of the page or preceding page
        first_lines = [l.strip() for l in text.splitlines() if l.strip()]
        first_few = first_lines[:3]
        
        all_quotes.append({
            "page": i + 1,
            "header": first_few,
            "quote_lines": lines
        })

print(f"Found {len(all_quotes)} pages with quotes!")
for q in all_quotes[:30]:
    print(f"\nPage {q['page']} - Header: {q['header']}")
    print(f"Quote lines ({len(q['quote_lines'])} lines):")
    for l in q['quote_lines']:
        print("  >", l)
