with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [line for line in text.splitlines() if 'settings' in line.lower() and ('btn' in line.lower() or 'modal' in line.lower() or 'nav' in line.lower() or 'switch' in line.lower())]
for m in matches[:25]:
    print(m.strip()[:100])
