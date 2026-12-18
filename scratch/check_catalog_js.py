with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
# Check Title Case
matches = re.findall(r'function\s+formatTitleCase[\s\S]*?^}', text, re.MULTILINE)
if not matches:
    matches = re.findall(r'const\s+formatTitleCase[\s\S]*?^};', text, re.MULTILINE)
print("formatTitleCase matches:", len(matches))
if matches:
    print(matches[0][:400])
else:
    # Search for acronym or title case
    matches = [line for line in text.splitlines() if 'A4' in line or 'acronym' in line.lower() or 'titlecase' in line.lower()]
    print("Lines mentioning A4 / titlecase:", matches[:10])

# Check itemType / isServiceOrBill / bill
bill_lines = [line for line in text.splitlines() if 'itemtype' in line.lower() or 'service' in line.lower() or 'bill' in line.lower()]
print("Lines mentioning itemType/bill (count):", len(bill_lines))
for line in bill_lines[:10]:
    print("  ", line.strip()[:100])

# Check multi-price
price_lines = [line for line in text.splitlines() if 'prices' in line or 'tier' in line.lower()]
print("Lines mentioning prices/tier (count):", len(price_lines))
for line in price_lines[:10]:
    print("  ", line.strip()[:100])
