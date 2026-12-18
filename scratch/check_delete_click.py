with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
lines = text.splitlines()
for i, l in enumerate(lines):
    if 'delete-tx-btn' in l:
        print("\n".join(lines[max(0, i-5):min(len(lines), i+40)]))
        break
