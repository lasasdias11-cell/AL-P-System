with open('styles.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
matches = [l for l in css.splitlines() if 'blur' in l.lower() or 'theme-header' in l.lower() or 'header' in l.lower() and ('bg' in l.lower() or 'filter' in l.lower())]
for m in matches[:25]:
    print(m.strip()[:100])
