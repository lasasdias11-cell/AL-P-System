with open('styles.css', 'r', encoding='utf-8') as f:
    css = f.read()

import re
print("clamp in styles.css:", len(re.findall(r'clamp\(', css)))
print("grid in styles.css:", len(re.findall(r'grid-template-columns', css)))
print("safe-area in styles.css:", len(re.findall(r'safe-area', css)))
print("scroll-snap in styles.css:", len(re.findall(r'scroll-snap', css)))

# Print any existing font-size rules
print("\n--- Sample font sizes ---")
font_lines = [l for l in css.splitlines() if 'font-size' in l]
for l in font_lines[:15]:
    print("  ", l.strip()[:80])
