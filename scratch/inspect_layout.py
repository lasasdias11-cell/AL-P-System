import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find all header tags
headers = re.findall(r'<header[\s\S]*?</header>', html)
print(f"Total <header> tags: {len(headers)}")
for i, h in enumerate(headers):
    print(f"\n--- Header #{i+1} (first 250 chars) ---")
    print(h[:250])

# Find nav tags
navs = re.findall(r'<nav[\s\S]*?</nav>', html)
print(f"\nTotal <nav> tags: {len(navs)}")
for i, n in enumerate(navs):
    print(f"\n--- Nav #{i+1} (first 250 chars) ---")
    print(n[:250])

# Find views / sections
print("\n--- Main sections / views ---")
main_matches = re.findall(r'<(?:section|main|div)[^>]*id=["\'](view[A-Za-z0-9_-]+|screen[A-Za-z0-9_-]+|[A-Za-z0-9_-]*Screen)["\'][^>]*>', html)
print("View containers:", main_matches)
