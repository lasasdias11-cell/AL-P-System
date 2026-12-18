with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
header_match = re.search(r'<header id="mainHeader"[\s\S]*?</header>', html)
if header_match:
    print(header_match.group(0))
else:
    print("Not found")
