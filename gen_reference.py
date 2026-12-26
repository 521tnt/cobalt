"""从 components.css 和 preview.html 自动生成用法参考。

为什么自动生成：
  COMPONENTS.md 是手写的视觉规格（高度/圆角/颜色），没有一个类名 ——
  用户看完不知道怎么下笔。手写用法文档又会随组件库漂移。

这里的两份产物都来自真实源码：
  components.json  —— 机器可读，给 AI 查「这个组件有哪些类/变体/子元素」
  REFERENCE.md     —— 人可读，每个组件配一段从 preview.html 里提取的真实 HTML

HTML 示例不是编的，是从预览页里抓的真实标记 —— 所以它永远和组件库一致。
"""

import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent

# 分组：按类名前缀归类。没匹配到的进「其它」，测试会提醒。
GROUPS = [
    ("按钮", "btn"),
    ("输入", ["textbox", "textarea", "searchbox", "combobox", "numberbox", "checkbox",
              "radio", "toggle", "taginput", "slider",
              "datepicker", "calendar"]),
    ("容器", ["card", "chart-card", "dialog", "drawer", "scrim", "flyout",
              "tooltip", "expander", "expander-body", "expander-chevron"]),
    ("列表与表格", ["listview", "list-item", "datagrid", "bulkbar",
              "pagination", "page-btn", "drag-handle", "sortable", "dropzone", "file-item"]),
    ("展示", ["kv", "kv-item", "kv-key", "kv-val", "badge", "chip", "tag", "avatar", "avatar-group", "status", "stat",
              "empty", "skeleton", "skel-row", "skel-av", "skel-l1", "skel-l2",
              "skel-lines", "progressbar", "ring", "timeline", "tl-item",
              "steps", "step", "delta", "unit", "val", "lbl", "dot", "rating",
              "chart-head", "chart-label", "count"]),
    ("导航", ["navview", "nav-item", "nav-group", "nav-header", "nav-sep",
              "tabs", "tab", "tabpanel", "palette", "palette-group", "palette-item",
              "palette-results", "menu-item", "menu-sep", "segmented",
              "breadcrumb", "breadcrumb-item", "breadcrumb-sep"]),
    ("反馈", ["infobar", "toast"]),
    ("树形", ["tree", "tree-item", "tree-chevron", "tree-count", "tree-indent"]),
    ("布局", ["page", "page-head", "page-title", "page-desc", "page-actions",
              "toolbar", "toolbar-spacer", "stack", "row", "grid", "splitter"]),
    ("通用子元素", ["title", "caption", "message", "body", "head", "foot",
                    "name", "meta", "actions", "err", "help", "field", "close",
                    "mono", "num", "code", "search", "sort", "accelerator",
                    "confirm-input", "bg", "fg", "fill", "track", "thumb",
                    "spacer", "divider", "icon-end"]),
]


def classify(base: str) -> str:
    for group, keys in GROUPS:
        if isinstance(keys, str):
            keys = [keys]
        for k in keys:
            if base == k or base.startswith(k + "-"):
                return group
    return "其它"


def selector_groups(css: str):
    """读取规则头，包含媒体查询内部的类；跳过 @media 本身及关键帧。"""
    nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"([^{}]+)\{", nc):
        group = m.group(1).strip()
        if not group.startswith("@") and ".cb-" in group:
            yield group


def parse_classes(css: str):
    """返回 (base -> {variants, descendants})。"""
    bases = {}
    for sel in selector_groups(css):
        # 选择器组要按逗号拆开：`.a:focus-within, .b:focus-within { … }` 里的 .b
        # 不是 .a 的后代。之前整组当一个选择器，把 .cb-taginput 算成了
        # .cb-searchbox 的子元素（REFERENCE 里「子元素：.cb-taginput」就是这么来的）。
        for part in sel.split(","):
            part = part.strip()
            names = re.findall(r"\.(cb-[\w-]+)", part)
            if not names:
                continue
            for nm in names:
                if "--" in nm:
                    base, variant = nm.split("--", 1)
                    bases.setdefault(base, {"variants": set(), "descendants": set()})
                    if base in bases:
                        bases[base]["variants"].add(variant)
                else:
                    bases.setdefault(nm, {"variants": set(), "descendants": set()})
            # 后代关系：.cb-a .cb-b
            if len(names) >= 2:
                head = names[0]
                if "--" not in head:
                    for child in names[1:]:
                        if "--" not in child:
                            bases.setdefault(head, {"variants": set(), "descendants": set()})
                            bases[head]["descendants"].add(child)

    return {k: {"variants": sorted(v["variants"]),
                "descendants": sorted(v["descendants"])}
            for k, v in sorted(bases.items())}


