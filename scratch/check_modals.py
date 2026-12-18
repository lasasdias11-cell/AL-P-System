with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
matches = re.findall(r'<div[^>]*id=["\'][^"\']*delete[^"\']*["\']', html, re.I)
print("Delete elements in index.html:", matches)

# Check custom modal in index.html
modals = re.findall(r'<div[^>]*id=["\']([A-Za-z0-9_-]*modal[A-Za-z0-9_-]*)["\']', html, re.I)
print("All modals in index.html:", modals)
