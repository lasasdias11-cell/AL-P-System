with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'// =*[\s\S]*?DRAG[\s\S]*?^}', text, re.MULTILINE)
if not m:
    m = re.search(r'const beginDrag[\s\S]*?const finishDrag[\s\S]*?^}', text, re.MULTILINE)
if m:
    print(m.group(0)[:1500])
else:
    # search lines around beginDrag
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if 'beginDrag' in l:
            print("\n".join(lines[max(0, i-5):min(len(lines), i+40)]))
            break
