"""检查 HTML 是否能真正跑起来 —— 不只是"代码合规"，而是"资源可达 + token 生效"。

lint 检查的是代码合规性，不检查运行时。这个脚本补上后者。

用法：
    python smoke.py <html文件或目录...> [--root <web根目录>] [--verbose]

--verbose 会额外打印每个文件「检查了什么」（样式表引用等）。

--root 用于解析绝对路径引用（href="/xxx"）。
Web 根目录只有你知道，所以必须显式给出，或用 --root . 表示当前目录。
不提供时，绝对路径引用只做存在性提示，不报 error。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent


def find_html(targets):
    out = []
    for t in targets:
        p = Path(t).resolve()
        if p.is_file():
            out.append(p)
        elif p.is_dir():
            out.extend(sorted(p.rglob("*.html")))
    return out


def check(path: Path, web_root: Path | None, notes: list | None = None) -> list:
    """返回问题列表。每个问题是 (级别, 说明)。

    web_root 用于解析 href="/xxx" 这类绝对路径。
    绝对路径的含义取决于"谁在服务这些文件"，脚本无法自行推断 ——
    所以只有用户显式给出 --root 时才判定，否则降级为提示。
    """
    issues = []
    text = path.read_text(encoding="utf-8", errors="replace")

    def note(msg: str) -> None:
        """--verbose 时才显示：这条检查看了什么。"""
        if notes is not None:
            notes.append(msg)

    # ---- 1. stylesheet 链接是否可达 ----
    links = re.findall(r'<link[^>]+rel=["\']stylesheet["\'][^>]*>', text)
    hrefs = []
    for tag in links:
        m = re.search(r'href=["\']([^"\']+)["\']', tag)
        if m:
            hrefs.append(m.group(1))

    if not hrefs:
        issues.append(("warning", "没有引用任何外部样式表（样式可能内联，或漏了 tokens.css）"))

    for href in hrefs:
        if href.startswith(("http://", "https://", "//", "data:")):
            continue

        if href.startswith("/"):
            # 绝对路径：语义取决于服务根，只有给出 --root 才能判定
            if web_root is None:
                issues.append((
                    "info",
                    f'href="{href}" 是绝对路径，无法判断服务根。'
                    f'用 --root <web根目录> 可让本检查生效'
                ))
                continue
            target = web_root / href.lstrip("/")
            if not target.exists():
                issues.append((
                    "error",
                    f'样式表无法解析：href="{href}" → {target}（会 404，页面将完全无样式）'
                ))
        else:
            # 相对路径：相对本文件解析
            target = (path.parent / href).resolve()
            if not target.exists():
                issues.append((
                    "error",
                    f'样式表无法解析：href="{href}" → {target}（会 404，页面将完全无样式）'
                ))

    note(f"样式表引用 {len(hrefs)} 个：{', '.join(hrefs) if hrefs else '（无）'}")

    # ---- 2. 用了 Cobalt token 却没引 tokens.css ----
    uses_cobalt = bool(re.search(r"var\(--(accent|text-fill|control-fill|space|corner|density)", text))
    # 单文件包 cobalt.css = tokens + components + 基础层 —— 引了它就两样都有
    _names = {h.split("?")[0].rstrip("/").split("/")[-1] for h in hrefs}
    _has_bundle = "cobalt.css" in _names
    has_tokens = _has_bundle or any("tokens.css" in h for h in hrefs)
    if uses_cobalt and not has_tokens:
        issues.append((
            "error",
            "用了 Cobalt token（var(--accent-* 等)）但没有引用 tokens.css —— token 全部为 undefined"
        ))

    # ---- 2b. 用了 cb- 组件类却没引 components.css ----
    uses_components = bool(re.search(r'class\s*=\s*"[^"]*\bcb-', text))
    has_components = _has_bundle or any("components.css" in h for h in hrefs)
    if uses_components and not has_components:
        issues.append((
            "error",
            "用了 cb- 组件类但没有引用 components.css —— 组件会完全没样式"
        ))

    # ---- 2c. 页面里的每个 class 是否真的有定义 ----
    # 组件库最常见的错：类名拼错 / 改名后忘了同步 HTML。
    # 浏览器里表现是「没样式」，但 lint 只查规范，发现不了。
    if has_tokens or has_components:
        defined = set()
        for css_name in ("tokens.css", "components.css"):
            css_path = path.parent / css_name
            if not css_path.exists():
                css_path = ROOT / css_name
            if css_path.exists():
                defined |= {m.group(1) for m in
                            re.finditer(r"\.([\w-]+)",
                                        css_path.read_text(encoding="utf-8", errors="replace"))}
        style_block = re.search(r"<style>(.*?)</style>", text, re.S)
        if style_block:
            defined |= {m.group(1) for m in re.finditer(r"\.([\w-]+)", style_block.group(1))}
        allow = {"sr-only", "visually-hidden", "fluent-icon"}

        used = set()
        for m in re.finditer(r'class\s*=\s*"([^"]*)"', text):
            used |= set(m.group(1).split())
        ghost = sorted(c for c in used if c not in defined and c not in allow)
        if ghost:
            issues.append((
                "error",
                "以下 class 没有任何定义（拼错或已改名，会没样式）："
                + ", ".join("." + g for g in ghost)
            ))

    # ---- 3. html 上是否有 data-density ----
    html_tag = re.search(r"<html[^>]*>", text)
    if html_tag and uses_cobalt and "data-density" not in html_tag.group(0):
        issues.append(("warning", "<html> 缺 data-density，密度切换会失效"))

    # ---- 4. 表格数字列是否右对齐 ----
    # 用了 cb-datagrid 就已经有 tabular-nums，不必再要求手写
    if re.search(r"<table|<thead", text):
        if "tabular-nums" not in text and "cb-datagrid" not in text and "cb-num" not in text:
            issues.append(("warning", "有表格但没找到 tabular-nums（或用 cb-datagrid / cb-num）"))

    # ---- 5. 焦点样式 ----
    # 用了 cb-btn 就有焦点环，不必要求页面自己写
    if re.search(r"\.(btn|button)[\w-]*\s*\{", text) and ":focus" not in text:
        issues.append(("warning", "自己定义了按钮样式但没有 :focus 规则（建议直接用 cb-btn）"))

    return issues


def main():
    argv = sys.argv[1:]
    web_root = None
    verbose = "--verbose" in argv
    if verbose:
        argv = [a for a in argv if a != "--verbose"]
    if "--root" in argv:
        i = argv.index("--root")
        if i + 1 >= len(argv):
            print("--root 需要一个路径参数", file=sys.stderr)
            return 2
        web_root = Path(argv[i + 1]).resolve()
        del argv[i:i + 2]

    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2

    files = find_html(args)
    if not files:
        print("没找到 HTML 文件", file=sys.stderr)
        return 2

    total_err = total_warn = total_info = 0
    for f in files:
        notes = [] if verbose else None
        issues = check(f, web_root, notes)
        try:
            rel = f.relative_to(ROOT)
        except ValueError:
            rel = f
        errs = [i for i in issues if i[0] == "error"]
        warns = [i for i in issues if i[0] == "warning"]
        infos = [i for i in issues if i[0] == "info"]
        total_err += len(errs)
        total_warn += len(warns)
        total_info += len(infos)

        if not issues:
            print(f"  \033[32m✓\033[0m {rel}")
            for n in (notes or []):
                print(f"      \033[2m· {n}\033[0m")
            continue

        print(f"\n{rel}")
        for lvl, msg in issues:
            color = {"error": "\033[31m", "warning": "\033[33m", "info": "\033[36m"}[lvl]
            mark = {"error": "✗", "warning": "!", "info": "i"}[lvl]
            print(f"  {color}{mark}\033[0m {msg}")

    print(f"\n检查 {len(files)} 个文件")
    print(f"  \033[31m{total_err} error\033[0m   "
          f"\033[33m{total_warn} warning\033[0m   "
          f"\033[36m{total_info} info\033[0m")
    failed = total_err > 0
    print("\n\033[31m✗ 页面可能跑不起来\033[0m" if failed else "\n\033[32m✓ 通过\033[0m")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
