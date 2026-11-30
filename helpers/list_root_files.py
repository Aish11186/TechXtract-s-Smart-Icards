import os

files = os.listdir('.')
print("Root directory contents:")
for f in sorted(files):
    is_dir = os.path.isdir(f)
    print(f"  {'[DIR] ' if is_dir else '      '}{f}")
