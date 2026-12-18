with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
for i, l in enumerate(lines):
    if 'authGateScreen' in l:
        print("\n".join(lines[max(0, i-10):min(len(lines), i+30)]))
        break
