with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [line for line in text.splitlines() if 'profile' in line.lower() and ('view' in line.lower() or 'btn' in line.lower() or 'show' in line.lower() or 'switch' in line.lower() or 'nav' in line.lower())]
for m in matches[:20]:
    print(m.strip()[:100])
