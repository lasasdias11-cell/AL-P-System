with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
for i, l in enumerate(lines):
    if 'beginDrag' in l:
        print("\n".join(lines[i+35:min(len(lines), i+85)]))
        break
