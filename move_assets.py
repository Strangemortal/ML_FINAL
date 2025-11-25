import os
import shutil

src_dir = r"C:\Users\bhara\.gemini\antigravity\brain\38a9c074-8e69-40b4-89f6-8222bba9e187"
dst_dir = r"c:\Users\bhara\OneDrive\Desktop\dsa\ml_2\assets"

if not os.path.exists(dst_dir):
    os.makedirs(dst_dir)
    print(f"Created {dst_dir}")

files = ["dashboard_screenshot.png", "simulation_screenshot.png"]

for f in files:
    src = os.path.join(src_dir, f)
    dst = os.path.join(dst_dir, f)
    if os.path.exists(src):
        shutil.move(src, dst)
        print(f"Moved {f}")
    elif os.path.exists(dst):
        print(f"{f} already in destination")
    else:
        print(f"Source {f} not found")
