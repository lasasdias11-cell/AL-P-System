import re

with open('styles.css', 'r', encoding='utf-8') as f:
    css = f.read()

# 1. Check backdrop-filter without -webkit-
lines = css.splitlines()
backdrop_issues = []
for i, line in enumerate(lines):
    if 'backdrop-filter:' in line and '-webkit-backdrop-filter' not in line:
        # check surrounding lines
        prev = lines[i-1] if i > 0 else ''
        nxt = lines[i+1] if i < len(lines)-1 else ''
        if '-webkit-backdrop-filter' not in prev and '-webkit-backdrop-filter' not in nxt:
            backdrop_issues.append((i+1, line.strip()))
print(f"backdrop-filter without -webkit- prefix ({len(backdrop_issues)}):")
for ln, text in backdrop_issues:
    print(f"  Line {ln}: {text}")

# 2. Check z-index values
z_indices = re.findall(r'z-index:\s*([^;]+);', css)
print(f"\nUnique z-index values in styles.css: {set(z_indices)}")

# 3. Check animations touching width, height, top, left, margin, padding
keyframes = re.findall(r'@keyframes\s+([a-zA-Z0-9_-]+)\s*\{([\s\S]*?)\n\}', css)
print(f"\nKeyframe animations found: {len(keyframes)}")
for name, body in keyframes:
    layout_props = re.findall(r'\b(width|height|top|left|right|bottom|margin|padding)\s*:', body)
    if layout_props:
        print(f"  Animation '{name}' animates layout properties: {layout_props}")

# 4. Check hover rules outside @media (hover: hover)
hover_selectors = re.findall(r'([^{]+:hover[^{]*)\{', css)
print(f"\nTotal :hover selectors in styles.css: {len(hover_selectors)}")

# 5. Check CSS variables
css_vars = re.findall(r'--[a-zA-Z0-9_-]+', css)
print(f"Total CSS variables used: {len(set(css_vars))}")
