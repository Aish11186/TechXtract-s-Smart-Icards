import os

print("Listing all files in Design:")
files = sorted(os.listdir("Design"))
html_files = [f for f in files if f.endswith(".html")]
print(f"Total HTML files in Design: {len(html_files)}")
for hf in html_files:
    print(hf)
