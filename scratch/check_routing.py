with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [line for line in text.splitlines() if 'hash' in line.lower() or 'switchview' in line.lower() or 'route' in line.lower()]
for m in matches[:25]:
    print(m.strip()[:100])