def parse_states(css: str):
    """这个类有哪些状态样式（:hover/:active/:focus/[disabled]/[aria-*]）。"""
    states = {}
    markers = {"hover": ":hover", "active": ":active", "focus": ":focus",
               "selected": "[aria-selected", "pressed": "[aria-pressed", "current": "[aria-current",
               "checked": ":checked", "indeterminate": ":indeterminate"}
    for group in selector_groups(css):
        # 共享声明不代表共享状态；排除条件 :not(:disabled) 不是禁用态样式。
        for part in group.split(","):
            sel = re.sub(r":not\([^()]*\)", "", part)
            found = {name for name, marker in markers.items() if marker in sel}
            if "[disabled]" in sel or ":disabled" in sel:
                found.add("disabled")
            for nm in re.findall(r"\.(cb-[\w-]+)", sel):
                if found and "--" not in nm:
                    states.setdefault(nm, set()).update(found)
    return {k: sorted(v) for k, v in sorted(states.items())}


def extract_snippet(html: str, cls: str, limit=None):
    """从 preview.html 里抓第一个包含该类的完整元素。"""
    VOID = {"input", "img", "br", "hr", "meta", "link", "source", "area", "col"}
    pat = re.compile(r'class\s*=\s*"([^"]*)"')
    for m in pat.finditer(html):
        if cls not in m.group(1).split():
            continue
        # 往回找开始标签
        start = html.rfind("<", 0, m.start())
        if start == -1:
            continue
        tag_m = re.match(r"<([\w-]+)", html[start:])
        if not tag_m:
            continue
        tag = tag_m.group(1)
        if tag in ("html", "body", "head", "script", "style"):
            continue
        # 找到这个开始标签的结束位置（跳过引号里的 >）
        k, quote = start, None
        while k < len(html):
            ch = html[k]
            if quote:
                if ch == quote:
                    quote = None
            elif ch in "\"'":
                quote = ch
            elif ch == ">":
                break
            k += 1
        open_end = k + 1
        # 自闭合 / 空元素：直接返回开标签
        if tag in VOID or html[open_end - 2] == "/":
            return html[start:open_end]
        # 普通元素：平衡同名标签
        depth, i = 0, start
        while i < len(html):
            nxt_open = html.find("<" + tag, i)
            nxt_close = html.find("</" + tag, i)
            if nxt_close == -1:
                break
            if nxt_open != -1 and nxt_open < nxt_close:
                gt = html.find(">", nxt_open)
                if gt != -1 and html[gt - 1] == "/":
                    i = nxt_open + 1
                    continue
                depth += 1
                i = nxt_open + 1
            else:
                depth -= 1
                if depth <= 0:
                    end = nxt_close + len(tag) + 3
                    return html[start:end]
                i = nxt_close + 1
    return None


