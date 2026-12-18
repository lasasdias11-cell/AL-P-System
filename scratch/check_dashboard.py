with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re
dash_match = re.search(r'<section id="viewDashboard"[\s\S]*?</section>', html)
if dash_match:
    dash_text = dash_match.group(0)
    print("Dashboard length:", len(dash_text))
    # Find all cards/metrics
    cards = re.findall(r'<div[^>]*data-card-id=["\']([^"\']+)["\'][\s\S]*?</div>', dash_text)
    print("Data card IDs:", re.findall(r'data-card-id=["\']([^"\']+)["\']', dash_text))
    # Print the headings inside metrics
    headings = re.findall(r'<(?:h3|h4|span|p)[^>]*class=["\'][^"\']*(?:title|label|text-xs|metric)[^"\']*["\'][^>]*>([\s\S]*?)</(?:h3|h4|span|p)>', dash_text)
    print("Card headings/labels (sample):", [h.strip() for h in headings[:20] if len(h.strip()) < 50])
