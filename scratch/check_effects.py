import re

with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

with open('styles.css', 'r', encoding='utf-8') as f:
    css = f.read()

print("app.js mentions of 'ripple':", len(re.findall(r'ripple', js, re.I)))
print("styles.css mentions of 'ripple':", len(re.findall(r'ripple', css, re.I)))
print("styles.css mentions of 'tc-water-wave':", len(re.findall(r'tc-water-wave', css, re.I)))
print("styles.css mentions of '.glass':", len(re.findall(r'\.glass', css, re.I)))
print("styles.css mentions of 'neon':", len(re.findall(r'neon', css, re.I)))
