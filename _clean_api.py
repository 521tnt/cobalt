"""清理组件库的公共 API：

1. 删掉 6 个演示残留类（spec-row / spec-key / swatches / sw / shell / sub-h）
2. 把 13 个过短的子元素类名改成可读的

同时同步 preview.html（它有一份内联副本，两边必须一致 —— 见检查 14g）。
"""

import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent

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


def drop_rule(css: str, cls: str) -> tuple:
    """删除所有选择器里出现 .cls 的整条规则。返回 (新文本, 删了几条)。"""
    out, i, n, removed = [], 0, len(css), 0
    while i < n:
        brace = css.find("{", i)
        if brace == -1:
            out.append(css[i:])
            break
        sel = css[i:brace]
        depth, j = 1, brace + 1
        while j < n and depth:
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
            j += 1
        # 选择器里是否有 .cls（后面不跟 \w 或 -）
        if re.search(r"\." + re.escape(cls) + r"(?![\w-])", sel):
            removed += 1
            # 顺带吃掉紧跟的空行
            k = j
            while k < n and css[k] in "\r\n":
                k += 1
            i = k
            continue
        out.append(css[i:j])
        i = j
    return "".join(out), removed


def apply_renames(text: str, prefixed: bool, is_css: bool) -> str:
    for old, new in RENAME.items():
        if prefixed:
            pat = re.compile(r"\bcb-" + re.escape(old) + r"(?![\w-])")
            text = pat.sub("cb-" + new, text)
        else:
            if is_css:
                pat = re.compile(r"\." + re.escape(old) + r"(?![\w-])")
                text = pat.sub("." + new, text)
            else:
                # HTML: class="a t b"
                def repl(m):
                    toks = m.group(1).split()
                    toks = [new if t == old else t for t in toks]
                    return 'class="' + " ".join(toks) + '"'
                text = re.sub(r'class\s*=\s*"([^"]*)"', repl, text)
    return text


# ---------------- components.css ----------------
comp_path = ROOT / "components.css"
comp = comp_path.read_text(encoding="utf-8")

total_removed = 0
for cls in REMOVE:
    comp, n = drop_rule(comp, "cb-" + cls)
    total_removed += n
comp = re.sub(r"\n{3,}", "\n\n", comp)

comp = apply_renames(comp, prefixed=True, is_css=True)
comp_path.write_text(comp, encoding="utf-8", newline="\n")
print(f"components.css: 删除 {total_removed} 条演示规则，改名 {len(RENAME)} 组")

# ---------------- preview.html ----------------
prev_path = ROOT / "preview.html"
prev = prev_path.read_text(encoding="utf-8")

m = re.search(r"(<style>)(.*?)(</style>)", prev, re.S)
style = m.group(2)
style2 = apply_renames(style, prefixed=False, is_css=True)
prev = prev[:m.start(2)] + style2 + prev[m.end(2):]

# HTML 部分（style 之外）
head, tail = prev[:m.start(2)], prev[m.end(2):]
head = apply_renames(head, prefixed=False, is_css=False)
tail = apply_renames(tail, prefixed=False, is_css=False)
prev = head + style2 + tail

prev_path.write_text(prev, encoding="utf-8", newline="\n")
print(f"preview.html: CSS 与 HTML 同步改名")

# ---------------- 校验 ----------------
comp_nc = re.sub(r"/\*.*?\*/", "", comp, flags=re.S)
left = [c for c in REMOVE if re.search(r"\." + re.escape("cb-" + c) + r"(?![\w-])", comp_nc)]
print(f"\n残留的演示类: {left if left else '无 ✓'}")

cls = sorted({mm.group(1) for mm in re.finditer(r"\.(cb-[\w-]+)", comp_nc)})
print(f"组件库现有类: {len(cls)} 个")
short = [c for c in cls if len(c) <= 6]
print(f"过短的类名: {short if short else '无 ✓'}")
