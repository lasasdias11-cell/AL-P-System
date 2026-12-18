import re

with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("=== CHECKING SECTIONS & FEATURES ===")

# 1. Drag & drop
print("\n--- Drag and Drop ---")
dnd_lines = [l for l in js.splitlines() if 'drag' in l.lower() or 'drop' in l.lower()]
print(f"Drag & drop lines count: {len(dnd_lines)}")
for l in dnd_lines[:6]:
    print("  ", l.strip()[:100])

# 2. Sorting
print("\n--- Sorting ---")
sort_lines = [l for l in js.splitlines() if 'inventorysort' in l.lower() or 'catalogsort' in l.lower()]
print(f"Sort lines count: {len(sort_lines)}")
for l in sort_lines[:6]:
    print("  ", l.strip()[:100])

# 3. Master logs summary cards & filters
print("\n--- Master Logs ---")
log_lines = [l for l in js.splitlines() if 'filteredreloads' in l.lower() or 'filteredstationery' in l.lower() or 'totalprofit' in l.lower() or 'applymasterlogfilters' in l.lower()]
print(f"Master logs lines count: {len(log_lines)}")
for l in log_lines[:6]:
    print("  ", l.strip()[:100])

# 4. Delete transaction
print("\n--- Delete Transaction ---")
del_lines = [l for l in js.splitlines() if 'deletetransaction' in l.lower() or 'delete' in l.lower() and ('stock' in l.lower() or 'log' in l.lower() or 'transaction' in l.lower())]
print(f"Delete transaction lines count: {len(del_lines)}")
for l in del_lines[:6]:
    print("  ", l.strip()[:100])

# 5. PDF
print("\n--- PDF Export ---")
pdf_lines = [l for l in js.splitlines() if 'jspdf' in l.lower() or 'pdf' in l.lower()]
print(f"PDF lines count: {len(pdf_lines)}")
for l in pdf_lines[:6]:
    print("  ", l.strip()[:100])

# 6. Profile & User management
print("\n--- Profile & User Management ---")
prof_lines = [l for l in js.splitlines() if 'secondaryauth' in l.lower() or 'createuserwithemail' in l.lower() or 'manageusers' in l.lower() or 'renderadminusers' in l.lower()]
print(f"Profile/User lines count: {len(prof_lines)}")
for l in prof_lines[:6]:
    print("  ", l.strip()[:100])

# 7. Backup & restore
print("\n--- Backup & Restore ---")
bak_lines = [l for l in js.splitlines() if 'backup' in l.lower() or 'restore' in l.lower()]
print(f"Backup/Restore lines count: {len(bak_lines)}")
for l in bak_lines[:6]:
    print("  ", l.strip()[:100])

# 8. Password retry backoff
print("\n--- Password retry backoff ---")
retry_lines = [l for l in js.splitlines() if 'failed' in l.lower() or 'backoff' in l.lower() or 'retry' in l.lower() or 'attempts' in l.lower()]
print(f"Retry lines count: {len(retry_lines)}")
for l in retry_lines[:6]:
    print("  ", l.strip()[:100])