def tidy(snippet: str, library: set) -> str:
    """把 preview 的无前缀类名改成组件库的 cb- 前缀，并压缩格式。"""
    if not snippet:
        return ""

    def repl(m):
        toks = []
        for t in m.group(1).split():
            toks.append("cb-" + t if ("cb-" + t) in library else t)
        return 'class="' + " ".join(toks) + '"'

    s = re.sub(r'class\s*=\s*"([^"]*)"', repl, snippet)
    # 预览页里有些演示用的内联样式，不该出现在用法示例里
    s = re.sub(r'\s+style\s*=\s*"[^"]*"', "", s)
    s = re.sub(r">\s+<", "><", s)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"><", ">\n<", s)
    # 空元素收成一行：<span class="x"> 换行 </span> → <span class="x"></span>
    s = re.sub(r">\n\s*</", "></", s)
    raw = [ln.strip() for ln in s.split("\n") if ln.strip()]
    if len(raw) > 14:
        # 截断时必须补上闭合标签。否则用户复制到的是一段断掉的 HTML ——
        # 浏览器会自己兜底，所以「看起来能用」，但复制出去就是错的。
        _VOID2 = {"input", "img", "br", "hr", "meta", "link", "source",
                  "area", "col", "wbr"}
        _head = raw[:14]
        _stack = []
        for _ln in _head:
            for _m in re.finditer(r"<(/?)([a-zA-Z][\w-]*)([^>]*)>", _ln):
                _closing, _tag, _rest = _m.group(1), _m.group(2).lower(), _m.group(3)
                if _tag in _VOID2 or _rest.rstrip().endswith("/"):
                    continue
                if _closing:
                    if _stack and _stack[-1] == _tag:
                        _stack.pop()
                    elif _tag in _stack:
                        while _stack and _stack.pop() != _tag:
                            pass
                else:
                    _stack.append(_tag)
        raw = _head + ["<!-- … 中间省略 -->"] + [
            "</" + _tg + ">" for _tg in reversed(_stack)]

    # 按标签深度缩进，让嵌套结构一眼能看出来
    VOID = {"input", "img", "br", "hr", "meta", "link", "source", "area", "col"}
    out, depth = [], 0
    for ln in raw:
        rest = ln
        if ln.startswith("</"):
            # 行首的闭合标签先把缩进退一级，且后面不再重复计数
            depth = max(0, depth - 1)
            rest = ln[2:]
        out.append("  " * depth + ln)
        opens = [t for t in re.findall(r"<([a-zA-Z][\w-]*)", rest)
                 if t.lower() not in VOID]
        closes = len(re.findall(r"</[a-zA-Z]", rest))
        selfclosed = len(re.findall(r"/>\s*$", rest))
        depth = max(0, depth + len(opens) - closes - selfclosed)
    return "\n".join(out)


# 布局原语在 preview 里没有展示（它们是结构性的），这里给规范示例
LAYOUT_EXAMPLES = {
    # 标题块要包一层 <div> —— cb-page-head 是 space-between 的 flex，
    # 三个孩子平铺会横排（h1 / p / 按钮各占三分之一）
    "cb-page": '<div class="cb-page">\n  <div class="cb-page-head">\n'
               '    <div>\n      <h1 class="cb-page-title">标题</h1>\n'
               '      <p class="cb-page-desc">一句话说明</p>\n    </div>\n'
               '    <div class="cb-page-actions">\n'
               '      <button class="cb-btn cb-btn--accent">新建</button>\n'
               '    </div>\n  </div>\n  <!-- 内容 -->\n</div>',
    "cb-page-head": '<div class="cb-page-head">\n  <div>\n'
                    '    <h1 class="cb-page-title">标题</h1>\n'
                    '    <p class="cb-page-desc">说明</p>\n  </div>\n'
                    '  <div class="cb-page-actions">…</div>\n</div>',
    "cb-page-title": '<h1 class="cb-page-title">页面标题</h1>',
    "cb-page-desc": '<p class="cb-page-desc">这一页是干什么的</p>',
    "cb-page-actions": '<div class="cb-page-actions">\n'
                       '  <button class="cb-btn">取消</button>\n'
                       '  <button class="cb-btn cb-btn--accent">保存</button>\n</div>',
    "cb-toolbar": '<div class="cb-toolbar">\n'
                  '  <button class="cb-btn cb-btn--subtle">筛选</button>\n'
                  '  <span class="cb-toolbar-spacer"></span>\n'
                  '  <button class="cb-btn cb-btn--accent">新建</button>\n</div>',
    "cb-toolbar-spacer": '<span class="cb-toolbar-spacer"></span>',
    "cb-stack": '<div class="cb-stack">\n  <div class="cb-card">…</div>\n'
                '  <div class="cb-card">…</div>\n</div>',
    "cb-toast-host": '<div class="cb-toast-host">\n'
                      '  <div class="cb-toast cb-toast--ok" role="status" aria-live="polite">\n'
                      '    <div class="cb-body">\n      <div class="cb-title">部署成功</div>\n'
                      '      <div class="cb-message">已切换到 rev_8f3a91</div>\n'
                      '    </div>\n    <button class="cb-close" aria-label="关闭">&#xE711;</button>\n'
                      '  </div>\n</div>',
    "cb-grid": '<div class="cb-grid">\n  <div class="cb-card">…</div>\n'
               '  <div class="cb-card">…</div>\n  <div class="cb-card">…</div>\n</div>',
}


