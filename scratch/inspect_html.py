import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check sections in index.html
sections = re.findall(r'<section[^>]*id=["\']([^"\']+)["\'][^>]*>', html)
print("Sections in index.html:", sections)

# Check all IDs in index.html
ids = re.findall(r'id=["\']([^"\']+)["\']', html)
print("Total IDs in index.html:", len(ids))
# Find duplicate IDs
id_counts = {}
for i in ids:
    id_counts[i] = id_counts.get(i, 0) + 1
duplicates = {k: v for k, v in id_counts.items() if v > 1}
print("Duplicate IDs in index.html:", duplicates)

# Check header in index.html
header_match = re.search(r'<header[\s\S]*?</header>', html)
if header_match:
    print("\nHeader snippet:\n", header_match.group(0)[:500])

# Check dashboard metrics in index.html
dash_match = re.search(r'<section[^>]*id=["\']dashboard["\'][\s\S]*?</section>', html)
if dash_match:
    dash_text = dash_match.group(0)
    cards = re.findall(r'<div[^>]*class=["\'][^"\']*card[^"\']*["\'][^>]*id=["\']([^"\']+)["\']', dash_text)
    print("\nDashboard cards found:", cards)
    all_metric_ids = re.findall(r'id=["\'](dash-[^"\']+|metric-[^"\']+|stat-[^"\']+)["\']', dash_text)
    print("Dashboard metric element IDs:", all_metric_ids)

# Check profile section in index.html
profile_match = re.search(r'<section[^>]*id=["\']profile["\'][\s\S]*?</section>', html)
if profile_match:
    print("\nProfile section exists! Length:", len(profile_match.group(0)))
else:
    print("\nProfile section does NOT exist in index.html!")

# Check quick actions in index.html
qa_match = re.search(r'class=["\'][^"\']*quick-actions[^"\']*["\'][\s\S]*?</div>', html)
if qa_match:
    print("\nQuick actions snippet:\n", qa_match.group(0)[:600])

