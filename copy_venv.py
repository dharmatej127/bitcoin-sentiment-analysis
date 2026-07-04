import os
import shutil

# Get current workspace directory and traverse dynamically
current_dir = os.path.abspath(os.path.dirname(__file__))
parent_dir = os.path.dirname(current_dir)
src = os.path.join(parent_dir, "MLOps Engineering", "venv")
dst = os.path.join(current_dir, "venv")

if os.path.exists(dst):
    shutil.rmtree(dst)

print(f"Dynamic Src: {src}")
print(f"Dynamic Dst: {dst}")

print("Copying venv...")
shutil.copytree(src, dst)
print("Venv copied successfully!")
