with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
m = re.search(r'<[^>]+id=["\'](?:authGateScreen|splash[^"\']*)["\'][\s\S]*?</div>\s*</div>', html)
if m:
    print("Splash HTML:\n", m.group(0)[:800])
else:
    print("Splash HTML not found")

with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

matches = [l for l in js.splitlines() if 'authgatescreen' in l.lower() or 'splash' in l.lower()]
print("\nSplash JS references:")
for m in matches:
    print("  ", m.strip()[:100])
