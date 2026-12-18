with open('app.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")
for i in range(4100, len(lines)):
    print(f"{i+1}: {lines[i]}", end='')
