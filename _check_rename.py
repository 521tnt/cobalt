import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

RENAME = {
    "t": "title",
    "d": "caption",
    "m": "message",
    "s": "chart-label",
    "cnt": "tree-count",
    "grp": "palette-group",
    "pi": "palette-item",
    "act": "toast-action",
    "accel": "accelerator",
    "chev": "tree-chevron",
    "results": "palette-results",
    "time": "timeline-time",
    "is-focused": "textbox--focused",
}

REMOVE = ["spec-row", "spec-key", "swatches", "sw", "shell", "sub-h"]

comp = Path("components.css").read_text(encoding="utf-8-sig")
prev = Path("preview.html").read_text(encoding="utf-8-sig")

comp_cls = {m.group(1)[3:] for m in re.finditer(r"\.(cb-[\w-]+)", comp)}
prev_cls = {m.group(1) for m in re.finditer(r"\.([\w-]+)\s*[,{]", prev)}

print("=== 改名冲突检查 ===")
ok = True
for old, new in RENAME.items():
    if new in comp_cls and new != old:
        print(f"  ✗ cb-{old} → cb-{new}：目标已存在于组件库")
        ok = False
    if new in prev_cls and new != old:
        print(f"  ✗ .{old} → .{new}：目标已存在于 preview")
        ok = False
    if new not in comp_cls and new not in prev_cls:
        print(f"  ✓ {old:12s} → {new}")

print("\n=== 待删除的演示类是否被 examples/index 用到 ===")
for f in ("examples/monitor.html", "index.html"):
    txt = Path(f).read_text(encoding="utf-8-sig")
    used = set()
    for m in re.finditer(r'class\s*=\s*"([^"]*)"', txt):
        used |= set(m.group(1).split())
    hit = [c for c in REMOVE if c in used]
    print(f"  {f}: {'用到 ' + ', '.join(hit) if hit else '未使用 ✓'}")

print("\n可安全执行" if ok else "\n有冲突，需人工处理")
