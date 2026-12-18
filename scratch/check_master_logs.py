with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'function applyMasterLogFilters[\s\S]*?^}', text, re.MULTILINE)
if m:
    print("applyMasterLogFilters snippet:")
    print(m.group(0)[:1200])
else:
    print("applyMasterLogFilters not found")

# Check Master Logs summary cards updating
cards_update = re.search(r'// .*?(?:summary cards|updateMasterLogSummary)[\s\S]*?^}', text, re.MULTILINE)
if cards_update:
    print("\nSummary cards update snippet:")
    print(cards_update.group(0)[:800])
