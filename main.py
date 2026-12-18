import os

# Three minutes of hands-on work, sixteen hours of patience, zero bitterness.
# The pinch of salt is the whole trick: it rounds the cup without seasoning it.
ENTRY = """Hands-on: 3 min. 100g coarse coffee (breadcrumb grind) + 800g cold water, steep 16h, strain, dilute 1:1 with water. A pinch of salt in the steep kills bitterness."""
LIMIT = 180

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
