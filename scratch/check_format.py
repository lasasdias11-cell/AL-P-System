with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m1 = re.search(r'function formatLKR[\s\S]*?^}', text, re.MULTILINE)
m2 = re.search(r'function formatSignedLKR[\s\S]*?^}', text, re.MULTILINE)
if m1:
    print(m1.group(0))
if m2:
    print(m2.group(0))
