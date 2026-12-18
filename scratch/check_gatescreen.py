with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
for i, l in enumerate(lines):
    if 'gateScreen' in l:
        print(f"Line {i+1}: {l.strip()}")
