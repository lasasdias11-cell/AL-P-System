import re
import os

with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

print("File size:", len(text), "chars, lines:", len(text.splitlines()))

# Find imports
imports = re.findall(r'import\s+[\s\S]*?from\s+[\'"][^\'"]+[\'"];?', text)
print("\n--- IMPORTS ---")
for imp in imports:
    print(imp.strip())

# Check for "Comm." in all files
print("\n--- 'Comm.' SEARCH ---")
for fname in ['index.html', 'styles.css', 'app.js', 'firebase-config.js', 'firestore.rules']:
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    matches = [m.start() for m in re.finditer(r'Comm\.', content, re.IGNORECASE)]
    if matches:
        print(f"Found 'Comm.' in {fname}: {len(matches)} matches")
        for idx in matches[:5]:
            start = max(0, idx - 40)
            end = min(len(content), idx + 50)
            print("  ...", repr(content[start:end]), "...")
    else:
        print(f"No 'Comm.' in {fname}")

print("\n--- KEY FUNCTION DEFINITIONS IN APP.JS ---")
funcs = re.findall(r'(?:function\s+([a-zA-Z0-9_$]+)|const\s+([a-zA-Z0-9_$]+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>)', text)
func_names = [f[0] or f[1] for f in funcs]
print(f"Total function definitions found: {len(func_names)}")
key_terms = ['ripple', 'glass', 'format', 'drag', 'sort', 'filter', 'pdf', 'delete', 'price', 'catalog', 'reload', 'stationery', 'user', 'backup', 'restore', 'blur', 'splash', 'search']
for term in key_terms:
    matches = [fn for fn in func_names if term.lower() in fn.lower()]
    print(f"Functions containing '{term}': {matches[:8]}")
