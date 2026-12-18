with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
matches = re.findall(r'<select[^>]*id=["\'][^"\']*sort[^"\']*["\'][\s\S]*?</select>', html, re.I)
print(f"Sort selects found in HTML: {len(matches)}")
for m in matches:
    print("\n--- Select ---")
    print(m)
