import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

matches = re.findall(r'<[^>]+(?:id|class)=["\'][^"\']*settings[^"\']*["\'][^>]*>', html, re.IGNORECASE)
print('Settings elements found:', len(matches))
for s in matches[:15]:
    print(s[:100])

# Look for settings button or navigation
nav_btns = re.findall(r'<button[^>]*data-view=["\']settings["\'][^>]*>[\s\S]*?</button>', html)
print('Settings nav buttons:', nav_btns)

# Look for modal or container for settings
settings_cont = re.findall(r'<div[^>]*id=["\'][^"\']*settings[^"\']*["\']', html, re.IGNORECASE)
print('Settings containers:', settings_cont)
