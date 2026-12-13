import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent
comp = (ROOT / "components.css").read_text(encoding="utf-8")
comp_nc = re.sub(r"/\*.*?\*/", "", comp, flags=re.S)
comp_classes = sorted({m.group(1) for m in re.finditer(r"\.(cb-[\w-]+)", comp_nc)})

prev = (ROOT / "preview.html").read_text(encoding="utf-8")
prev_classes = {m.group(1) for m in re.finditer(r"\.([\w-]+)", prev)}
prev_used = set()
for m in re.finditer(r'class\s*=\s*"([^"]*)"', prev):
    prev_used |= set(m.group(1).split())

print(f"components.css: {len(comp_classes)} 个类")
print(f"preview.html 定义: {len(prev_classes)} / 使用: {len(prev_used)}")
print()

missing = []
for c in comp_classes:
    bare = c[3:]  # 去掉 cb-
    if bare in prev_classes or bare in prev_used or c in prev_classes or c in prev_used:
        continue
    missing.append(c)

print(f"preview.html 里找不到对应展示的类: {len(missing)} 个")
for m in missing:
    print("  " + m)
