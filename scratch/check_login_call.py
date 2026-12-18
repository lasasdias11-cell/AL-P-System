with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [i for i, l in enumerate(text.splitlines()) if 'signInWithEmailAndPassword' in l and not l.strip().startswith('import') and not l.strip().startswith('//')]
lines = text.splitlines()
for idx in matches:
    print(f"\n--- Around line {idx+1} ---")
    print("\n".join(lines[max(0, idx-5):min(len(lines), idx+30)]))
