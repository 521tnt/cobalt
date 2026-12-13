import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

css = Path("components.css").read_text(encoding="utf-8-sig")
nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

SUSPECT = ["cb-s", "cb-t", "cb-d", "cb-m", "cb-b", "cb-bl", "cb-bar",
           "cb-cnt", "cb-grp", "cb-pi", "cb-act", "cb-accel", "cb-chev",
           "cb-sw", "cb-swatches", "cb-spec-row", "cb-spec-key",
           "cb-results", "cb-shell", "cb-time", "cb-sub-h", "cb-is-focused"]

# 抓每个选择器
selectors = []
for m in re.finditer(r"([^{}]+)\{", nc):
    sel = m.group(1).strip()
    if sel and not sel.startswith("@"):
        selectors.append(re.sub(r"\s+", " ", sel))

for c in SUSPECT:
    hits = [s for s in selectors if re.search(r"\." + re.escape(c) + r"(?![\w-])", s)]
    print(f".{c}")
    for h in hits:
        print(f"    {h}")
    if not hits:
        print("    （没有选择器，只在 HTML 里用？）")
    print()
