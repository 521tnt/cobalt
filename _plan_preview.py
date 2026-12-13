"""分析 preview.html 改成引用 components.css 的可行性。

要判断：
  1. 哪些类在 components.css 里有 cb- 版本，需要改名
  2. 这些类在 HTML 里用在什么上下文（是否只出现在组件内部）
  3. 保留下来的内联 CSS 还剩什么（应该只有演示外壳）
"""

import re
import sys
from collections import defaultdict
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent
html = (ROOT / "preview.html").read_text(encoding="utf-8-sig")

comp = (ROOT / "components.css").read_text(encoding="utf-8-sig")
comp_nc = re.sub(r"/\*.*?\*/", "", comp, flags=re.S)
comp_classes = {m.group(1)[3:] for m in re.finditer(r"\.(cb-[\w-]+)", comp_nc)}

m = re.search(r"<style>(.*?)</style>", html, re.S)
style = m.group(1) if m else ""
style_nc = re.sub(r"/\*.*?\*/", "", style, flags=re.S)

# preview 内联 CSS 里定义的单类
prev_defined = {m.group(1) for m in re.finditer(r"\.([\w-]+)\s*[,{]", style_nc)}

# HTML 里实际用到的类
used = set()
for mm in re.finditer(r'class\s*=\s*"([^"]*)"', html):
    used |= set(mm.group(1).split())

print(f"组件库有 cb- 版本的类名: {len(comp_classes)}")
print(f"preview 内联定义的单类  : {len(prev_defined)}")
print(f"preview HTML 用到的类   : {len(used)}")
print()

to_rename = sorted((prev_defined | used) & comp_classes)
print(f"需要改名（bare → cb-）的类: {len(to_rename)}")
print("  " + ", ".join(to_rename))
print()

only_style = sorted(prev_defined - comp_classes)
print(f"保留在 preview 内联的类（演示外壳）: {len(only_style)}")
print("  " + ", ".join(only_style))
print()

# 每个待改名的类，统计它在 HTML 里出现次数
counts = defaultdict(int)
for mm in re.finditer(r'class\s*=\s*"([^"]*)"', html):
    for c in mm.group(1).split():
        if c in to_rename:
            counts[c] += 1
print("HTML 里出现次数:")
for c in to_rename:
    if counts[c]:
        print(f"  {c:24s} {counts[c]}")

unused = [c for c in to_rename if not counts[c]]
if unused:
    print(f"\n定义了但 HTML 里没用到（可一起清理）: {', '.join(unused)}")
