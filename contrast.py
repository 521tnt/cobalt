"""WCAG 对比度检查。

这是少数几件「不用看渲染也能验证」的事：颜色之间的对比度是可以算出来的。

为什么值得做：
  即使本机没有浏览器，也能发现常见的对比度问题 ——
  深色主题下一次糟糕的 hover 配色就能让按钮文字消失（本项目真实发生过）。
  与其等人眼发现，不如把阈值写进检查。

依赖：标准库，零第三方。
"""

import re
from pathlib import Path

# 哪些前景/背景组合必须满足对比度要求。
# 阈值依据 WCAG 2.1：正文 4.5，大字/非文本 UI 3.0。
PAIRS = [
    ("--text-fill-primary", "--solid-background-base", 4.5, "正文 / 主文字"),
    ("--text-fill-secondary", "--solid-background-base", 4.5, "次要文字"),
    ("--text-fill-tertiary", "--solid-background-base", 4.5, "三级文字"),
    ("--text-fill-primary", "--card-background-default", 4.5, "卡片内正文"),
    ("--text-fill-secondary", "--card-background-default", 4.5, "卡片内次要文字"),
    ("--text-fill-tertiary", "--card-background-default", 4.5, "卡片内三级文字"),
    ("--text-fill-primary", "--control-fill-default", 4.5, "输入框内文字"),
    ("--text-on-accent-primary", "--accent-fill-default", 4.5, "强调色按钮文字"),
    ("--text-on-accent-primary", "--accent-fill-secondary", 3.0, "强调色按钮悬停"),
    ("--text-on-accent-primary", "--accent-fill-tertiary", 3.0, "强调色按钮按下"),
    ("--system-critical", "--system-critical-background", 4.5, "错误提示文字"),
    ("--text-fill-primary", "--subtle-fill-secondary", 4.5, "列表项选中文字"),

    # 危险按钮：这三对是真实出过 bug 的地方 ——
    # 曾经 .cb-btn:hover（0,2,0）盖掉 .cb-btn--danger（0,1,0），
    # 悬停时红色背景被换成半透明灰，配上浅色文字几乎看不见。
    ("--text-on-accent-primary", "--system-critical", 4.5, "危险按钮（静止）"),
    ("--text-on-accent-primary", "--system-critical-hover", 4.5, "危险按钮（悬停）"),
    ("--text-on-accent-primary", "--system-critical-active", 4.5, "危险按钮（按下）"),
]

NAMED = {
    "white": (255, 255, 255, 1.0),
    "black": (0, 0, 0, 1.0),
    "transparent": (0, 0, 0, 0.0),
}


def _split_top(text, start):
    """从 start 处的 '{' 开始，返回 (块内容, 结束位置)。"""
    depth, i = 1, start + 1
    while i < len(text) and depth:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    return text[start + 1:i - 1], i


def parse_themes(css: str) -> dict:
    """把 tokens.css 拆成 {主题: {变量: 值}}。

    只关心 :root（亮色）、[data-theme="dark"] 和 prefers-color-scheme: dark（暗色）。
    """
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

    def body_of(selector_pat, text):
        """返回匹配到的块的**原始文本**（未解析）。"""
        m = re.search(selector_pat, text)
        if not m:
            return ""
        brace = text.find("{", m.end() - 1)
        if brace == -1:
            return ""
        body, _ = _split_top(text, brace)
        return body

    def decls(body):
        out = {}
        for d in body.split(";"):
            if ":" not in d:
                continue
            k, v = d.split(":", 1)
            k, v = k.strip(), v.strip()
            if k.startswith("--"):
                out[k] = v
        return out

    def grab_block(selector_pat, text):
        return decls(body_of(selector_pat, text))

    light = grab_block(r"(?m)^:root\s*\{", css)
    dark_explicit = grab_block(r'\[data-theme="dark"\]\s*\{', css)
    # prefers-color-scheme 里的变量嵌在 @media 内的 :root:not([data-theme="light"]) 里，
    # 所以要先拿到 @media 的原始块文本，再在里面找内层选择器
    media_body = body_of(r'@media\s*\(prefers-color-scheme:\s*dark\)\s*\{', css)
    dark_media = grab_block(r':root:not\(\[data-theme="light"\]\)\s*\{', media_body) if media_body else {}

    dark = dict(light)
    dark.update(dark_media)
    dark.update(dark_explicit)

    return {"light": light, "dark": dark}


