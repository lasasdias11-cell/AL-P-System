with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [l for l in text.splitlines() if 'itemtype' in l.lower()]
print(f"Total lines with itemType: {len(matches)}")
for m in matches[:20]:
    print("  ", m.strip()[:100])
