import os
import glob

def patch_notebook(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replacements for CPU instead of GPU
    original_content = content
    content = content.replace("'device': 'GPU'", "'device': 'CPU'")
    content = content.replace('"device": "GPU"', '"device": "CPU"')
    content = content.replace("cp.CUOPT", "cp.CLARABEL")

    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Patched {filepath}")

if __name__ == "__main__":
    for filepath in glob.glob('notebooks/*.ipynb'):
        patch_notebook(filepath)
