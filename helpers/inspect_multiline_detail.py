with open("C:/Users/hp/.gemini/antigravity/brain/eb9f39fc-79b5-4440-9d41-1b8ce71411a3/.system_generated/steps/2085/output.txt", "r", encoding="utf-8") as f:
    text = f.read()

pages = text.split("Page ")

for p in pages[1:]:
    lines = [l.strip() for l in p.splitlines() if l.strip()]
    p_num = lines[0].replace(':', '')
    
    # find lines with |
    pipe_lines = [l[1:].strip() for l in lines if l.startswith('|')]
    
    # find where Quote is
    q_indices = [i for i, l in enumerate(pipe_lines) if 'quote' in l.lower() or l.startswith('“') or l.startswith('"')]
    
    for qi in q_indices:
        q_line = pipe_lines[qi]
        # check following lines
        following = pipe_lines[qi+1:]
        print(f"P.{p_num} | {q_line}")
        for fl in following:
            if not any(fl.lower().startswith(x) for x in ['branch', 'batch', 'linkedin', 'github', 'portfolio', 'leetcode', 'cluster', 'team']):
                print(f"    --> {fl}")
            else:
                break
