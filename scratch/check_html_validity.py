import re
from html.parser import HTMLParser

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Check images without alt
img_tags = re.findall(r'<img[^>]*>', html)
missing_alt = [img for img in img_tags if 'alt=' not in img]
print(f"Total <img> tags: {len(img_tags)}, missing alt: {len(missing_alt)}")
for img in missing_alt:
    print("  Missing alt:", img)

# 2. Check input tags without label / aria-label
inputs = re.findall(r'<input[^>]*>', html)
print(f"Total <input> tags: {len(inputs)}")
unlabeled_inputs = []
for inp in inputs:
    # check if has id, and if id is referenced by a <label for="id"> or wrapped in <label>
    # or has aria-label / aria-labelledby / title
    has_aria = 'aria-label=' in inp or 'title=' in inp or 'type="hidden"' in inp
    id_match = re.search(r'id=["\']([^"\']+)["\']', inp)
    has_for_label = False
    if id_match:
        elem_id = id_match.group(1)
        if re.search(rf'<label[^>]*for=["\']{re.escape(elem_id)}["\']', html):
            has_for_label = True
    # check if wrapped in label:
    # We can check simple presence
    if not has_aria and not has_for_label:
        # Check if inside a <label> ... </label> block
        # For now, record it
        unlabeled_inputs.append(inp)
print(f"Potentially unlabeled inputs (to check): {len(unlabeled_inputs)}")
for inp in unlabeled_inputs[:5]:
    print("  ", inp)

# 3. Check broken href="#..." anchors
hrefs = re.findall(r'href=["\']#([^"\']+)["\']', html)
print(f"Total anchor hrefs: {len(hrefs)}")
ids = set(re.findall(r'id=["\']([^"\']+)["\']', html))
broken_hrefs = [h for h in hrefs if h not in ids and f"view{h.capitalize()}" not in ids and f"view{h}" not in ids]
print(f"Broken href anchors: {broken_hrefs}")

# 4. Check HTML open/close tags
class TagValidator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.void_elements = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() not in self.void_elements:
            self.stack.append((tag.lower(), self.getpos()))

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in self.void_elements:
            return
        if not self.stack:
            self.errors.append(f"Unexpected closing tag </{tag}> at line {self.getpos()[0]}")
            return
        last_tag, pos = self.stack.pop()
        if last_tag != tag:
            self.errors.append(f"Mismatched tag: expected </{last_tag}> (opened line {pos[0]}), got </{tag}> at line {self.getpos()[0]}")

validator = TagValidator()
validator.feed(html)
print(f"\nHTML tag errors ({len(validator.errors)}):")
for err in validator.errors[:15]:
    print("  ", err)
if validator.stack:
    print(f"Unclosed tags at end of document ({len(validator.stack)}):")
    for t, pos in validator.stack[:10]:
        print(f"  <{t}> opened at line {pos[0]}")
