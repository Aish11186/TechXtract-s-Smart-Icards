import fitz

doc = fitz.open("Design/Techxtract website information full.pdf")

# Inspect specific pages where name wasn't immediately first line
target_pages = [8, 12, 13, 23, 30, 48, 51, 58, 60, 69, 75, 77, 84, 85, 89]

for p_num in target_pages:
    print(f"\n==================== PAGE {p_num} ====================")
    text = doc[p_num - 1].get_text()
    for l in text.splitlines():
        if l.strip():
            print("  ", l.strip())
    # Also check if name was on preceding page at the bottom
    if p_num > 1:
        prev_lines = [l.strip() for l in doc[p_num - 2].get_text().splitlines() if l.strip()]
        print(f"  [End of Page {p_num-1}]:", prev_lines[-3:])
