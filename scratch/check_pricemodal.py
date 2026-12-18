with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'export function openPriceSelectorModal[\s\S]*?^}', text, re.MULTILINE)
if m:
    print(m.group(0))
