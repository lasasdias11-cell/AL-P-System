with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [l for l in text.splitlines() if 'addcatalogpricetierrow' in l.lower() or 'openpriceselectormodal' in l.lower() or 'posselectedtier' in l.lower()]
print(f"Total lines: {len(matches)}")
for m in matches[:15]:
    print("  ", m.strip()[:100])