def _parse_color(v, theme, depth=0):
    """把颜色值解析成 (r, g, b, a)。支持 hex / rgb / rgba / var()。"""
    if depth > 10 or not v:
        return None
    v = v.strip()

    if v.startswith("var("):
        m = re.match(r"var\(\s*(--[\w-]+)\s*(?:,\s*(.+?))?\)$", v)
        if not m:
            return None
        name, fallback = m.group(1), m.group(2)
        if name in theme:
            return _parse_color(theme[name], theme, depth + 1)
        return _parse_color(fallback, theme, depth + 1) if fallback else None

    low = v.lower()
    if low in NAMED:
        return NAMED[low]

    if v.startswith("#"):
        h = v[1:]
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        if len(h) == 8:
            return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16),
                    int(h[6:8], 16) / 255)
        if len(h) == 6:
            return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
        return None

    m = re.match(r"rgba?\(([^)]+)\)", low)
    if m:
        parts = [p.strip() for p in re.split(r"[,/]", m.group(1)) if p.strip()]
        if len(parts) >= 3:
            try:
                r, g, b = (float(p) for p in parts[:3])
                a = float(parts[3]) if len(parts) > 3 else 1.0
                return (r, g, b, a)
            except ValueError:
                return None
    return None


def _composite(fg, bg):
    """把带透明度的前景叠加到背景上，返回不透明 (r, g, b)。"""
    fr, fg_, fb, fa = fg if len(fg) == 4 else (fg[0], fg[1], fg[2], 1.0)
    br, bgc, bb = bg[:3]
    return (fr * fa + br * (1 - fa),
            fg_ * fa + bgc * (1 - fa),
            fb * fa + bb * (1 - fa))


def _lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast(fg, bg, page_bg=(255, 255, 255, 1.0)):
    """前景叠在背景上之后的对比度。

    半透明背景要叠在**页面底色**上，不能用白色 ——
    暗色主题里卡片是 rgba(255,255,255,0.05)，压到白底上会变成纯白，
    于是和白色文字算出来是 1.00，看起来像「文字和背景同色」的严重 bug，
    其实只是模型错了。
    """
    base = bg[:3] if len(bg) == 4 and bg[3] >= 1 else _composite(bg, page_bg[:3] if page_bg else (255, 255, 255))
    f = _composite(fg, base)
    l1, l2 = _lum(f), _lum(base)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check(tokens_css_text: str):
    """返回 (结果列表, 失败列表)。每项是 dict。"""
    themes = parse_themes(tokens_css_text)
    results = []
    for mode in ("light", "dark"):
        th = themes.get(mode, {})
        for fg_name, bg_name, need, label in PAIRS:
            if fg_name not in th or bg_name not in th:
                results.append({"mode": mode, "fg": fg_name, "bg": bg_name,
                                "need": need, "got": None, "label": label})
                continue
            fg = _parse_color(th[fg_name], th)
            bg = _parse_color(th[bg_name], th)
            if fg is None or bg is None:
                results.append({"mode": mode, "fg": fg_name, "bg": bg_name,
                                "need": need, "got": None, "label": label})
                continue
            # 页面底色：所有半透明表面都叠在它上面
            page = _parse_color(th.get("--solid-background-base", "#FFFFFF"), th) or (255, 255, 255, 1.0)
            got = contrast(fg, bg, page)
            results.append({"mode": mode, "fg": fg_name, "bg": bg_name,
                            "need": need, "got": got, "label": label})
    failed = [r for r in results if r["got"] is None or r["got"] < r["need"]]
    return results, failed


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    root = Path(__file__).resolve().parent
    css = (root / "tokens.css").read_text(encoding="utf-8")
    res, bad = check(css)
    print(f"{'主题':6s} {'前景':30s} {'背景':30s} {'需要':>5s} {'实际':>6s}")
    print("-" * 82)
    for r in res:
        flag = " " if (r["got"] is not None and r["got"] >= r["need"]) else "✗"
        got = f"{r['got']:.2f}" if r["got"] is not None else "解析失败"
        print(f"{flag}{r['mode']:5s} {r['fg']:30s} {r['bg']:30s} {r['need']:5.1f} {got:>6s}")
    print()
    print(f"通过 {len(res) - len(bad)} / {len(res)}")
    if bad:
        print(f"\n不达标 {len(bad)} 项：")
        for r in bad:
            got = f"{r['got']:.2f}" if r["got"] is not None else "解析失败"
            print(f"  [{r['mode']}] {r['label']}: {r['fg']} on {r['bg']} = {got} (需要 {r['need']})")
    raise SystemExit(1 if bad else 0)
