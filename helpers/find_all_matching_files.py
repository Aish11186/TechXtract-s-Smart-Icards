import os

def find_files(name):
    m_matches = [os.path.join("Members", f) for f in os.listdir("Members") if name.lower() in f.lower() and f.endswith(".html")]
    d_matches = [os.path.join("Design", f) for f in os.listdir("Design") if name.lower() in f.lower() and f.endswith(".html")]
    return m_matches + d_matches

names = [
    "devesh", "rohan", "aarush", "aryan_bansal", "kanha", "aadit", 
    "tanishk_lakhina", "yash_bajaj", "ayush_mittal", "ayush_prakash", 
    "agam_pandey", "madhav_vats", "aditya_singh_chauhan", "kushagra", 
    "shoham", "jiya_kumari"
]

print("Matches across Members and Design:")
for n in names:
    files = find_files(n)
    print(f"\n{n}:")
    for f in files:
        print(" ", f)
