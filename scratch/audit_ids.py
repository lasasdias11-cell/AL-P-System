import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Extract all IDs from index.html
html_ids = set(re.findall(r'id=["\']([^"\']+)["\']', html))
print(f"Total IDs in index.html: {len(html_ids)}")

# Check duplicate IDs in index.html
all_ids_list = re.findall(r'id=["\']([^"\']+)["\']', html)
id_counts = {}
for i in all_ids_list:
    id_counts[i] = id_counts.get(i, 0) + 1
duplicates = {k: v for k, v in id_counts.items() if v > 1}
print(f"Duplicate IDs: {duplicates}")

# Find getElementById calls in app.js
get_elem_calls = re.findall(r'document\.getElementById\([\'"]([^\'"]+)[\'"]\)(\.addEventListener|\.classList|\.value|\.textContent|\.innerHTML|\.style)?', js)
print(f"Total getElementById calls in app.js: {len(get_elem_calls)}")

missing_ids = set()
direct_access_missing = []
for elem_id, method in get_elem_calls:
    if elem_id not in html_ids:
        missing_ids.add(elem_id)
        if method and method.startswith('.addEventListener'):
            direct_access_missing.append((elem_id, method))

print(f"Missing IDs referenced in app.js: {len(missing_ids)}")
print("Missing IDs:", sorted(list(missing_ids)))
print("Direct addEventListener on missing IDs:", direct_access_missing)