def load_recipes():
    """示例页、配方语法检查和参考文档共用同一份可选交互脚本。"""
    recipes = json.loads((ROOT / "recipes.json").read_text(encoding="utf-8-sig"))["recipes"]
    for recipe in recipes:
        if "jsFile" not in recipe:
            continue
        source = recipe["jsFile"]
        if "js" in recipe or not re.fullmatch(r"examples/[\w-]+\.js", source):
            raise ValueError(f"{recipe['id']}：脚本应只引用一个 examples 下的 JS 文件")
        recipe["js"] = (ROOT / source).read_text(encoding="utf-8").rstrip()
    return recipes


def main():
    css = (ROOT / "components.css").read_text(encoding="utf-8")
    html = (ROOT / "preview.html").read_text(encoding="utf-8-sig")

    info = parse_classes(css)
    states = parse_states(css)
    manifest = {
        "$comment": "由 gen_reference.py 从 components.css + preview.html 生成，不要手改。",
        "version": json.loads((ROOT / "tokens.json").read_text(encoding="utf-8-sig"))["$version"],
        "counts": {"baseClasses": len(info),
                   "variants": sum(len(v["variants"]) for v in info.values())},
        "components": {},
    }

    # 已知类名 = 基础类 + 全部变体，用于把 preview 的无前缀名改成 cb-
    library = set(info)
    for b, d in info.items():
        for v in d["variants"]:
            library.add(b + "--" + v)

    for base, data in info.items():
        entry = {
            "group": classify(base[3:]),
            "variants": ["cb-" + base[3:] + "--" + v for v in data["variants"]],
            "descendants": ["cb-" + d[3:] for d in data["descendants"]],
            "states": states.get(base, []),
        }
        snippet = extract_snippet(html, base)
        if not snippet:
            snippet = extract_snippet(html, base[3:])
        if snippet:
            entry["example"] = tidy(snippet, library)
        elif base in LAYOUT_EXAMPLES:
            entry["example"] = LAYOUT_EXAMPLES[base]
        manifest["components"][base] = entry

    out_json = ROOT / "components.json"
    json_text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"

    # ---- 生成 REFERENCE.md ----
    by_group = {}
    for base, e in manifest["components"].items():
        by_group.setdefault(e["group"], []).append(base)

    md = ["# 组件参考",
          "",
          "> 本文件由 `gen_reference.py` 从 `components.css` 和 `preview.html` 自动生成。",
          "> 不要手改 —— 改了会在自检里报错。重新生成：`python cobalt.py ref`",
          "",
          f"共 **{len(manifest['components'])}** 个基础类，**{manifest['counts']['variants']}** 个变体。",
          ""]

    order = [g for g, _ in GROUPS] + ["其它"]

    # ---- 索引 ----
    # 2130 行、143 个组件，没有索引就只能靠 Ctrl+F。
    # 每个分组一行，链接到各基础类的标题（GitHub 的锚点会去掉反引号和点）。
    md.append("## 索引")
    md.append("")
    for group in order:
        items = by_group.get(group)
        if not items:
            continue
        links = [f"[`{b}`](#{b})" for b in sorted(items)]
        # 一行最多放 ~100 字符，长分组折行并缩进 —— 原始 markdown 也要能读
        line = f"**{group}** — "
        for k, lk in enumerate(links):
            piece = lk + (" · " if k < len(links) - 1 else "")
            if len(line) + len(piece) > 100 and line.strip():
                md.append(line.rstrip())
                line = "  " + piece
            else:
                line += piece
        md.append(line.rstrip())
        md.append("")

    for group in order:
        items = by_group.get(group)
        if not items:
            continue
        md.append(f"## {group}")
        md.append("")
        for base in items:
            e = manifest["components"][base]
            md.append(f"### `.{base}`")
            md.append("")
            bits = []
            if e["variants"]:
                bits.append("变体：" + " ".join(f"`.{v}`" for v in e["variants"]))
            if e["descendants"]:
                bits.append("子元素：" + " ".join(f"`.{d}`" for d in e["descendants"]))
            if e["states"]:
                bits.append("状态：" + " / ".join(e["states"]))
            if bits:
                md.extend(bits)
                md.append("")
            if base in {"cb-tab", "cb-tabs", "cb-tabpanel"}:
                md.extend(["以下为单个部件。完整的标签与面板关联及交互见[分段控件的键盘导航](#分段控件的键盘导航)。", ""])
            if base in {"cb-datagrid", "cb-bulkbar"}:
                md.extend(["下方仅展示局部结构。完整表格、半选及取消逻辑见[列表页全貌](#列表页全貌)。", ""])
            if base == "cb-drag-handle":
                md.extend(["手柄本身不是按钮。完整列表、上移和下移操作见[拖拽排序](#拖拽排序)。", ""])
            if base in {"cb-flyout-anchor", "cb-flyout", "cb-menu-item"}:
                md.extend(["完整的触发器、菜单项和键盘行为见[单层操作菜单](#单层操作菜单)。", ""])
            if base == "cb-infobar":
                md.extend(["完整的关闭逻辑和焦点回退目标见[可关闭的提示条](#可关闭的提示条)。", ""])
            if "example" in e:
                md.append("```html")
                md.append(e["example"].replace("  ", "", 1) if e["example"].startswith("  ") else e["example"])
                md.append("```")
                md.append("")

    # ---- 组合配方 ----
    rec_path = ROOT / "recipes.json"
    recipe_missing = []
    if rec_path.exists():
        recipes = load_recipes()
        md.append("## 组合配方")
        md.append("")
        md.append("> 单个组件好抄，难的是知道怎么拼。下面是高频组合，")
        md.append("> 以及那些「不写下来就一定会做错」的规则。")
        md.append("")
        for r in recipes:
            md.append(f"### {r['title']}")
            md.append("")
            md.append(f"**什么时候用**：{r['when']}")
            md.append("")
            if r.get("uses"):
                md.append("用到：" + " ".join(f"`.{u}`" for u in r["uses"]))
                md.append("")
                for u in r["uses"]:
                    if u not in library:   # library 里存的是不带点号的类名
                        recipe_missing.append((r["id"], u))
            for n in r.get("notes", []):
                md.append(f"- {n}")
            md.append("")
            md.append("```html")
            md.append(r["html"])
            md.append("```")
            md.append("")
            if r.get("js"):
                md.append("交互：")
                md.append("")
                md.append("```js")
                md.append(r["js"])
                md.append("```")
                md.append("")

    md_text = "\n".join(md) + "\n"

    # ---- --check 模式：只比对，不写 ----
    # 自检会调用这个模式。它绝不能有副作用：如果源码本身是坏的，
    # 写模式会把生成物也一起写坏，然后你还得再生成一次才能恢复。
    import sys as _sys
    if "--check" in _sys.argv:
        md_path = ROOT / "REFERENCE.md"
        json_path = ROOT / "components.json"
        stale = []
        if not md_path.exists() or md_path.read_text(encoding="utf-8") != md_text:
            stale.append("REFERENCE.md")
        if not json_path.exists() or json_path.read_text(encoding="utf-8") != json_text:
            stale.append("components.json")
        noex = [b for b, e in manifest["components"].items() if "example" not in e]
        if noex:
            print(f"没有用法示例的组件（{len(noex)}）: {', '.join(noex)}")
        if stale:
            print(f"过期: {', '.join(stale)}")
            return 1
        print(f"最新（{len(manifest['components'])} 个组件）")
        return 0

    out_json.write_text(json_text, encoding="utf-8", newline="\n")
    (ROOT / "REFERENCE.md").write_text(md_text, encoding="utf-8", newline="\n")

    covered = sum(1 for e in manifest["components"].values() if "example" in e)
    print(f"components.json: {len(manifest['components'])} 个基础类")
    print(f"REFERENCE.md:   {covered} 个带 HTML 示例")
    nogroup = [b for b, e in manifest["components"].items() if e["group"] == "其它"]
    if nogroup:
        print(f"未分组（{len(nogroup)}）: {', '.join(nogroup)}")
    noex = [b for b, e in manifest["components"].items() if "example" not in e]
    if noex:
        print(f"无示例（{len(noex)}）: {', '.join(noex)}")
    if recipe_missing:
        print("配方引用了不存在的类:")
        for rid, u in recipe_missing:
            print(f"  {rid}: {u}")


if __name__ == "__main__":
    import sys
    sys.exit(main())
