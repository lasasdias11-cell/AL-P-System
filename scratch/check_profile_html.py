with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
m = re.search(r'<section id="viewProfile"[\s\S]*?</section>', html)
if m:
    print("viewProfile HTML length:", len(m.group(0)))
    print(m.group(0)[:1200])
else:
    print("viewProfile not found in index.html")
