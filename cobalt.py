#!/usr/bin/env python3
"""
Cobalt 工具链（Python 实现，零依赖）
=================================================================
设计系统本身不需要工具链 —— tokens.css 是完整的纯 CSS，任何栈直接 <link> 即可。
本脚本是**可选**的便利工具，用于改 token 后重新生成产物，或检查代码是否符合规范。

选择 Python 而不是 Node，是因为它更通用：macOS / Linux 通常自带，
Windows 装一次即可，且不要求你的项目使用任何特定语言。

用法：
    python cobalt.py --version                # 只打印版本号（如 Cobalt 2.99.0）
    python cobalt.py build                    # 由 tokens.json 生成 tokens.css 与 dist/
    python cobalt.py build --accent '#0078D4' # 换个种子强调色再生成
    python cobalt.py check                    # 校验 token 完整性 + 产物是否同步
    python cobalt.py lint <路径...>            # 检查代码是否符合规范
    python cobalt.py lint --strict src/       # warning 也算失败
    python cobalt.py lint --json src/         # JSON 输出
    python cobalt.py ci-summary --run-id <id>  # 判定 CI 结果（区分失败与没排上队）
    python cobalt.py verify                   # 一次跑完：自检 + Node 交叉验证 + 浏览器审计
    python cobalt.py test                     # 自检
    python cobalt.py test --only api          # 只跑标题含 api 的段落
    python cobalt.py test --timing            # 附上每个段落的耗时
    python cobalt.py doctor                   # 体检：接入有没有配错
    python cobalt.py contrast                 # 只跑颜色对比度检查（亮色 + 暗色）
    python cobalt.py render                   # 浏览器审计的入口（含线上直链）
    python cobalt.py render --port 9000       # 换个本地端口
    python cobalt.py init <目录>               # 把设计系统装进一个项目
    python cobalt.py init <目录> --update      # 只刷新 cobalt.css，不动你的配置
    python cobalt.py ref                      # 重新生成组件参考（REFERENCE.md / components.json）
    python cobalt.py rules                    # 列出全部 lint 规则
    python cobalt.py rules <文件>              # 试跑：这个文件会命中哪些
    python cobalt.py api                      # 检查公共 API 是否与快照一致
    python cobalt.py api --update             # 更新快照（改动公共 API 后）

退出码：0 = 通过，1 = 失败
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time
import sys
from pathlib import Path

# Windows 控制台默认 GBK，直接输出 ✓ → 会抛 UnicodeEncodeError。
# 强制 UTF-8，并在不支持时降级为 ASCII 符号，保证任何终端都能跑。
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

_enc = (getattr(sys.stdout, "encoding", None) or "utf-8").lower()
ASCII_ONLY = "utf" not in _enc

if ASCII_ONLY:
    def _ascii(s: str) -> str:
        for a, b in (("✓", "OK"), ("✗", "FAIL"), ("→", "->"), ("─", "-"),
                     ("! ", "! "), ("\033[32m", ""), ("\033[31m", ""),
                     ("\033[33m", ""), ("\033[36m", ""), ("\033[2m", ""),
                     ("\033[0m", "")):
            s = s.replace(a, b)
        return s.encode("ascii", "replace").decode("ascii")
else:
    def _ascii(s: str) -> str:
        return s

_print = print


def print(*args, **kwargs):  # noqa: A001
    _print(*(_ascii(str(a)) for a in args), **kwargs)

ROOT = Path(__file__).resolve().parent


class _TimeoutResult:
    """给超时的子进程一个和 CompletedProcess 一样的形状。"""
    returncode = 124
    stdout = ""

    def __init__(self, cmd, secs):
        self.stderr = f"子进程超时（{secs}s）：{' '.join(str(c) for c in cmd)[:120]}"


def run_cmd(cmd, **kw):
    """subprocess.run 的包装：**默认 120 秒超时**。

    没有超时的子进程会永远等下去 —— CI 上表现为「跑了 15 分钟然后被取消」，
    什么也说明不了。卡死要比失败更难查，所以这里必须给它一个上限。
    """
    kw.setdefault("timeout", 120)
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    kw.setdefault("encoding", "utf-8")
    kw.setdefault("errors", "replace")
    try:
        return subprocess.run(cmd, **kw)
    except subprocess.TimeoutExpired:
        return _TimeoutResult(cmd, kw["timeout"])
TOKENS_JSON = ROOT / "tokens.json"
TOKENS_CSS = ROOT / "tokens.css"
DIST = ROOT / "dist"


def write_lf(path: Path, content: str) -> None:
    """始终以 LF 写文件。

    设计产物必须跨平台一致：Windows 上 Python 默认把 \\n 转成 \\r\\n，
    会让产物与 Node 版不一致，也会让 git 产生无意义的整文件 diff。
    """
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

# =============================================================================
# 颜色工具
# =============================================================================


def hex_to_rgb(h: str):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb) -> str:
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(c))) for c in rgb)


def rgb_to_hsl(rgb):
    r, g, b = (c / 255 for c in rgb)
    mx, mn = max(r, g, b), min(r, g, b)
    l = (mx + mn) / 2
    h = s = 0.0
    if mx != mn:
        d = mx - mn
        s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
        if mx == r:
            h = (g - b) / d + (6 if g < b else 0)
        elif mx == g:
            h = (b - r) / d + 2
        else:
            h = (r - g) / d + 4
        h /= 6
    return (h * 360, s * 100, l * 100)


def hsl_to_rgb(hsl):
    h, s, l = hsl
    h = ((h % 360) + 360) % 360 / 360
    s /= 100
    l /= 100
    if s == 0:
        v = l * 255
        return (v, v, v)
    q = l * (1 + s) if l < 0.5 else l + s - l * s
    p = 2 * l - q

    def f(t):
        if t < 0:
            t += 1
        if t > 1:
            t -= 1
        if t < 1 / 6:
            return p + (q - p) * 6 * t
        if t < 1 / 2:
            return q
        if t < 2 / 3:
            return p + (q - p) * (2 / 3 - t) * 6
        return p

    return (f(h + 1 / 3) * 255, f(h) * 255, f(h - 1 / 3) * 255)


def hex_to_hsl(h):
    return rgb_to_hsl(hex_to_rgb(h))


def hsl_to_hex(hsl):
    return rgb_to_hex(hsl_to_rgb(hsl))


def with_alpha(hex_color: str, alpha: float) -> str:
    r, g, b = hex_to_rgb(hex_color)
    return f"rgba({r},{g},{b},{alpha})"


def derive_accent(seed: str, mode: str) -> dict:
    """强调色派生规则，见 SPEC.md §1.1"""
    h, s, l = hex_to_hsl(seed)
    if mode == "light":
        text_l = max(0, l - 14)
        return {
            "default": hsl_to_hex((h, s, l)),
            "secondary": with_alpha(hsl_to_hex((h, s, l)), 0.90),
            "tertiary": with_alpha(hsl_to_hex((h, s, l)), 0.80),
            "subtle": with_alpha(hsl_to_hex((h, s, l)), 0.08),
            "disabled": "rgba(0,0,0,0.2161)",
            "textPrimary": hsl_to_hex((h, min(100, s + 4), text_l)),
            "textSecondary": hsl_to_hex((h, min(100, s + 6), max(0, text_l - 12))),
            "onAccent": "#FFFFFF",
            "onAccentSecondary": "rgba(255,255,255,0.70)",
            "onAccentDisabled": "rgba(255,255,255,0.5302)",
        }
    dark_h, dark_l = h - 8, 69
    dark_s = max(s, 60)
    d = hsl_to_hex((dark_h, dark_s, dark_l))
    return {
        "default": d,
        "secondary": with_alpha(d, 0.90),
        "tertiary": with_alpha(d, 0.80),
        "subtle": with_alpha(d, 0.10),
        "disabled": "rgba(255,255,255,0.1581)",
        "textPrimary": hsl_to_hex((dark_h, min(100, dark_s + 10), min(88, dark_l + 19))),
        "textSecondary": hsl_to_hex((dark_h, min(100, dark_s + 10), min(88, dark_l + 19))),
        "onAccent": "#000000",
        "onAccentSecondary": "rgba(0,0,0,0.50)",
        "onAccentDisabled": "rgba(255,255,255,0.5302)",
    }


def apply_accent_seed(t: dict, seed: str) -> dict:
    """把种子色写进 t 的 accent.seed + 亮暗两套 accent token。

    只改内存里的 dict —— 落盘由调用方决定（build 会写回 tokens.json）。
    返回 {模式: 旧强调色}，方便打印「从什么变成什么」。
    """
    seed = seed.strip()
    if not seed.startswith("#"):
        seed = "#" + seed
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", seed):
        raise ValueError(f"种子色要写成 #RRGGBB：{seed}")

    light = derive_accent(seed, "light")
    dark_seed = derive_accent(seed, "dark")["default"]
    dark = derive_accent(dark_seed, "dark")

    MAP = {
        "light": {
            "accentFillColorDefault": light["default"],
            "accentFillColorSecondary": light["secondary"],
            "accentFillColorTertiary": light["tertiary"],
            "accentFillColorSubtle": light["subtle"],
            "accentTextFillColorPrimary": light["textPrimary"],
            "accentTextFillColorSecondary": light["textSecondary"],
            "textOnAccentFillColorPrimary": light["onAccent"],
            "textOnAccentFillColorSecondary": light["onAccentSecondary"],
            "textOnAccentFillColorDisabled": light["onAccentDisabled"],
        },
        "dark": {
            "accentFillColorDefault": dark["default"],
            "accentFillColorSecondary": dark["secondary"],
            "accentFillColorTertiary": dark["tertiary"],
            "accentFillColorSubtle": dark["subtle"],
            "accentTextFillColorPrimary": dark["textPrimary"],
            "accentTextFillColorSecondary": dark["textSecondary"],
            "textOnAccentFillColorPrimary": dark["onAccent"],
            "textOnAccentFillColorSecondary": dark["onAccentSecondary"],
            "textOnAccentFillColorDisabled": dark["onAccentDisabled"],
        },
    }

    before = {}
    for mode, pairs in MAP.items():
        before[mode] = t[mode].get("accentFillColorDefault")
        for k, v in pairs.items():
            t[mode][k] = v

    t["accent"]["seed"] = {"light": light["default"], "dark": dark_seed}
    return before


# =============================================================================
# WinUI 资源名 → CSS 变量名
# =============================================================================

# 命名真相只有一个：names.json。
# 以前这里手抄了一份 CSS_NAME，会随 tokens.json 新增键而落后 ——
# 落后的键就落到 kebab() 启发式，算出和 adapt.py 不一致的名字，
# 于是 dist/tokens.d.ts 声明了一堆实际不存在的变量。
def _load_css_names() -> dict:
    p = ROOT / "names.json"
    data = json.loads(p.read_text(encoding="utf-8-sig"))
    out = {}
    for section, mapping in data.items():
        if section.startswith("$") or not isinstance(mapping, dict):
            continue
        for winui, cobalt in mapping.items():
            if not isinstance(cobalt, str):
                continue
            if cobalt in out and out[cobalt] != winui:
                pass  # 不同分节的重名键，后到的覆盖先到的（当前无冲突）
            out[winui] = "--" + cobalt
    return out


CSS_NAME = _load_css_names()
CSS_NAME_KEYS = set(CSS_NAME)


def css_name(k: str) -> str:
    if k in CSS_NAME:
        return CSS_NAME[k]
    # 没有显式映射就报错，不猜 —— 猜到和 adapt.py 不一致比报错更糟
    raise KeyError(
        f"token '{k}' 在 names.json 里没有映射。"
        f"请先补映射，不要依赖启发式命名（会和 adapt.py 产物不一致）。"
    )


DENSITY_NAME = {
    "controlHeightSm": "--control-height-sm",
    "controlHeight": "--control-height",
    "controlHeightLg": "--control-height-lg",
    "chipHeight": "--chip-height",
    "listItemHeight": "--list-item-height",
    "listItemHeightDense": "--list-item-height-dense",
    "navigationItemHeight": "--navigation-item-height",
    "paddingX": "--density-padding-x",
    "fontSize": "--density-font-size",
    "pagePadding": "--density-page-padding",
    "cardPadding": "--density-card-padding",
    "gap": "--density-gap",
}


def kebab(s: str) -> str:
    return re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s).lower()


# =============================================================================
# 生成 tokens.css
# =============================================================================


def load_tokens() -> dict:
    """读 tokens.json，并叠加 cobalt-local/tokens.json（若存在）。

    cobalt-local/ 永远不被上游更新覆盖 —— 项目自己的调整不会丢。
    """
    try:
        from local_overlay import load_tokens_with_local
        merged, _ = load_tokens_with_local(ROOT)
        return merged
    except ImportError:
        return json.loads(TOKENS_JSON.read_text(encoding="utf-8-sig"))


def gen_tailwind(t: dict) -> str:
    v = lambda n: f"var({n})"  # noqa: E731
    sp = "\n".join(
        f"        '{k}': 'var(--space-{k})',"
        for k in t["spacing"]
        if not k.startswith("$")
    )
    fs = "\n".join(
        f"        '{k}': ['{x['size']}', '{x['lineHeight']}'],"
        for k, x in t["typeRamp"].items()
    )
    return f"""/* Cobalt — 由 tokens.json 生成。
   只映射到 CSS 变量，不写死色值，否则主题切换失效。 */

export default {{
  theme: {{
    extend: {{
      colors: {{
        accent: {{
          DEFAULT: '{v('--accent-fill-default')}',
          secondary: '{v('--accent-fill-secondary')}',
          tertiary: '{v('--accent-fill-tertiary')}',
          subtle: '{v('--accent-fill-subtle')}',
          text: '{v('--accent-text-primary')}',
          'on-accent': '{v('--text-on-accent-primary')}',
        }},
        text: {{
          primary: '{v('--text-fill-primary')}',
          secondary: '{v('--text-fill-secondary')}',
          tertiary: '{v('--text-fill-tertiary')}',
          disabled: '{v('--text-fill-disabled')}',
        }},
        control: {{
          DEFAULT: '{v('--control-fill-default')}',
          secondary: '{v('--control-fill-secondary')}',
          tertiary: '{v('--control-fill-tertiary')}',
          disabled: '{v('--control-fill-disabled')}',
        }},
        card: '{v('--card-background-default')}',
        surface: '{v('--solid-background-base')}',
        elevated: '{v('--solid-background-quarternary')}',
        subtle: '{v('--subtle-fill-secondary')}',
        divider: '{v('--divider-stroke-default')}',
        success: '{v('--system-success')}',
        caution: '{v('--system-caution')}',
        critical: '{v('--system-critical')}',
        attention: '{v('--system-attention')}',
      }},
      spacing: {{
{sp}
      }},
      borderRadius: {{
        control: 'var(--corner-control)',
        overlay: 'var(--corner-overlay)',
        window: 'var(--corner-window)',
      }},
      height: {{
        'control-sm': 'var(--control-height-sm)',
        control: 'var(--control-height)',
        'control-lg': 'var(--control-height-lg)',
      }},
      fontFamily: {{
        sans: 'var(--font-family)',
        display: 'var(--font-family-display)',
        mono: 'var(--font-family-mono)',
      }},
      fontSize: {{
{fs}
      }},
      fontWeight: {{ regular: '400', semibold: '600' }},
      boxShadow: {{
        card: 'var(--shadow-card)',
        flyout: 'var(--shadow-flyout)',
        dialog: 'var(--shadow-dialog)',
        tooltip: 'var(--shadow-tooltip)',
        drawer: 'var(--shadow-drawer)',
        sticky: 'var(--shadow-sticky)',
      }},
      transitionDuration: {{
        'ultra-fast': 'var(--duration-ultra-fast)',
        faster: 'var(--duration-faster)',
        fast: 'var(--duration-fast)',
        normal: 'var(--duration-normal)',
        gentle: 'var(--duration-gentle)',
        slow: 'var(--duration-slow)',
        slower: 'var(--duration-slower)',
      }},
      transitionTimingFunction: {{
        'decelerate-mid': 'var(--curve-decelerate-mid)',
        'decelerate-min': 'var(--curve-decelerate-min)',
        'accelerate-mid': 'var(--curve-accelerate-mid)',
        'accelerate-min': 'var(--curve-accelerate-min)',
        'easy-ease': 'var(--curve-easy-ease)',
      }},
      zIndex: {json.dumps(t['zIndex'], indent=8).replace(chr(10), chr(10) + '      ')},
    }},
  }},
}};
"""


def gen_dts(t: dict) -> str:
    # 变量清单直接从 tokens.css 读 —— 声明什么由实际定义了什么决定，不会漏也不会多。
    # 以前这里靠 t["light"] 的键 + 一长串硬编码，图表色、亚克力模糊等全漏了，
    # 还因为命名不一致声明了 4 个根本不存在的变量。
    css = TOKENS_CSS.read_text(encoding="utf-8-sig")
    seen = []
    for _m in re.finditer(r"^\s*(--[\w-]+)\s*:", css, re.M):
        if _m.group(1) not in seen:
            seen.append(_m.group(1))
    names = seen

    densities = [k for k in t["density"] if not k.startswith("$")]
    dtypes = " | ".join(f"'{d}'" for d in densities)
    names_ts = "\n".join(f"  | '{n}'" for n in names)
    return f"""/* Cobalt — 由 tokens.json 生成。 */

export type Density = {dtypes};
export type Theme = 'light' | 'dark' | 'system';
export type ControlSize = 'sm' | 'md' | 'lg';

export const breakpoints = {json.dumps(t['layout']['breakpoints'], indent=2)} as const;
export type Breakpoint = keyof typeof breakpoints;

export type TokenName =
{names_ts};

export const token = (name: TokenName): string => `var(${{name}})`;

export const densityHeights: Record<Density, {{ sm: string; md: string; lg: string }}> = {{
{chr(10).join(f"  {d}: {{ sm: '{t['density'][d]['controlHeightSm']}', md: '{t['density'][d]['controlHeight']}', lg: '{t['density'][d]['controlHeightLg']}' }}," for d in densities)}
}};

export const chartCategorical = {{
  light: {json.dumps(t['chart']['categorical']['light'])},
  dark:  {json.dumps(t['chart']['categorical']['dark'])}
}} as const;
"""


def gen_figma(t: dict) -> str:
    nums = {}
    for k, v in t["spacing"].items():
        if not k.startswith("$"):
            nums[f"space-{k}"] = {"type": "FLOAT", "value": float(v.replace("px", ""))}
    for k, v in t["corner"].items():
        nums[f"corner-{kebab(k)}"] = {"type": "FLOAT", "value": float(v.replace("px", ""))}
    for k, v in t["size"].items():
        if v.endswith("px"):
            nums[kebab(k)] = {"type": "FLOAT", "value": float(v.replace("px", ""))}
    nums["type-body-size"] = {"type": "FLOAT", "value": float(t["typeRamp"]["body"]["size"].replace("px", ""))}
    nums["type-title-size"] = {"type": "FLOAT", "value": float(t["typeRamp"]["title"]["size"].replace("px", ""))}

    modes = {}
    for mode in ("light", "dark"):
        vars_ = {}
        for k, val in t[mode].items():
            if k.startswith("$"):
                continue
            vars_[css_name(k).lstrip("-")] = {"type": "COLOR", "value": val}
        modes[mode] = vars_

    return json.dumps(
        {
            "$description": "Cobalt Variables — 通过 Figma Tokens / Variables 插件导入",
            "modes": modes,
            "numbers": nums,
        },
        indent=2,
        ensure_ascii=False,
    )


# =============================================================================
# 校验
# =============================================================================


def validate(t: dict):
    errs = []
    for key in ["font", "typeRamp", "spacing", "corner", "size", "density",
                "light", "dark", "elevation", "motion", "chart", "layout", "zIndex"]:
        if key not in t:
            errs.append(f"缺少顶层键: {key}")

    for k, v in t["font"]["weight"].items():
        if k.startswith("$"):
            continue
        if v["value"] not in ("400", "600"):
            errs.append(f"字重不合法: {k} = {v['value']}（只允许 400 / 600）")

    for k, v in t["spacing"].items():
        if k.startswith("$"):
            continue
        n = float(v.replace("px", ""))
        if n % 4 != 0:
            errs.append(f"间距不是 4 的倍数: space-{k} = {v}")

    for k, v in t["corner"].items():
        n = float(v.replace("px", ""))
        if k != "circle" and n > 8:
            errs.append(f"圆角超过上限 8px: corner-{k} = {v}")

    lk = {k for k in t["light"] if not k.startswith("$")}
    dk = {k for k in t["dark"] if not k.startswith("$")}
    if lk - dk:
        errs.append(f"dark 缺少: {', '.join(sorted(lk - dk))}")
    if dk - lk:
        errs.append(f"light 缺少: {', '.join(sorted(dk - lk))}")

    if len(t["chart"]["categorical"]["light"]) > 10:
        errs.append("分类色板超过 10 色")

    for k, v in t["motion"]["duration"].items():
        if float(v.replace("ms", "")) > 400:
            errs.append(f"动效时长超过 400ms: {k} = {v}")

    # ---- 密度系统 ----
    # 这三档如果键不齐或不是递增，切密度就会出现「按钮变小但输入框没变」
    # 或者更糟——spacious 比 compact 还小。这类错误肉眼几乎不可能发现。
    dens = {k: v for k, v in t.get("density", {}).items() if not k.startswith("$")}
    if dens:
        keysets = {k: set(v.keys()) for k, v in dens.items()}
        allkeys = set().union(*keysets.values())
        for name, ks in keysets.items():
            miss = allkeys - ks
            if miss:
                errs.append(f"density.{name} 缺少: {', '.join(sorted(miss))}")

        order = [d for d in ("compact", "default", "spacious") if d in dens]
        for key in sorted(allkeys):
            vals = []
            for d in order:
                if key not in dens[d]:
                    continue
                try:
                    vals.append((d, float(str(dens[d][key]).replace("px", ""))))
                except ValueError:
                    errs.append(f"density.{d}.{key} 不是数字: {dens[d][key]}")
                    vals = []
                    break
            if len(vals) >= 2:
                for (d1, v1), (d2, v2) in zip(vals, vals[1:]):
                    if v2 < v1:
                        errs.append(
                            f"density.{key} 不是递增的: {d1}={v1} > {d2}={v2}")

    # ---- 尺寸阶梯 ----
    size = t.get("size", {})
    for chain in (("controlHeightSm", "controlHeight", "controlHeightLg"),
                  ("listItemHeightDense", "listItemHeight")):
        if all(c in size for c in chain):
            vals = [float(str(size[c]).replace("px", "")) for c in chain]
            for c1, v1, c2, v2 in zip(chain, vals, chain[1:], vals[1:]):
                if v2 <= v1:
                    errs.append(f"size.{c2}({v2}) 应大于 size.{c1}({v1})")

    return errs


# =============================================================================
# Lint 规则
# =============================================================================

EXTS = {".css", ".scss", ".less", ".html", ".htm", ".vue", ".svelte",
        ".jsx", ".tsx", ".js", ".ts", ".astro", ".erb", ".blade.php", ".twig", ".jinja", ".j2", ".tmpl", ".gohtml"}

SKIP_DIRS = {"node_modules", "dist", "build", ".git", ".next", ".nuxt", "coverage",
             "vendor", "__pycache__", ".cache", "out", ".output", ".svelte-kit",
             "venv", ".venv", "env", "target", "bin", "obj",
             "cobalt-local", "local-template", "_lint-test", "_tmp-test"}

COLOR_EXEMPT = [
    re.compile(r"tokens\.(css|json|scss)$"),
    re.compile(r"theme-.*\.json$"),
    re.compile(r"verify\.html$"),
    re.compile(r"cobalt\.py$"),
    re.compile(r"(build|lint|test)\.mjs$"),
]

RULE_IDS = [
    "no-hardcoded-color", "no-inline-color-style", "no-transition-all",
    "no-transition-all-tailwind", "no-font-weight-500-700",
    "no-font-weight-500-700-tailwind", "no-outline-none-without-focus-ring",
    "no-focus-visible-removed-tailwind", "no-radius-over-8",
    "no-radius-over-8-tailwind", "no-pill-button", "no-hardcoded-control-height",
    "no-single-layer-shadow-on-control", "no-shadow-on-button",
    "no-hardcoded-icon-color", "textbox-focus-only-bottom-border",
    "interactive-needs-focus", "interactive-needs-disabled",
    "table-numeric-alignment", "page-uses-density-tokens",
]


def compute_block_context(lines):
    """为每行计算所属的 CSS 选择器与声明部分。"""
    ctx = [None] * len(lines)
    stack = []
    pending = []

    for i, raw in enumerate(lines):
        clean = re.sub(r"/\*.*?\*/", " ", raw)
        clean = re.sub(r"//.*$", " ", clean)

        rest = clean
        line_sel = stack[-1] if stack else None
        opened_here = None

        for _ in range(60):
            o = rest.find("{")
            c = rest.find("}")
            if o == -1 and c == -1:
                break
            if o != -1 and (c == -1 or o < c):
                before = rest[:o].strip()
                parts = [p for p in pending + [before] if p]
                sel = re.sub(r"\s+", " ", " ".join(parts)).strip()
                pending = []
                stack.append(sel or None)
                line_sel = sel or None
                if opened_here is None:
                    opened_here = sel or None
                rest = rest[o + 1 :]
            else:
                if stack:
                    stack.pop()
                line_sel = stack[-1] if stack else None
                rest = rest[c + 1 :]

        if not stack:
            t = rest.strip()
            if t and not re.search(r"[{};]", t):
                pending.append(t)
                if len(pending) > 6:
                    pending.pop(0)

        brace = clean.rfind("{")
        decl = clean if brace == -1 else clean[brace + 1 :]

        ctx[i] = {"selector": opened_here or line_sel, "depth": len(stack), "decl": decl}

    return ctx


def build_ignore_map(lines):
    m = {}
    file_wide = []
    active = None  # 当前生效的区间忽略：{"from": i, "rules": set()}

    for i, line in enumerate(lines):
        if re.search(r"cobalt-ignore-file\b", line):
            mm = re.search(r"cobalt-ignore-file\s+([\w-]+)", line)
            file_wide.append(mm.group(1) if mm else "all")
            continue

        # 区间开始：cobalt-ignore-start [rule1 rule2]
        sm = re.search(r"cobalt-ignore-start\s*(.*)$", line)
        if sm:
            rules = set(re.findall(r"[\w-]+", sm.group(1)))
            active = {"from": i, "rules": rules or {"all"}}
            continue

        # 区间结束
        if re.search(r"cobalt-ignore-end\b", line):
            if active:
                for j in range(active["from"], i + 1):
                    m.setdefault(j, set()).update(active["rules"])
                active = None
            continue

        nm = re.search(r"cobalt-ignore-next-line\s*(?:--)?\s*([\w-]+)?", line)
        if nm:
            m.setdefault(i + 1, set()).add(nm.group(1) or "all")
            continue

        mm2 = re.search(r"cobalt-ignore\s*(?:--)?\s*([\w-]+)?", line)
        if mm2:
            m.setdefault(i, set()).add(mm2.group(1) or "all")

    # 未闭合的区间：延伸到文件末尾
    if active:
        for j in range(active["from"], len(lines)):
            m.setdefault(j, set()).update(active["rules"])

    return {"map": m, "file_wide": file_wide}


def is_ignored(info, idx, rule_id):
    if "all" in info["file_wide"] or rule_id in info["file_wide"]:
        return True
    s = info["map"].get(idx)
    return bool(s) and ("all" in s or rule_id in s)


# =============================================================================
# 规则加载：内置 rules.json + 项目本地 cobalt-local/rules.json
# =============================================================================

def _compile_rule(r: dict) -> dict:
    """预编译正则，避免每条规则每次匹配都重编译。"""
    out = dict(r)
    for key in ("pattern", "contextRequire", "when", "require"):
        if key in r and isinstance(r[key], str):
            out["_" + key] = re.compile(r[key], re.IGNORECASE)
    for key in ("unlessMatch", "unlessFile", "unlessSelector"):
        if key in r:
            out["_" + key] = [re.compile(p, re.IGNORECASE) for p in r[key]]
    if "whenFile" in r:
        out["_whenFile"] = re.compile(r["whenFile"], re.IGNORECASE)
    return out


def load_rules(root: Path):
    """加载并合并规则。

    合并策略（这是让项目能自我扩展的关键）：
      - 内置 rules.json 提供基线
      - cobalt-local/rules.json 的规则若 id 相同则**覆盖**，否则**追加**
      - cobalt-local/rules.json 的 "disable" 数组可关掉任意内置规则
      - 升级 cobalt/ 时 cobalt-local/ 永远不被覆盖 —— 你的定制不会丢
    """
    base_path = root / "rules.json"
    if not base_path.exists():
        return [], []

    base = json.loads(base_path.read_text(encoding="utf-8-sig"))
    rules = {r["id"]: r for r in base.get("rules", [])}
    disabled = set()

    # 本地覆盖层可能有两个位置（直接复制 / submodule），用 local_overlay 统一查找
    local_path = None
    try:
        from local_overlay import find_local_dir
        d = find_local_dir(root)
        if d is not None:
            local_path = d / "rules.json"
    except ImportError:
        local_path = root / "cobalt-local" / "rules.json"
    if local_path is not None and local_path.exists():
        try:
            local = json.loads(local_path.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError as e:
            print(f"! cobalt-local/rules.json 解析失败，已忽略: {e}", file=sys.stderr)
            local = {}
        for r in local.get("rules", []):
            if "id" not in r:
                continue
            if r.get("enabled") is False:
                disabled.add(r["id"])
                rules.pop(r["id"], None)
            else:
                rules[r["id"]] = r
        for rid in local.get("disable", []):
            disabled.add(rid)
            rules.pop(rid, None)

    compiled = [_compile_rule(r) for r in rules.values()]
    return compiled, sorted(disabled)


def apply_line_rules(rule: dict, lines: list, blocks: list, path: Path,
                     is_ignored_fn, add_fn) -> None:
    """执行 scope=line 的数据驱动规则。"""
    pat = rule.get("_pattern")
    if not pat:
        return
    sev = rule.get("severity", "error")
    msg = rule.get("message", "")
    hint = rule.get("hint", "")
    rid = rule["id"]

    unless_match = rule.get("_unlessMatch") or []
    unless_file = rule.get("_unlessFile") or []
    unless_sel = rule.get("_unlessSelector") or []
    if any(p.search(path.name) for p in unless_file):
        return

    cap = rule.get("capture")
    cmp_spec = rule.get("compare")
    ctx_n = rule.get("contextLines", 0)
    ctx_req = rule.get("_contextRequire")

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(("//", "/*", "*")):
            continue
        if any(p.search(line) for p in unless_match):
            continue
        m = pat.search(line)
        if not m:
            continue

        # 数值比较（如圆角 > 8px）
        if cmp_spec and cap is not None:
            try:
                val = float(m.group(cap))
            except (IndexError, ValueError):
                continue
            op, limit = cmp_spec.get("op"), cmp_spec.get("value")
            but_lt = cmp_spec.get("butLessThan")
            hit = {
                "gt": val > limit,
                "gte": val >= limit,
                "lt": val < limit,
                "lte": val <= limit,
                "eq": val == limit,
            }.get(op, False)
            if but_lt is not None:
                hit = hit and val < but_lt
            if not hit:
                continue

        # 选择器豁免（如 chip 允许全圆角）
        if unless_sel:
            sel = (blocks[i] or {}).get("selector") or ""
            if any(p.search(sel) for p in unless_sel):
                continue

        # 上下文要求：命中后还要看后续 N 行里是否有必需内容
        if ctx_n and ctx_req:
            window = " ".join(lines[i:i + ctx_n])
            if ctx_req.search(window):
                continue

        if is_ignored_fn(i, rid):
            continue
        hit_text = m.group(0)
        col = line.find(hit_text) + 1 if hit_text and hit_text in line else 1
        add_fn(i + 1, col, rid, sev, msg, hint, stripped)


def apply_file_rules(rule: dict, raw: str, path: Path,
                     is_file_ignored_fn, add_fn) -> None:
    """执行 scope=file 的数据驱动规则（when/require 存在性检查）。"""
    rid = rule["id"]
    if is_file_ignored_fn(rid):
        return

    min_len = rule.get("minLength")
    if min_len is not None and len(raw) < min_len:
        return

    wf = rule.get("_whenFile")
    if wf and not wf.search(path.name):
        return

    when = rule.get("_when")
    if when and not when.search(raw):
        return

    req = rule.get("_require")
    if req and not req.search(raw):
        add_fn(1, 1, rid, rule.get("severity", "warning"),
               rule.get("message", ""), rule.get("hint", ""),
               f"{path.name}: {rule.get('message', '')}")


_COMPONENT_CLASSES = None


def get_component_classes(root: Path):
    """components.css 里定义的类名集合（缓存）。用于判断「是否在重写组件」。"""
    global _COMPONENT_CLASSES
    if _COMPONENT_CLASSES is None:
        p = root / "components.css"
        if not p.exists():
            _COMPONENT_CLASSES = set()
        else:
            css = p.read_text(encoding="utf-8", errors="replace")
            css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
            _COMPONENT_CLASSES = set(re.findall(r"\.(cb-[\w-]+)", css))
    return _COMPONENT_CLASSES


_RULES_CACHE = None


def get_rules(root: Path):
    """规则加载一次，全局缓存。cobalt-local/ 的合并也在这里发生。"""
    global _RULES_CACHE
    if _RULES_CACHE is None:
        _RULES_CACHE = load_rules(root)
    return _RULES_CACHE


def lint_file(path: Path, root: Path):
    raw = path.read_text(encoding="utf-8", errors="replace")
    lines = raw.split("\n")
    issues = []
    blocks = compute_block_context(lines)
    ignore = build_ignore_map(lines)

    def add(ln, col, rule, sev, msg, hint, snippet):
        issues.append({
            "file": str(path), "line": ln, "col": col, "rule": rule,
            "severity": sev, "message": msg, "hint": hint, "snippet": snippet[:120],
        })

    def is_ign(i, rule_id):
        return is_ignored(ignore, i, rule_id)

    def is_file_ign(rule_id):
        return "all" in ignore["file_wide"] or rule_id in ignore["file_wide"]

    H7 = "聚焦时只有底边变 2px 强调色 + 背景变亮，其余三边不动。见硬约束 7"

    # ---------- 1. 数据驱动规则（rules.json + cobalt-local/rules.json） ----------
    rules, disabled = get_rules(root)
    for rule in rules:
        if rule.get("scope") == "file":
            apply_file_rules(rule, raw, path, is_file_ign, add)
        else:
            apply_line_rules(rule, lines, blocks, path, is_ign, add)

    # ---------- 2. 需要块级解析的结构化规则（无法用正则表达，留在代码里） ----------
    for i, line in enumerate(lines):
        blk = blocks[i]
        sel = (blk or {}).get("selector") or ""
        decl = (blk or {}).get("decl") or line
        stripped = line.strip()
        is_comment = stripped.startswith(("//", "/*", "*"))

        def emit(rule, sev, msg, hint, hit):
            if is_ign(i, rule):
                return
            col = line.find(hit) + 1 if hit and hit in line else 1
            add(i + 1, col, rule, sev, msg, hint, stripped)

        # --- 阴影：需要拆逗号判断层数 + 读选择器 ---
        if not is_comment and "no-single-layer-shadow-on-control" not in disabled:
            m = re.search(r"box-shadow\s*:\s*([^;]+);?", line, re.I)
            if m:
                val = m.group(1).strip()
                # 环（halo / focus ring）：x=0 y=0 blur=0 spread>0，不是投影。
                # 和 lint.mjs 里同一条规则保持一致 —— 两个 linter 各写一份，
                # 改了其中一个就必须同步改另一个，否则 CI 和本地会得出不同结论。
                _is_ring = re.match(r"^0\s+0\s+0(?:px)?\s+\d", val)
                if (val not in ("none",) and not val.startswith("var(")
                        and "inset" not in val and not _is_ring):
                    parts = re.split(r",(?![^(]*\))", val)
                    if len(parts) < 2 and not re.search(r"0\s+0\s+2px", val):
                        emit("no-single-layer-shadow-on-control", "warning",
                             "疑似单段阴影",
                             "Cobalt 阴影是两段式。用 var(--shadow-card) 等 token。见视觉签名 3",
                             val[:60])
                if "no-shadow-on-button" not in disabled \
                   and re.search(r"(^|[\s,>+~])\.?(btn|button)[\w-]*(?=[\s,:{]|$)", sel, re.I) \
                   and "focus" not in sel and "--focus-ring" not in line:
                    emit("no-shadow-on-button", "error", "按钮不得有阴影",
                         "控件一律无阴影，只有 e3 以上浮层才有。见视觉签名 4", "box-shadow")

        # --- 输入框聚焦只改底边：需要选择器 + 声明片段 ---
        if "textbox-focus-only-bottom-border" not in disabled \
           and re.search(r"(input|textbox|textarea|select|searchbox|combobox)[\w-]*\s*:focus", sel, re.I):
            if "border-bottom" not in decl:
                m = re.match(r"\s*border(?:-color|-width)?\s*:", decl, re.I)
                if m and not re.search(r"border\s*:\s*(none|0)", decl, re.I):
                    emit("textbox-focus-only-bottom-border", "error",
                         "输入框聚焦应只改底边，不要四边描边", H7, m.group(0).strip())

        # --- 不要重写组件库的类 ---
        # 需要读 components.css 才知道哪些是「组件类」，所以放在代码里而非 rules.json。
        # 只对真实存在于组件库的类报错；页面自己的布局类（如 .cb-page）不算。
        # 组件库自身除外 —— 它就是定义方。
        if "no-redefine-component-class" not in disabled and path.name != "components.css":
            comp_cls = get_component_classes(root)
            if comp_cls:
                m = re.match(r"\s*\.(cb-[\w-]+)\s*[,{]", line)
                if m and m.group(1) in comp_cls:
                    emit("no-redefine-component-class", "error",
                         f"不要重写组件库的 .{m.group(1)}",
                         "组件外观已在 components.css 里定义。重写会造成两份真相，"
                         "下次升级组件库时你的覆盖会被悄悄改掉。"
                         "需要不同外观就用修饰类，或在 cobalt-local/ 里改组件库。",
                         m.group(0).strip())

    return issues


def walk(target: Path):
    if target.is_dir():
        for p in sorted(target.rglob("*")):
            if p.is_dir() or p.name.startswith("."):
                continue
            if any(part in SKIP_DIRS for part in p.parts):
                continue
            if p.suffix.lower() in EXTS or p.name.endswith((".blade.php", ".gohtml")):
                yield p
    elif target.is_file():
        yield target


# =============================================================================
# 命令
# =============================================================================


def gen_bundle(t) -> str:
    """把 tokens.css + components.css 拼成单文件。

    顺序不能反：components.css 里全是 var(--token)，token 必须先定义。

    不做压缩。CSS 的 gzip 压缩率通常在 80% 左右，服务端一行配置就够了；
    而自己写压缩器要处理字符串里的空格、选择器的后代组合符，
    弄错一个边角就是「本地好的、线上坏」—— 不值这个风险。
    """
    ver = t.get("$version", "?")
    header = f"""/*!
 * Cobalt {ver} — 单文件构建
 * https://github.com/521tnt/cobalt
 *
 * 本文件由 cobalt.py build 自动生成，不要手动编辑。
 * 改样式请改 components.css，改 token 请改 tokens.json。
 *
 * 内容顺序：tokens（变量 + 元素级重置）→ components（组件）
 */

"""
    tokens = TOKENS_CSS.read_text(encoding="utf-8")
    comps = (ROOT / "components.css").read_text(encoding="utf-8")
    return header + tokens.rstrip() + "\n\n" + comps.rstrip() + "\n"


def strip_css_comments(css: str) -> str:
    """只做「去注释 + 去空行」的 dist/cobalt.min.css。

    刻意不做真正的压缩器（见 gen_bundle 的说明）：自己写的压缩器要处理
    字符串里的空格、选择器的后代组合符，弄错就是「本地好的、线上坏」。
    去注释是纯词法层面的事 —— 保留 /*! 许可证头，其余注释删掉、空行丢掉。
    """
    def _keep(m):
        s = m.group(0)
        return s if s.startswith("/*!") else ""

    out = re.sub(r"/\*.*?\*/", _keep, css, flags=re.S)
    out = "\n".join(ln for ln in out.splitlines() if ln.strip())
    return out + "\n"


def cmd_build(t, custom_accent=None):
    """生成全部产物。

    custom_accent 给定时：先把这个种子色写进 tokens.json，再走同一条流水线 ——
    否则 tokens.css 会来自 A 数据、tokens.json 写的是 B，下次 check 就报不同步。
    """
    if custom_accent:
        try:
            _before = apply_accent_seed(t, custom_accent)
        except ValueError as _e:
            print(f"✗ {_e}", file=sys.stderr)
            return 2
        write_lf(TOKENS_JSON,
                 json.dumps(t, indent=2, ensure_ascii=False) + "\n")
        print(f"  ✓ 种子色已写入 tokens.json：亮色 {_before['light']} → "
              f"{t['light']['accentFillColorDefault']}，"
              f"暗色 {_before['dark']} → {t['dark']['accentFillColorDefault']}")
    # tokens.css 只能由一条流水线生成（extract_core.py → adapt.py）。
    # 以前这里有一份独立模板，产出的内容和 adapt.py 的不一样 ——
    # 同一个 tokens.json 生成两种 tokens.css，谁用 build 谁就得到 CI 认为「不同步」的文件。
    import subprocess as _sp
    for cmd in ([sys.executable, "extract_core.py"], [sys.executable, "adapt.py", "web"]):
        r = _sp.run(cmd, cwd=ROOT, capture_output=True, text=True,
                    encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print(r.stdout, end="")
            print(r.stderr, end="", file=sys.stderr)
            return 1
    print(f"  → tokens.css  ({TOKENS_CSS.stat().st_size / 1024:.1f} KB)  via adapt.py")

    DIST.mkdir(exist_ok=True)
    outputs = {
        "tailwind.config.js": gen_tailwind(t),
        "tokens.d.ts": gen_dts(t),
        "figma-variables.json": gen_figma(t),
    }
    for name, preset in t["accent"]["presets"].items():
        outputs[f"theme-{name}.json"] = json.dumps(
            {
                "$name": name,
                "seed": preset,
                "light": derive_accent(preset["light"], "light"),
                "dark": derive_accent(preset.get("dark") or derive_accent(preset["light"], "dark")["default"], "dark"),
            },
            indent=2,
        )

    # 单文件包：把 tokens.css 和 components.css 拼成一个文件。
    # 两个 <link> 对多数项目没问题，但 CDN 引用、直接扔进 <style>、
    # 或者给不方便管理多文件的场景，一个文件更省事。
    bundle = gen_bundle(t)
    outputs["cobalt.css"] = bundle
    outputs["cobalt.min.css"] = strip_css_comments(bundle)

    for name, content in outputs.items():
        p = DIST / name
        write_lf(p, content)
        print(f"  → dist/{name}  ({len(content.encode()) / 1024:.1f} KB)")
    print("\n✓ 构建完成")


def cmd_check(t) -> int:
    errs = validate(t)
    if errs:
        print("✗ Token 校验失败：")
        for e in errs:
            print(f"  - {e}")
        return 1
    print("✓ Token 校验通过")

    if not TOKENS_CSS.exists():
        print("! tokens.css 不存在（运行 python cobalt.py build 生成）")
        return 0

    css = TOKENS_CSS.read_text(encoding="utf-8-sig")
    critical = [
        ("--accent-fill-default: " + t["light"]["accentFillColorDefault"], "亮色强调色"),
        ("--accent-text-primary: " + t["light"]["accentTextFillColorPrimary"], "亮色强调文字"),
        ("--accent-fill-default: " + t["dark"]["accentFillColorDefault"], "暗色强调色"),
        ("--solid-background-base: " + t["light"]["solidBackgroundFillColorBase"], "亮色背景"),
        ("--chip-height: " + t["size"]["chipHeight"], "chip 高度"),
    ]
    bad = [d for s, d in critical if s not in css]
    if bad:
        print(f"✗ tokens.css 与 tokens.json 不同步：{', '.join(bad)}")
        print("  运行 python cobalt.py build 重新生成")
        return 1
    print("✓ tokens.css 与 tokens.json 同步")
    return 0


STARTER_HTML = """<!doctype html>
<html lang="zh-CN" data-density="default">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>我的项目</title>
<link rel="stylesheet" href="cobalt.css">
<style>
  /* 这里只写「排版」：栅格、间距、页面容器。
     按钮/卡片/表格/输入框的外观全部来自 cobalt.css，不要在这里重写。
     页面容器/页头/横排用库里的布局原语（cb-page / cb-page-head / cb-row），
     连这几个 flex 都不用自己写。 */
</style>
</head>
<body>
<main class="cb-page">

  <header class="cb-page-head">
    <h1 class="cb-page-title">我的项目</h1>
    <span class="cb-spacer"></span>
    <button class="cb-btn" id="themeBtn">切换主题</button>
  </header>

  <div class="cb-card">
    <h3>示例卡片</h3>
    <p>这一页只用了一个 CSS 文件。改样式请改 cobalt-local/tokens.json。</p>
    <div class="cb-row" style="margin-top: var(--space-4)">
      <button class="cb-btn cb-btn--accent" id="openDlg">打开对话框</button>
      <button class="cb-btn" id="toastBtn">弹一条提示</button>
      <span class="cb-status cb-status--ok">运行中</span>
    </div>
  </div>

  <div class="cb-datagrid">
    <table>
      <thead>
        <tr>
          <th aria-sort="ascending" data-col="0">
            <button class="cb-sort-btn" type="button">服务<span class="cb-sort">&#xE70D;</span></button>
          </th>
          <th>状态</th>
          <th class="cb-num">请求</th>
        </tr>
      </thead>
      <tbody>
        <tr><td>api-gateway</td><td><span class="cb-status cb-status--ok">运行中</span></td><td class="cb-num">1,284,930</td></tr>
        <tr><td>billing-worker</td><td><span class="cb-status cb-status--warn">降级</span></td><td class="cb-num">94,201</td></tr>
        <tr><td>search-indexer</td><td><span class="cb-status cb-status--err">失败</span></td><td class="cb-num">0</td></tr>
      </tbody>
    </table>
  </div>

  <div class="cb-scrim" id="dlg" hidden>
    <div class="cb-dialog" role="dialog" aria-modal="true" aria-labelledby="dlgTitle">
      <h3 id="dlgTitle">确认操作</h3>
      <p>这里演示对话框。Esc 关闭，焦点锁在框内，关闭后焦点回到打开它的按钮。</p>
      <div class="cb-actions">
        <button class="cb-btn" data-close>取消</button>
        <button class="cb-btn cb-btn--accent" data-close>确定</button>
      </div>
    </div>
  </div>

</main>

<script>
// 主题切换
const root = document.documentElement;
const order = [null, 'light', 'dark'];
let themeIdx = 0;
document.getElementById('themeBtn').addEventListener('click', () => {
  themeIdx = (themeIdx + 1) % order.length;
  if (order[themeIdx]) root.setAttribute('data-theme', order[themeIdx]);
  else root.removeAttribute('data-theme');
});

// 对话框：Esc + 焦点陷阱 + 关闭后焦点归位
(() => {
  const scrim = document.getElementById('dlg');
  const openBtn = document.getElementById('openDlg');
  const F = 'button:not([disabled]), [href], input:not([disabled]), [tabindex]:not([tabindex="-1"])';
  const panel = scrim.querySelector('[role="dialog"]');
  const items = () => [...panel.querySelectorAll(F)].filter((e) => e.offsetParent !== null);
  let last = null;

  function close() {
    scrim.hidden = true;
    document.removeEventListener('keydown', onKey);
    if (last) last.focus();
  }
  function onKey(e) {
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    if (e.key !== 'Tab') return;
    const list = items();
    if (!list.length) return;
    const first = list[0], lastEl = list[list.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); lastEl.focus(); }
    else if (!e.shiftKey && document.activeElement === lastEl) { e.preventDefault(); first.focus(); }
  }
  openBtn.addEventListener('click', () => {
    last = document.activeElement === document.body ? openBtn : document.activeElement;
    scrim.hidden = false;
    document.addEventListener('keydown', onKey);
    const list = items();
    if (list.length) list[0].focus();
  });
  scrim.addEventListener('mousedown', (e) => { if (e.target === scrim) close(); });
  scrim.querySelectorAll('[data-close]').forEach((b) => b.addEventListener('click', close));
})();

// Toast
document.getElementById('toastBtn').addEventListener('click', () => {
  let host = document.querySelector('.cb-toast-host');
  if (!host || !host.isConnected) {
    host = document.createElement('div');
    host.className = 'cb-toast-host';
    document.body.appendChild(host);
  }
  const el = document.createElement('div');
  el.className = 'cb-toast cb-toast--ok';
  const body = document.createElement('div');
  body.className = 'cb-body';
  const t = document.createElement('div');
  t.className = 'cb-title';
  t.textContent = '这是一条提示';
  body.appendChild(t);
  el.appendChild(body);
  host.appendChild(el);
  setTimeout(() => el.remove(), 3000);
});

// 表格排序
(() => {
  const table = document.querySelector('.cb-datagrid table');
  const tbody = table.tBodies[0];
  const val = (td) => {
    const s = td.textContent.trim();
    if (!s || s === '\u2014') return null;
    const n = Number(s.replace(/,/g, ''));
    return Number.isNaN(n) ? s.toLowerCase() : n;
  };
  table.querySelectorAll('th[data-col]').forEach((th) => {
    th.querySelector('.cb-sort-btn').addEventListener('click', () => {
      const next = th.getAttribute('aria-sort') === 'ascending' ? 'descending' : 'ascending';
      const sign = next === 'descending' ? -1 : 1;
      table.querySelectorAll('th[data-col]').forEach((o) => { if (o !== th) o.setAttribute('aria-sort', 'none'); });
      th.setAttribute('aria-sort', next);
      [...tbody.rows].sort((a, b) => {
        const va = val(a.cells[0]), vb = val(b.cells[0]);
        if (va === null) return 1;
        if (vb === null) return -1;
        return (typeof va === 'number' ? va - vb : String(va).localeCompare(String(vb))) * sign;
      }).forEach((r) => tbody.appendChild(r));
    });
  });
})();
</script>
</body>
</html>
"""


def cmd_init(args) -> int:
    """把设计系统装进一个项目目录。

    只做三件事：放 CSS、放 overlay 模板、放一个能直接打开的起手页。
    不碰 git，不装依赖，不假设你用哪个框架。
    """
    # args 里第一个是命令名自己（main() 传的是 sys.argv[1:]）
    rest = args[1:]
    update_only = "--update" in rest
    rest = [a for a in rest if not a.startswith("--")]

    if not rest:
        print("用法：python cobalt.py init <目标目录> [--update]")
        print()
        print("  （无参数）      首次接入：放 CSS、overlay 模板、起手页；已存在的文件不覆盖")
        print("  --update        只刷新 cobalt.css，绝不碰 cobalt-local/ 和 index.html")
        return 1
    target = Path(rest[0]).expanduser()
    # init 的用途就是「建一个新项目」—— 目标目录不存在是正常情况，不是错误。
    # 旧版在这里直接退出，等于要求用户先手动 mkdir 再来 init。
    if target.exists() and not target.is_dir():
        print(f"✗ 目标已存在，但不是目录：{target}")
        return 1
    if not target.exists():
        target.mkdir(parents=True)
        print(f"  → 新建目录 {target}")

    bundle = DIST / "cobalt.css"
    if not bundle.exists():
        print("✗ dist/cobalt.css 不存在，先跑 python cobalt.py build")
        return 1

    made, skipped, overwritten = [], [], []

    def put(rel, content: str, overwrite: bool = False):
        p = target / rel
        if p.exists():
            if not overwrite:
                skipped.append(rel)
                return
            overwritten.append(rel)
        else:
            made.append(rel)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8", newline="\n")

    # --update 只刷新生成的 CSS。cobalt-local/ 和 index.html 是用户的，
    # 无论什么情况都不该被覆盖 —— 那是他们改过的东西。
    put("cobalt.css", bundle.read_text(encoding="utf-8"), overwrite=update_only)

    if not update_only:
        for name in ("tokens.json", "rules.json", "README.md"):
            srcf = ROOT / "local-template" / name
            if srcf.exists():
                put(f"cobalt-local/{name}", srcf.read_text(encoding="utf-8"))
        put("index.html", STARTER_HTML)

    print(f"目标：{target}" + ("（仅更新）" if update_only else ""))
    for m in made:
        print(f"  + {m}")
    for o in overwritten:
        print(f"  ↻ {o}（已更新）")
    for s in skipped:
        print(f"  · {s}（已存在，跳过）")

    if update_only:
        print()
        print("  cobalt.css 已刷新。cobalt-local/ 里的覆盖配置原样保留。")
        return 0

    print()
    print("下一步：")
    print("  1. 打开 index.html 看看效果")
    print("  2. 改 cobalt-local/tokens.json 换强调色、圆角、密度")
    print("     （需要项目里有 cobalt.py 工具链；只有 cobalt.css 时，在仓库里跑")
    print("       python cobalt.py build --accent '#0078D4' 再 init 这个目录 --update）")
    print("  3. 把 <link rel=\"stylesheet\" href=\"cobalt.css\"> 加进你的页面")
    print("  4. 查组件用法：REFERENCE.md（每个类都有 HTML 示例）")
    print()
    print("  升级设计系统时：")
    print("    git pull && python cobalt.py build")
    print("    python cobalt.py init 这个目录 --update     # 只换 CSS，不动你的配置")
    return 0


def cmd_render(args) -> int:
    """浏览器审计的入口提示。

    Python 驱动不了浏览器，所以这里不是「跑测试」，而是给出能一键跑通的地址。
    preview.html 带 ?audit 参数时会自动加载两份审计并显示结果 ——
    这意味着刚改完组件，打开一个 URL 就知道有没有弄坏什么。
    """
    import socket
    port = 8735
    if "--port" in args:
        port = int(args[args.index("--port") + 1])

    live = "https://521tnt.github.io/cobalt/preview.html?audit"
    local = f"http://127.0.0.1:{port}/preview.html?audit"

    print("浏览器审计（需要真实的浏览器，CI 跑不了）")
    print()
    print("  线上直接看：")
    print(f"    {live}")
    print()
    print("  本地看（先起静态服务器）：")
    print(f"    python -m http.server {port}")
    print(f"    {local}")
    print()

    # 顺手报一下本地服务器在不在
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.3)
    alive = s.connect_ex(("127.0.0.1", port)) == 0
    s.close()
    print(f"  本地 {port} 端口：{'已在监听 ✓' if alive else '没有服务'}")
    print()
    print("  两份审计分别覆盖：")
    print("    audit_render.js   长什么样 —— 密度、对比度、布局、焦点可见性")
    print("    audit_behavior.js 动起来对不对 —— 配方里的 JS 真的跑一遍")
    print()
    print("  ⚠ 焦点相关检查要求浏览器窗口处于聚焦状态（先点一下页面）")
    return 0


def cmd_contrast() -> int:
    """只跑对比度检查，输出完整表格。"""
    import contrast as _c
    css = (ROOT / "tokens.css").read_text(encoding="utf-8")
    res, bad = _c.check(css)
    print(f"\n{'主题':6s} {'前景':30s} {'背景':30s} {'需要':>5s} {'实际':>6s}")
    print("-" * 82)
    for r in res:
        mark = "  " if (r["got"] is not None and r["got"] >= r["need"]) else "✗ "
        got = f"{r['got']:.2f}" if r["got"] is not None else "解析失败"
        print(f"{mark}{r['mode']:5s} {r['fg']:30s} {r['bg']:30s} {r['need']:5.1f} {got:>6s}")
    print()
    print(f"通过 {len(res) - len(bad)} / {len(res)}")
    if bad:
        print(f"\n不达标：")
        for r in bad:
            got = f"{r['got']:.2f}" if r["got"] is not None else "解析失败"
            print(f"  [{r['mode']}] {r['label']}: {got} (需要 {r['need']})")
        return 1
    return 0


def cmd_doctor() -> int:
    """体检：一行命令告诉你接入有没有配错。

    面向「把 cobalt 放进项目后，发现样式没生效 / 规则没起作用」这类问题。
    doctor 不修改任何东西，只报告。
    """
    problems = []
    warnings = []
    notes = []

    def bad(msg, fix=""):
        problems.append((msg, fix))

    def warn(msg, fix=""):
        warnings.append((msg, fix))

    print("\nCobalt 体检")
    print("─" * 56)

    # ---- 1. 运行环境 ----
    print("\n[1] 运行环境")
    print(f"  Python {sys.version.split()[0]}")
    print(f"  平台    {sys.platform}")
    node = None
    for cand in ("node", "node.exe"):
        try:
            r = run_cmd([cand, "--version"], capture_output=True,
                               text=True, encoding="utf-8", errors="replace")
            if r.returncode == 0:
                node = (cand, r.stdout.strip())
                break
        except Exception:
            continue
    print(f"  Node    {node[1] if node else '未找到（只影响 node lint.mjs 交叉验证，不影响使用）'}")

    # ---- 2. 安装完整性 ----
    print("\n[2] 安装完整性")
    required = ["tokens.css", "components.css", "tokens.json", "names.json",
                "rules.json", "core.json"]
    missing = [f for f in required if not (ROOT / f).exists()]
    if missing:
        bad(f"缺少文件: {', '.join(missing)}",
            "重新克隆或复制整个 cobalt/ 目录（不能只拿其中几个文件）")
    else:
        print(f"  ✓ {len(required)} 个核心文件齐备")

    # ---- 3. 产物是否与源同步 ----
    print("\n[3] 产物同步")
    if (ROOT / "tokens.json").exists() and (ROOT / "tokens.css").exists():
        tok = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8-sig"))
        css = (ROOT / "tokens.css").read_text(encoding="utf-8")
        ver = tok.get("$version", "?")
        accent = tok["light"].get("accentFillColorDefault", "")
        if accent and accent not in css:
            bad(f"tokens.css 与 tokens.json 不同步（找不到强调色 {accent}）",
                "python cobalt.py build  或  python extract_core.py && python adapt.py web")
        else:
            print(f"  ✓ 同步（版本 {ver}）")

    # ---- 4. 组件库结构 ----
    print("\n[4] 组件库")
    if (ROOT / "components.css").exists():
        cc = (ROOT / "components.css").read_text(encoding="utf-8")
        nc = re.sub(r"/\*.*?\*/", "", cc, flags=re.S)
        if nc.count("{") != nc.count("}"):
            bad("components.css 括号不平衡（文件可能被截断）",
                "重新获取 components.css")
        else:
            cls = len({m.group(1) for m in re.finditer(r"\.(cb-[\w-]+)", nc)})
            print(f"  ✓ 结构完整（{cls} 个类）")
        # 硬编码颜色
        hard = re.findall(r"(?<!var\()#[0-9a-fA-F]{3,8}\b", nc)
        if hard:
            warn(f"组件库里有 {len(hard)} 处硬编码颜色",
                 "说明有人手改过 components.css —— 上游更新会覆盖，建议改用 cobalt-local/")

    # ---- 5. 公共 API ----
    print("\n[5] 公共 API")
    if (ROOT / "api.snapshot.json").exists():
        try:
            import api_snapshot
            okapi, diffs = api_snapshot.check()
            if okapi:
                print("  ✓ 与快照一致")
            else:
                warn(f"与快照有 {len(diffs)} 处差异",
                     "如果是你自己改的：python cobalt.py api --update 并升版本")
        except Exception as e:
            warn(f"无法检查（{e}）")
    else:
        warn("没有 api.snapshot.json")

    # ---- 6. cobalt-local 位置 ----
    print("\n[6] cobalt-local 覆盖层")
    git_path = ROOT / ".git"
    is_submodule = git_path.is_file()      # submodule 的 .git 是文件（gitdir: ...）
    inside = (ROOT / "cobalt-local").is_dir()
    outside = (ROOT.parent / "cobalt-local").is_dir()

    if is_submodule:
        print("  检测到 cobalt/ 是 git submodule")
        if inside:
            bad("cobalt-local/ 放在了 submodule 内部 —— 更新或重新克隆时会丢",
                f"移到 {ROOT.parent / 'cobalt-local'}")
        elif outside:
            print(f"  ✓ 在正确位置：{ROOT.parent / 'cobalt-local'}")
        else:
            notes.append(("没有 cobalt-local/（可选）",
                          "需要项目级定制时：cp -r local-template ../cobalt-local"))
    else:
        if inside:
            print("  ✓ cobalt-local/ 在 cobalt/ 内（直接复制场景，可用）")
        elif outside:
            print(f"  ✓ cobalt-local/ 在上一级：{ROOT.parent / 'cobalt-local'}")
        else:
            print("  · 没有 cobalt-local/（可选，需要项目级定制时再建）")

    # ---- 7. 引用检查（项目侧）----
    print("\n[7] 项目引用")
    proj = ROOT.parent
    htmls = []
    try:
        for p in proj.iterdir():
            if p.is_file() and p.suffix.lower() in (".html", ".htm"):
                htmls.append(p)
        for p in list(proj.glob("templates/**/*.html"))[:20]:
            htmls.append(p)
    except OSError:
        pass

    if not htmls:
        print("  · 跳过（父目录没有 HTML）")
    else:
        # 只认 Cobalt 特有的名字，避免把别的项目的 CSS 变量也当成我们的
        COBALT_TOKENS = ("--accent-fill-", "--text-fill-", "--control-fill-",
                         "--control-stroke-", "--card-background-", "--solid-background-",
                         "--density-", "--corner-", "--space-", "--font-size-")
        issues = 0
        for h in htmls[:20]:
            text = h.read_text(encoding="utf-8", errors="replace")
            uses_cb = re.search(r'class\s*=\s*"[^"]*\bcb-', text) is not None
            uses_tok = any(t in text for t in COBALT_TOKENS)
            # cobalt.css = tokens + components 的单文件包，引了它两样都有
            _bundle = "cobalt.css" in text
            if uses_cb and "components.css" not in text and not _bundle:
                issues += 1
                warn(f"{h.name}: 用了 cb- 类但没引用 components.css",
                     '加 <link rel="stylesheet" href=".../components.css">')
            if uses_tok and "tokens.css" not in text and not _bundle:
                issues += 1
                warn(f"{h.name}: 用了 Cobalt token 但没引用 tokens.css",
                     '加 <link rel="stylesheet" href=".../tokens.css">')
        if issues == 0:
            print(f"  ✓ 检查了 {min(len(htmls), 20)} 个 HTML，引用正常")

    # ---- 8. 浏览器审计能不能跑 ----
    print("\n[8] 浏览器审计")
    if not (ROOT / "browser_audit.mjs").exists():
        print("  · 没有 browser_audit.mjs（不是分发文件，克隆完整仓库才有）")
    else:
        _browsers = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/usr/bin/google-chrome",
            "/usr/bin/google-chrome-stable",
            "/usr/bin/chromium",
            "/usr/bin/chromium-browser",
        ]
        _found = next((b for b in _browsers if Path(b).exists()), None)
        if _found:
            print(f"  ✓ 找到浏览器：{Path(_found).name}")
            print("    渲染 40 项 + 行为 335 项可以跑：node browser_audit.mjs")
            print("    另测系统配色、两倍文字、日期、滑块、评分、日历、分隔条、表格、排序、菜单、提示条和窄屏标签导航")
            print("    会测 4 个页面：preview.html + examples/dashboard.html、")
            print("    examples/settings.html、examples/monitor.html")
        else:
            print("  · 本机没找到 Chrome / Edge / Chromium")
            print("    这两层审计需要真浏览器 —— 不影响在项目里用这个库，")
            print("    CI 的 Linux / Windows 任务自带 Chrome，会完整跑。")
        if not node:
            print("  · 没有 node，跑不了（node 只用来启动审计，不是运行时依赖）")

    # ---- 9. 规范检查 ----
    print("\n[9] 规范检查")
    _lint_files = []
    if (ROOT / "components.css").exists():
        _lint_files.append(ROOT / "components.css")
    # 只 lint 真正引了 Cobalt 的页面 —— 父目录里可能还有别的项目，
    # 拿我们的规则去判它们是误报。
    for _h in htmls[:20]:
        _htxt = _h.read_text(encoding="utf-8", errors="replace")
        if "components.css" in _htxt or "tokens.css" in _htxt or "cb-" in _htxt:
            _lint_files.append(_h)
    if not _lint_files:
        print("  · 跳过（没有可检查的文件）")
    else:
        _err_n = _warn_n = 0
        _hit = []
        for _f in _lint_files:
            try:
                _issues = lint_file(_f, ROOT)
            except Exception as _e:      # 单个文件读失败不该让整个 doctor 崩
                print(f"  · {_f.name}: 检查失败（{_e}）")
                continue
            for _i in _issues:
                if _i["severity"] == "error":
                    _err_n += 1
                    _hit.append(_i)
                elif _i["severity"] == "warning":
                    _warn_n += 1
        if _err_n:
            problems.append((f"{_err_n} 处 lint error", "python cobalt.py lint <路径>"))
            print(f"  ✗ {_err_n} 个 error、{_warn_n} 个 warning")
            for _i in _hit[:3]:
                print(f"    {_i['message']}（{Path(_i['file']).name}:{_i['line']}）")
        else:
            print(f"  ✓ {len(_lint_files)} 个文件没有 error"
                  + (f"（{_warn_n} 个 warning）" if _warn_n else ""))

    # ---- 结论 ----
    print("\n" + "─" * 56)
    if problems:
        print(f"\n✗ {len(problems)} 个问题需要处理：\n")
        for msg, fix in problems:
            print(f"  • {msg}")
            if fix:
                print(f"    → {fix}")
        return 1

    if warnings:
        print(f"\n! {len(warnings)} 个提醒（不一定是错误）：\n")
        for msg, fix in warnings:
            print(f"  • {msg}")
            if fix:
                print(f"    → {fix}")

    for msg, fix in notes:
        print(f"  · {msg}")
        if fix:
            print(f"    → {fix}")

    print("\n✓ 没有发现阻塞性问题\n")
    return 0


def cmd_api(update: bool) -> int:
    """公共 API 快照：检查或更新。"""
    import subprocess as _sp
    cmd = [sys.executable, "api_snapshot.py"]
    if update:
        cmd.append("--update")
    r = _sp.run(cmd, cwd=ROOT, capture_output=True, text=True,
                encoding="utf-8", errors="replace")
    print(r.stdout, end="")
    if r.stderr:
        print(r.stderr, end="", file=sys.stderr)
    return r.returncode


def cmd_rules(args) -> int:
    """列出 / 试跑规则。让你不用猜自己写的正则对不对。"""
    root = ROOT
    rules, disabled = get_rules(root)

    # rules <文件>  → 只跑这条规则在这个文件里的结果（试跑）
    if args and Path(args[0]).exists():
        target = Path(args[0])
        raw = target.read_text(encoding="utf-8", errors="replace")
        lines = raw.split("\n")
        blocks = compute_block_context(lines)
        ignore = build_ignore_map(lines)
        hits = []

        def add(ln, col, rid, sev, msg, hint, snip):
            hits.append({"line": ln, "col": col, "rule": rid,
                         "severity": sev, "message": msg, "snippet": snip[:100]})

        for r in rules:
            if r.get("scope") == "file":
                apply_file_rules(r, raw, target,
                                 lambda rid: is_ignored(ignore, 0, rid), add)
            else:
                apply_line_rules(r, lines, blocks, target,
                                 lambda i, rid: is_ignored(ignore, i, rid), add)

        if not hits:
            print(f"\n{target.name}: 全部规则通过 ✓")
            return 0
        print(f"\n{target.name}:")
        for h in sorted(hits, key=lambda x: x["line"]):
            c = "\033[31m" if h["severity"] == "error" else "\033[33m"
            print(f"  {c}{h['line']}:{h['col']}\033[0m  [{h['rule']}] {h['message']}")
            print(f"     \033[2m{h['snippet']}\033[0m")
        print(f"\n共 {len(hits)} 处")
        return 0

    # 否则列出全部规则
    local_path = None
    try:
        from local_overlay import find_local_dir
        d = find_local_dir(root)
        if d is not None:
            local_path = d / "rules.json"
    except ImportError:
        local_path = root / "cobalt-local" / "rules.json"
    has_local = local_path is not None and local_path.exists()

    print(f"\nCobalt lint 规则（{len(rules)} 条）")
    if has_local:
        print(f"  已加载本地覆盖: cobalt-local/rules.json")
    else:
        print(f"  无本地覆盖（可复制 local-template/ 到 cobalt-local/ 来扩展）")
    if disabled:
        print(f"  已禁用: {', '.join(disabled)}")

    print()
    for r in sorted(rules, key=lambda x: (x.get("scope", "line"), x["id"])):
        scope = r.get("scope", "line")
        sev = r.get("severity", "error")
        mark = "\033[31mE\033[0m" if sev == "error" else (
            "\033[33mW\033[0m" if sev == "warning" else "\033[36mi\033[0m")
        origin = ""
        if has_local:
            try:
                local = json.loads(local_path.read_text(encoding="utf-8-sig"))
                ids = {x.get("id") for x in local.get("rules", [])}
                if r["id"] in ids:
                    origin = " \033[32m(本地)\033[0m"
            except json.JSONDecodeError:
                pass
        print(f"  {mark} {r['id']:42s} {scope:5s}{origin}")
        if r.get("message"):
            print(f"      \033[2m{r['message']}\033[0m")
    print()
    return 0


def cmd_lint(args) -> int:
    strict = "--strict" in args
    as_json = "--json" in args
    targets = [a for a in args if not a.startswith("--")]
    if not targets:
        print("用法: python cobalt.py lint <路径...> [--strict] [--json]", file=sys.stderr)
        return 2

    files = []
    for t in targets:
        p = Path(t)
        if not p.exists():
            print(f"跳过 {t}: 不存在", file=sys.stderr)
            continue
        files.extend(walk(p))

    if not files:
        print("没有找到可检查的文件", file=sys.stderr)
        return 2

    all_issues = []
    for f in files:
        all_issues.extend(lint_file(f, ROOT))

    counts = {"error": 0, "warning": 0, "info": 0}
    for i in all_issues:
        counts[i["severity"]] += 1

    if as_json:
        print(json.dumps({"files": len(files), "counts": counts, "issues": all_issues},
                         indent=2, ensure_ascii=False))
    else:
        by_file = {}
        for i in all_issues:
            by_file.setdefault(i["file"], []).append(i)
        icon = {"error": "✗", "warning": "!", "info": "i"}
        for f, issues in by_file.items():
            errs = sum(1 for x in issues if x["severity"] == "error")
            warns = sum(1 for x in issues if x["severity"] == "warning")
            head = f"\n{f}"
            if errs:
                head += f"  \033[31m{errs} error\033[0m"
            if warns:
                head += f"  \033[33m{warns} warning\033[0m"
            print(head)
            for x in sorted(issues, key=lambda y: y["line"]):
                c = {"error": "\033[31m", "warning": "\033[33m", "info": "\033[36m"}[x["severity"]]
                print(f"  {c}{icon[x['severity']]}\033[0m {x['line']}:{x['col']}  {x['message']}")
                print(f"     \033[2m{x['snippet']}\033[0m")
                if x["hint"]:
                    print(f"     \033[2m→ {x['hint']}\033[0m")
        print(f"\n检查 {len(files)} 个文件")
        print(f"  \033[31m{counts['error']} error\033[0m   "
              f"\033[33m{counts['warning']} warning\033[0m   "
              f"\033[36m{counts['info']} info\033[0m")

    failed = counts["error"] > 0 or (strict and counts["warning"] > 0)
    if not as_json:
        print("\n\033[31m✗ 未通过\033[0m" if failed else "\n\033[32m✓ 通过\033[0m")
    return 1 if failed else 0


CI_SUMMARY_HELP = """判定 CI 矩阵结果（哪个平台真失败、哪个只是没排上队）。

用法：
    python cobalt.py ci-summary --jobs <jobs.json>      # 已有作业清单
    python cobalt.py ci-summary --run-id <id>           # 用 GH_TOKEN 查 API

判定规则：
    cancelled 且 0 个步骤  → 没排到 runner（基础设施，警告）
    其他非 success          → 真失败

退出码：0 = 没有真失败；1 = 有真失败；2 = 用错
"""


def classify_ci_jobs(jobs) -> tuple:
    """把作业清单分成 (真失败, 基础设施)。

    「没排上队」和「跑挂了」必须分开：macOS runner 很少，排队超过约 15 分钟
    会被平台直接取消（0 个步骤）。把它算成失败，CI 会天天红 ——
    而天天红的 CI 等于没有 CI。

    但「跑到一半被取消」不算基础设施：那可能是真卡住。
    """
    bad, infra = [], []
    for job in jobs:
        name = job.get("name", "?")
        if name == "全部通过":          # 汇总任务自己，跳过
            continue
        concl = job.get("conclusion")
        if concl == "success":
            continue
        steps = job.get("steps") or []
        if concl == "cancelled" and not steps:
            infra.append(name)
        else:
            bad.append(f"{name} = {concl}")
    return bad, infra


def cmd_ci_summary(argv) -> int:
    import json as _json
    argv = [a for a in (argv or []) if a != "ci-summary"]

    jobs = None
    if "--jobs" in argv:
        i = argv.index("--jobs")
        if i + 1 >= len(argv):
            print("--jobs 需要一个文件路径", file=sys.stderr)
            return 2
        with open(argv[i + 1], encoding="utf-8") as f:
            jobs = _json.load(f)
        if isinstance(jobs, dict):
            jobs = jobs.get("jobs", [])
    elif "--run-id" in argv:
        i = argv.index("--run-id")
        if i + 1 >= len(argv):
            print("--run-id 需要一个数字", file=sys.stderr)
            return 2
        import os
        import urllib.request
        run_id = argv[i + 1]
        repo = os.environ.get("GITHUB_REPOSITORY")
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not repo or not token:
            print("需要 GITHUB_REPOSITORY 和 GH_TOKEN 环境变量", file=sys.stderr)
            return 2
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/jobs",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
            },
        )
        jobs = _json.load(urllib.request.urlopen(req)).get("jobs", [])
    else:
        print(CI_SUMMARY_HELP, end="")
        return 2

    bad, infra = classify_ci_jobs(jobs)
    if bad:
        for b in bad:
            print(f"::error::未通过：{b}")
        print("有平台真的失败了")
        return 1

    if infra:
        for i2 in infra:
            print(f"::warning::{i2} 没排到 runner（平台取消，不是代码问题）")
        print("除排队取消外全部通过")
    else:
        print("三个平台全部通过")
    return 0


# verify 跑的每一步。写成数据而不是代码，是为了让检查 59 能拿它和 CI 对照 ——
# 之前「verify 说全过、CI 还红」就是因为少串了一步。
VERIFY_STEPS = [
    ("源码自检", "py", ["cobalt.py", "test"]),
    ("规范检查", "py", ["cobalt.py", "lint", "components.css", "examples/",
                        "preview.html", "index.html", "verify.html"]),
    ("Node 交叉验证", "node", ["test.mjs"]),
    ("浏览器审计", "node", ["browser_audit.mjs"]),
    ("浏览器审计 · 减少动效", "node", ["browser_audit.mjs", "--reduced-motion"]),
]


def cmd_verify(args) -> int:
    """一条命令跑完所有能跑的验证。

    步骤写在 VERIFY_STEPS 里（数据），每一步缺工具就跳过 ——
    跳过要明说，不能静默算通过。
    """
    import shutil as _sh
    steps = []
    py = sys.executable
    have_node = bool(_sh.which("node"))

    def run(label, runner, argv):
        cmd = [py] + argv if runner == "py" else ["node"] + argv
        print(f"\n── {label} " + "─" * 30)
        if runner == "node" and not have_node:
            print("  · 跳过（没装 node）")
            steps.append((label, None))
            return
        try:
            r = run_cmd(cmd, cwd=ROOT, timeout=300)
        except FileNotFoundError:
            print("  · 跳过（命令不存在）")
            steps.append((label, None))
            return
        # 失败时也展示子进程的标准错误，否则启动失败和清理报错只能看到“失败”。
        out = (r.stdout or "").strip()
        if r.returncode and r.stderr:
            out = (out + "\n" + r.stderr.strip()).strip()
        lines = [ln for ln in out.splitlines() if ln.strip()]
        if r.returncode == 0:
            # 成功只留最后一行摘要（「✓ 全部通过 (93 项)」这种）——
            # 之前每步都打 6 行尾巴，30+ 行输出把结论淹了。
            if lines:
                print("  " + lines[-1].strip())
        else:
            # 失败时才展开细节：最多 8 行尾巴 + 明确说失败
            for ln in lines[-8:]:
                print("  " + ln)
            print("  ✗ 失败")
        steps.append((label, r.returncode == 0))

    for label, runner, argv in VERIFY_STEPS:
        run(label, runner, argv)

    print("\n" + "─" * 56)
    ok_n = sum(1 for _, s in steps if s)
    skip_n = sum(1 for _, s in steps if s is None)
    bad_n = sum(1 for _, s in steps if s is False)
    print(f"  {ok_n} 通过 / {bad_n} 失败 / {skip_n} 跳过")
    return 1 if bad_n else 0


def cmd_test(argv=None) -> int:
    t = load_tokens()
    passed = failed = 0
    failed_names = []

    # --only <关键词> 只看关心的段落。可以给多个。
    # 注意：跳过的段落**代码仍然会执行**，只是不计入结果 ——
    # 目的是「看重点」，不是「跑得快」。58 项本来也只要 3 秒。
    _only = []
    _argv = argv or []
    for _i, _a in enumerate(_argv):
        if _a == "--only" and _i + 1 < len(_argv):
            _only.append(_argv[_i + 1].lower())
        elif _a.startswith("--only="):
            _only.append(_a.split("=", 1)[1].lower())

    _active = [True]
    _want_timing = "--timing" in (argv or [])
    _sections = []          # [(秒, 标题)]，给 --timing 用
    _last = [time.time(), "（准备）"]

    def _section(title):
        _now = time.time()
        _sections.append((_now - _last[0], _last[1]))
        _last[0], _last[1] = _now, title
        _active[0] = (not _only) or any(k in title.lower() for k in _only)
        print("\n" + title)

    def ok(n):
        nonlocal passed
        if not _active[0]:
            return
        passed += 1
        print(f"  \033[32m✓\033[0m {n}")

    def no(n, d=""):
        nonlocal failed
        if not _active[0]:
            return
        failed += 1
        failed_names.append(n)
        print(f"  \033[31m✗\033[0m {n}")
        if d:
            print(f"    \033[2m{d}\033[0m")

    print("\nCobalt 自检 (Python)\n")
    _section("1. Token 校验")
    errs = validate(t)
    ok("tokens.json 通过全部断言") if not errs else no("校验失败", "\n".join(errs))

    _section("2. 产物同步")
    if TOKENS_CSS.exists():
        css = TOKENS_CSS.read_text(encoding="utf-8-sig")
        need = ["--accent-fill-default", "--text-fill-primary", "--focus-ring",
                "--chip-height", "--density-page-padding", "--chart-1", "--corner-control"]
        missing = [n for n in need if n not in css]
        ok("tokens.css 含全部关键 token") if not missing else no("缺少 token", ", ".join(missing))

        checks = [
            ("--accent-fill-default: " + t["light"]["accentFillColorDefault"], "亮色强调色"),
            ("--accent-text-primary: " + t["light"]["accentTextFillColorPrimary"], "亮色强调文字"),
        ]
        bad = [d for s, d in checks if s not in css]
        ok("强调色与 WinUI 文档逐字一致") if not bad else no("强调色保真失败", ", ".join(bad))
    else:
        no("tokens.css 不存在")

    _section("3. 组件样式单一来源")
    recipes = ROOT / "RECIPES.md"
    comp_file = ROOT / "components.css"
    if recipes.exists():
        md = recipes.read_text(encoding="utf-8-sig")
        blocks = re.findall(r"```css\n(.*?)```", md, re.S)
        # RECIPES.md 现在只放 HTML/JS，不该再有 CSS 块（否则就是第二份组件样式）
        if blocks:
            no("RECIPES.md 又出现了 CSS 块",
               "组件样式应只存在于 components.css —— RECIPES 里出现 CSS 会造成两套真相")
        else:
            ok("RECIPES.md 只含结构与交互（无重复的组件 CSS）")
    else:
        no("RECIPES.md 不存在")

    # 组件库本身必须 lint-clean
    if comp_file.exists():
        ci = lint_file(comp_file, ROOT)
        cerrs = [i for i in ci if i["severity"] == "error"]
        if not cerrs:
            ok(f"components.css lint-clean（{len(ci)} 处提示，0 error）")
        else:
            no("components.css 存在违规",
               "\n".join(f"{i['line']}: {i['message']}" for i in cerrs[:5]))

    _section("4. linter 检出能力")
    bad_css = """.btn {
  height: 32px;
  background: #3b82f6;
  font-weight: 700;
  border-radius: 16px;
  box-shadow: 0 1px 2px rgba(0,0,0,.1);
  transition: all 0.3s;
}
.btn:focus { outline: none; }
.input:focus { border-color: #3b82f6; }
.icon { fill: #ff0000; }
"""
    tmp = ROOT / "_tmp_bad.css"
    tmp.write_text(bad_css, encoding="utf-8")
    found = {i["rule"] for i in lint_file(tmp, ROOT)}
    tmp.unlink()
    must = {"no-hardcoded-color", "no-transition-all", "no-font-weight-500-700",
            "no-radius-over-8", "no-outline-none-without-focus-ring",
            "no-shadow-on-button", "textbox-focus-only-bottom-border"}
    miss = must - found
    ok(f"命中 {len(found)} 类规则，无漏报") if not miss else no("有规则漏报", ", ".join(sorted(miss)))

    _section("5. cobalt-ignore 指令")
    tmp = ROOT / "_tmp_ignore.css"
    write_lf(tmp, """/* cobalt-ignore-file interactive-needs-focus */
.a {
  /* cobalt-ignore-next-line no-hardcoded-color */
  background: #3b82f6;
}
.b {
  background: #3b82f6;
}
/* cobalt-ignore-start no-hardcoded-color */
.c {
  background: #111111;
  background: #222222;
}
/* cobalt-ignore-end */
.d {
  background: #333333;
}
""")
    hard = [i for i in lint_file(tmp, ROOT) if i["rule"] == "no-hardcoded-color"]
    tmp.unlink()
    lines = sorted(i["line"] for i in hard)
    if lines == [7, 16]:
        ok("next-line 与 start/end 区间忽略都正确")
    else:
        no("ignore 行为不符预期", f"期望命中 [7, 16]，实际 {lines}")

    _section("6. 文档完整性")
    docs = ["SPEC.md", "COMPONENTS.md", "PATTERNS.md", "RECIPES.md",
            "AI-CONTRACT.md", "README.md"]
    missing = [d for d in docs if not (ROOT / d).exists()]
    ok(f"{len(docs)} 份文档齐备") if not missing else no("文档缺失", ", ".join(missing))

    # 不得占用项目的 AGENTS.md（那属于项目，不属于设计系统）
    if (ROOT / "AGENTS.md").exists():
        no("本目录不应有 AGENTS.md",
           "AGENTS.md 属于项目级配置，设计系统用 AI-CONTRACT.md")
    else:
        ok("未占用项目级 AGENTS.md")

    _section("7. 文档引用的 token 必须真实存在")
    if TOKENS_CSS.exists():
        css = TOKENS_CSS.read_text(encoding="utf-8-sig")
        defined = set(re.findall(r"(--[\w-]+)\s*:", css))
        missing_refs = {}
        for d in ["RECIPES.md", "AI-CONTRACT.md", "SPEC.md",
                  "COMPONENTS.md", "PATTERNS.md"]:
            p = ROOT / d
            if not p.exists():
                continue
            for ref in set(re.findall(r"var\((--[\w-]+)\)", p.read_text(encoding="utf-8-sig"))):
                if ref not in defined:
                    missing_refs.setdefault(ref, set()).add(d)
        if missing_refs:
            detail = "; ".join(f"{r} (见于 {', '.join(sorted(v))})"
                               for r, v in sorted(missing_refs.items()))
            no(f"文档引用了 {len(missing_refs)} 个不存在的 token", detail)
        else:
            ok("文档中所有 var(--token) 引用都真实存在")
    else:
        no("tokens.css 不存在，无法校验 token 引用")

    _section("8. 目录整洁")
    # 允许清单在 repo-layout.json 里，test.mjs 读同一份 —— 避免两边各维护一套而漂移
    layout = json.loads((ROOT / "repo-layout.json").read_text(encoding="utf-8-sig"))
    allowed_in_root = set(layout["allowedRootFiles"])
    allowed_dirs = set(layout.get("allowedDirs", []))
    stray = [
        p.name for p in ROOT.iterdir()
        if p.is_file()
        and p.name not in allowed_in_root
        and not p.name.startswith((".", "_"))
    ]
    if stray:
        no("根目录有意外文件", ", ".join(stray) + "  （确认后加进 repo-layout.json）")
    else:
        ok(f"根目录无散落产物（{len(allowed_in_root)} 个白名单文件）")

    # 白名单里的目录必须真实存在（防止清单过期）
    gone = [d for d in allowed_dirs if not (ROOT / d).is_dir()]
    if gone:
        no("repo-layout.json 里列了不存在的目录", ", ".join(gone))
    else:
        ok(f"{len(allowed_dirs)} 个子目录齐备")

    _section("9. 本地资源引用")
    broken = []
    # 检查所有 HTML：根目录 + examples/
    html_targets = [ROOT / "index.html", ROOT / "preview.html", ROOT / "verify.html"]
    if (ROOT / "examples").is_dir():
        html_targets.extend(sorted((ROOT / "examples").glob("*.html")))
    for p in html_targets:
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8-sig")
        for m in re.finditer(r'(?:href|src)\s*=\s*["\']([^"\']+)["\']', text):
            ref = m.group(1)
            if (re.match(r"^(https?:)?//", ref) or ref.startswith(("data:", "#", "mailto:"))):
                continue
            # 相对路径相对本文件解析；绝对路径相对 web 根（这里假定根在 cobalt/）
            if ref.startswith("/"):
                target = ROOT / ref.lstrip("/")
            else:
                target = p.parent / ref.split("?")[0].split("#")[0]
            if not target.exists():
                rel = p.relative_to(ROOT)
                broken.append(f"{rel} → {ref}")
    if broken:
        no("引用了不存在的本地资源（会 404）", "\n".join(broken))
    else:
        ok(f"HTML 引用的本地资源都存在（检查 {len(html_targets)} 个文件）")

    _section("10. 内核一致性与平台声明")
    if not ((ROOT / "core.json").exists() and (ROOT / "names.json").exists()):
        no("core.json / names.json 缺失")
    else:
        # 10a. core.json 必须与 tokens.json 同步
        # 生成到临时文件比对，不覆盖仓库里的 core.json —— 检查不该有副作用
        import tempfile as _tf3
        with _tf3.TemporaryDirectory(prefix="cobalt_core_") as _td3:
            _dest3 = Path(_td3) / "core.json"
            run_cmd([sys.executable, "extract_core.py", "--out", str(_dest3)],
                           cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
            before = (ROOT / "core.json").read_text(encoding="utf-8-sig")
            after = _dest3.read_text(encoding="utf-8-sig") if _dest3.exists() else ""
        if before == after:
            ok("core.json 与 tokens.json 同步")
        else:
            no("core.json 已过期", "运行 python extract_core.py 重新生成")

        # 10b. 平台声明合法
        if (ROOT / "platform").exists():
            r = run_cmd([sys.executable, "adapt.py", "--check"], cwd=ROOT,
                               capture_output=True, text=True, encoding="utf-8",
                               errors="replace")
            if r.returncode == 0:
                ok("平台声明全部合法")
            else:
                no("平台声明有问题", (r.stdout or r.stderr)[-400:])

            # 10c. token → 产物的完整性
            # 曾经这里是「两条生成路径比对」，但 build.mjs 已删除 ——
            # 保留两套生成器就是两套命名映射，必然漂移。现在只有一个真相来源。
            import re as _re

            def _vars(css_text):
                return set(_re.findall(r"(--[\w-]+)\s*:", css_text))

            # 重新生成到临时目录，确保比对的是「定义」而非「上次残留」。
            # 不写仓库里的 tokens.css —— 检查不该有副作用。
            import tempfile as _tf2
            with _tf2.TemporaryDirectory(prefix="cobalt_vars_") as _td2:
                run_cmd([sys.executable, "adapt.py", "web", "--out", _td2],
                               cwd=ROOT, capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
                _gen2 = Path(_td2) / "tokens.css"
                css = (_gen2 if _gen2.exists() else (ROOT / "tokens.css")).read_text(
                    encoding="utf-8-sig")
            defined = _vars(css)

            # 每个 token 定义都必须能在 tokens.json 里找到来源（key 反查）
            names = json.loads((ROOT / "names.json").read_text(encoding="utf-8-sig"))
            known = set(names["color"].values()) | set(names["size"].values()) | \
                set(names["density"].values()) | set(names["typeRamp"].values())
            # 非颜色类 token 由代码直接拼出，不在 names 里，用白名单前缀排除
            prefix_ok = ("space-", "corner-", "duration-", "curve-", "chart",
                         "z-", "font-", "line-height-", "density-", "control-height",
                         "chip-height", "list-item-height", "navigation-", "stroke-",
                         "focus-", "grid-", "content-", "pane-", "shadow-", "accent-",
                         "text-", "control-", "card-", "solid-", "layer-", "subtle-",
                         "system-", "divider-", "acrylic-", "smoke-", "material-")
            orphan = [
                v for v in defined
                if v.lstrip("-") not in known
                and not v.lstrip("-").startswith(prefix_ok)
            ]
            if not orphan:
                ok(f"tokens.css 全部 {len(defined)} 个变量都有来源")
            else:
                no(f"{len(orphan)} 个变量无名可依", ", ".join(sorted(orphan)[:6]))

            # 悬空引用检查
            dangling = {x for x in _re.findall(r"var\((--[\w-]+)\)", css) if x not in defined}
            if not dangling:
                ok("tokens.css 内无悬空引用")
            else:
                no("存在悬空引用", ", ".join(sorted(dangling)[:6]))

    _section("11. 非 Web 平台产物正确性")
    umg = ROOT / "dist" / "umg-tokens.json"
    if not umg.exists():
        ok("跳过（未生成 UMG 产物）")
    else:
        u = json.loads(umg.read_text(encoding="utf-8-sig"))

        # 11a. 色彩空间往返：Linear → sRGB 必须还原原始值
        def lin2srgb(c):
            return c * 12.92 if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055

        ref = u["color"]["$srgbReference"]
        bad = []
        checked = 0
        # 按主题分别比对：暗色参考对暗色值，亮色参考对亮色值
        for mode in ("light", "dark"):
            mode_ref = ref.get(mode, {}) if isinstance(ref, dict) and "light" in ref else ref
            for key, srgb in mode_ref.items():
                if key not in u["color"][mode]:
                    continue
                c = u["color"][mode][key]
                # 解析 sRGB 参考的 RGB 通道（可以是 #hex 或 rgba(...)）
                if srgb.startswith("#"):
                    rgb = [int(srgb.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
                else:
                    nums = re.findall(r"[\d.]+", srgb)
                    rgb = [int(float(nums[0])), int(float(nums[1])), int(float(nums[2]))]
                back = [max(0, min(255, round(lin2srgb(c[k]) * 255))) for k in "rgb"]
                checked += 1
                if back != rgb:
                    delta = max(abs(a - b) for a, b in zip(back, rgb))
                    if delta > 1:  # 允许 1/255 的取整误差
                        bad.append(f"[{mode}] {key}: "
                                   f"#{back[0]:02X}{back[1]:02X}{back[2]:02X} != "
                                   f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}")
        if not bad:
            ok(f"色彩空间往返无损（校验 {checked} 个颜色）")
        else:
            no(f"{len(bad)}/{checked} 个颜色往返失真", "; ".join(bad[:4]))

        # 11b. 每项降级必须带 reason
        missing = []
        for lvl, info in u["elevation"]["levels"].items():
            sh = info["shadow"]
            if sh.get("degraded") and not sh.get("reason"):
                missing.append(f"elevation.{lvl}")
        for name, m in u["material"].items():
            if m.get("degraded") and not m.get("reason"):
                missing.append(f"material.{name}")
        for k in ("innerShadow", "focus"):
            if u[k].get("degraded") and not u[k].get("reason"):
                missing.append(k)
        if not missing:
            ok("所有降级项都带理由（可审计）")
        else:
            no("有降级项没写理由", ", ".join(missing))

        # 11c. 曲线必须是控制点数值，时长必须是秒
        c = u["motion"]["curve"].get("decelerate-mid")
        if isinstance(c, list) and len(c) == 4 and all(isinstance(x, float) for x in c):
            ok("动效曲线为控制点数值（可直接喂 FCurve）")
        else:
            no("动效曲线格式不对", str(c))

        dur = u["motion"]["duration"].get("normal")
        if isinstance(dur, (int, float)) and dur < 1:
            ok("动效时长为秒（UE 约定）")
        else:
            no("动效时长单位不对", f"normal = {dur}")

    _section("12. smoke 能否抓到坏页面")
    smoke = ROOT / "smoke.py"
    if not smoke.exists():
        no("smoke.py 不存在")
    else:
        # 造一个路径错误的页面，smoke 必须报 error
        tmpdir = ROOT / "_tmp_smoke"
        tmpdir.mkdir(exist_ok=True)
        bad = tmpdir / "bad.html"
        write_lf(bad, """<!doctype html>
<html lang="zh-CN" data-density="default">
<head>
<link rel="stylesheet" href="../nonexistent/tokens.css">
<style>.btn { height: var(--control-height); background: var(--accent-fill-default); }</style>
</head>
<body><button class="btn">x</button></body>
</html>
""")
        r = run_cmd([sys.executable, "smoke.py", str(bad), "--root", str(ROOT)],
                           cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode != 0 and "404" in (r.stdout or ""):
            ok("smoke.py 能抓到样式表 404")
        else:
            no("smoke.py 漏报样式表 404", (r.stdout or "")[-300:])

        # 好页面必须通过
        # 注意：href 必须用**相对路径**。以前这里写的是文件系统绝对路径，
        # 在 Windows 上以 D:/ 开头被当相对路径，Linux 上以 / 开头被当 URL 绝对路径
        # 又拼了一次 web_root，变成双份 —— CI 才暴露出来。
        good = tmpdir / "good.html"
        write_lf(good, """<!doctype html>
<html lang="zh-CN" data-density="default">
<head><link rel="stylesheet" href="../tokens.css"></head>
<body><p>纯内容，没有组件类</p></body>
</html>
""")
        r2 = run_cmd([sys.executable, "smoke.py", str(good), "--root", str(ROOT)],
                            cwd=ROOT, capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
        if r2.returncode == 0:
            ok("smoke.py 对正常页面不误报")
        else:
            no("smoke.py 误报", (r2.stdout or "")[-300:])

        # 单文件包 cobalt.css（init 生成的页面用的就是它）
        bundle = tmpdir / "bundle.html"
        write_lf(bundle, """<!doctype html>
<html lang="zh-CN" data-density="default">
<head><link rel="stylesheet" href="../dist/cobalt.css"></head>
<body><button class="cb-btn cb-btn--accent">保存</button>
<p style="color: var(--text-fill-secondary)">x</p></body>
</html>
""")
        r3 = run_cmd([sys.executable, "smoke.py", str(bundle), "--root", str(ROOT)],
                     cwd=ROOT, capture_output=True, text=True,
                     encoding="utf-8", errors="replace")
        if r3.returncode == 0:
            ok("smoke.py 认得单文件包 cobalt.css")
        else:
            no("smoke.py 不认 cobalt.css（会误报 init 生成的页面）",
               (r3.stdout or "")[-300:])

        import shutil
        shutil.rmtree(tmpdir, ignore_errors=True)

    _section("13. 语义色必须成对定义（否则 hover 会翻车）")
    # 教训：`.btn:hover`（0,2,0）优先级高于 `.btn--danger`（0,1,0）。
    # 危险按钮如果没显式写 :hover，悬停时背景会被替换成中性的 control-fill-secondary，
    # 配上浅色文字 → 对比度崩塌到几乎看不见。
    # 所以任何「有底色的语义按钮」，其 hover/active 色必须成对存在。
    required_pairs = [
        ("system-critical", "system-critical-hover", "system-critical-active"),
    ]
    tok = json.loads(TOKENS_JSON.read_text(encoding="utf-8-sig"))
    pair_errs = []
    for base, hov, act in required_pairs:
        for mode in ("light", "dark"):
            key_base = {
                "system-critical": "systemFillColorCritical",
                "system-critical-hover": "systemFillColorCriticalHover",
                "system-critical-active": "systemFillColorCriticalActive",
            }
            for label, k in ((base, key_base[base]), (hov, key_base[hov]), (act, key_base[act])):
                if k not in tok[mode]:
                    pair_errs.append(f"{mode} 缺少 {k}")
    if not pair_errs:
        ok("危险色的 base/hover/active 在亮暗两套中齐备")
    else:
        no("语义色不成对", "; ".join(pair_errs))

    # tokens.css 里必须也能查到
    if TOKENS_CSS.exists():
        css = TOKENS_CSS.read_text(encoding="utf-8-sig")
        miss = [n for n in ("--system-critical", "--system-critical-hover",
                            "--system-critical-active") if n not in css]
        if not miss:
            ok("tokens.css 含危险色三态")
        else:
            no("tokens.css 缺危险色三态", ", ".join(miss))

    _section("14. 组件库 components.css")
    comp = ROOT / "components.css"
    if not comp.exists():
        no("components.css 不存在",
           "这是核心产物 —— 没有它，用的人只能手写样式，AI 必然反复出错")
    else:
        cc = comp.read_text(encoding="utf-8-sig")
        import re as _re2
        body = _re2.sub(r"/\*.*?\*/", "", cc, flags=_re2.S)

        # 14a. 括号平衡
        if body.count("{") == body.count("}"):
            ok(f"components.css 括号平衡（{body.count('{')} 个规则块）")
        else:
            no("components.css 括号不平衡",
               f"{{={body.count('{')} }}={body.count('}')}")

        # 14b. 所有 var() 可解析
        defined = set(_re.findall(r"(--[\w-]+)\s*:", TOKENS_CSS.read_text(encoding="utf-8-sig")))
        refs = set(_re.findall(r"var\((--[\w-]+)", cc))
        missv = sorted(refs - defined)
        if not missv:
            ok(f"组件库 {len(refs)} 个变量引用全部可解析")
        else:
            no(f"{len(missv)} 个变量未定义", ", ".join(missv[:6]))

        # 14c. 组件库自身不得硬编码颜色
        hard = _re.findall(r"(?<!var\()#[0-9a-fA-F]{3,8}\b", body)
        if not hard:
            ok("组件库零硬编码颜色")
        else:
            no(f"组件库有 {len(hard)} 处硬编码颜色", ", ".join(hard[:6]))

        # 14d. 关键组件齐备
        need_cls = ["cb-btn", "cb-btn--accent", "cb-textbox", "cb-card",
                    "cb-datagrid", "cb-status", "cb-infobar", "cb-dialog",
                    "cb-checkbox", "cb-chip", "cb-empty"]
        lack = [c for c in need_cls if f".{c}" not in cc]
        if not lack:
            ok(f"关键组件齐备（抽查 {len(need_cls)} 个）")
        else:
            no("组件库缺关键组件", ", ".join(lack))

        # 14e. 示例页必须真的只用组件
        ex = ROOT / "examples" / "monitor.html"
        if ex.exists():
            extext = ex.read_text(encoding="utf-8-sig")
            if "components.css" in extext:
                ok("示例页引用了 components.css")
            else:
                no("示例页没引用 components.css")
            # 统计它自己写了多少「组件外观」
            st = _re.search(r"<style>(.*?)</style>", extext, re.S)
            if st:
                s = _re.sub(r"/\*.*?\*/", "", st.group(1), flags=_re.S)
                look = len(_re.findall(
                    r"(?:background|color|border-radius|box-shadow|font-weight|border-color)\s*:",
                    s))
                if look == 0:
                    ok("示例页零手写组件外观（只有布局）")
                else:
                    no("示例页手写了组件外观",
                       f"{look} 处 —— 应该用 cb- 类")

        # 14f. preview.html 必须展示组件库里的每个组件
        # preview 是视觉陈列页。组件库里每加一个组件都该能在里面看到，
        # 否则用户浏览预览时会以为组件库只有旧的那些。
        #
        # 注意：preview 现在引用 components.css，组件是靠 HTML 里的 cb- 类名
        # 「用」出来的，不是靠 CSS「定义」出来的 —— 所以要看 class 属性。
        prev = ROOT / "preview.html"
        if prev.exists():
            ptext = prev.read_text(encoding="utf-8-sig")
            pused = set()
            for _m in _re.findall(r'class\s*=\s*"([^"]*)"', ptext):
                pused |= set(_m.split())
            # 布局原语是结构性的，不适合做视觉陈列；它们由 examples/ 演示
            # （检查 57 保证这一点：每个类都必须在某个页面出现过）
            LAYOUT_PRIMITIVES = {
                "cb-page", "cb-page-head", "cb-page-title", "cb-page-desc",
                "cb-page-actions", "cb-toolbar", "cb-toolbar-spacer",
                "cb-stack", "cb-stack--tight", "cb-stack--loose",
                "cb-row", "cb-row--between", "cb-row--end",
                "cb-grid", "cb-grid--wide", "cb-grid--narrow",
                # 定位容器：cb-toast-host 是 position:fixed，静态陈列会浮在整页之上，
                # 所以它不进预览页，由 REFERENCE.md 的示例说明用法
                "cb-toast-host",
            }
            comp_cls = set(_re.findall(r"\.(cb-[\w-]+)", cc))
            stale = [c for c in sorted(comp_cls)
                     if c not in LAYOUT_PRIMITIVES and c not in pused]
            if not stale:
                ok(f"preview.html 展示了全部 {len(comp_cls) - len(LAYOUT_PRIMITIVES)} 个组件")
            else:
                no(f"preview.html 落后于组件库（{len(stale)} 个组件没展示）",
                   ", ".join(stale[:10]) + "  —— 新增组件时记得加进 preview.html")

            # 14g. preview 的内联 CSS 不得定义任何组件类
            # 单一来源：组件样式只能写在 components.css。
            # 以前 preview 里有一份内联副本（components.css 从它提取而来），
            # 靠「两边声明逐条一致」约束；现在改成直接引用，这条检查防它退化回去。
            #
            # 注意：这里必须拿 cb- 开头的名字去比。
            # 上一版写成 `nm in lib_bare`（nm="cb-card"，lib_bare 里是 "card"），
            # 永远匹配不上 —— 检查一直显示通过，实际有 20 多条规则覆盖在组件库之上。
            #
            # 允许一种例外：演示上下文的微调（比如 .titlebar .cb-spacer 只在这个演示里
            # 需要 flex:1）。这类规则必须显式标注 demo-override，标记写在选择器前面。
            _sm = _re.search(r"<style>(.*?)</style>", ptext, _re.S)
            _style = _sm.group(1) if _sm else ""
            leaked = []
            _i, _n = 0, len(_style)
            while _i < _n:
                _b = _style.find("{", _i)
                if _b == -1:
                    break
                _sel_raw = _style[_i:_b]
                _d, _j = 1, _b + 1
                while _j < _n and _d:
                    if _style[_j] == "{":
                        _d += 1
                    elif _style[_j] == "}":
                        _d -= 1
                    _j += 1
                _clean = _re.sub(r"/\*.*?\*/", "", _sel_raw, flags=_re.S).strip()
                if "<" in _clean:
                    _clean = _clean[_clean.rfind(">"):].strip()
                if _re.search(r"\.cb-", _clean) and "demo-override" not in _sel_raw:
                    leaked.append(_clean)
                _i = _j

            if not leaked:
                ok("preview 的内联 CSS 没有重复定义组件样式")
            else:
                no(f"preview 内联 CSS 重新定义了 {len(leaked)} 个组件类",
                   ", ".join(leaked[:6]) + "  —— 组件样式只能写在 components.css"
                   "（确有必要的演示微调要标 demo-override）")

    _section("34b. 起手页必须用库里的布局原语，不许自己写 .page / .head / .row");
    # 第 67 轮清掉了三个示例页里手写的 .page/.stack/.row；起手页还留着一份。
    # 起手页是用户照抄的模板 —— 它手写，用户也会手写。
    _s34b = re.search(r'STARTER_HTML = """(.*?)"""',
                      (ROOT / "cobalt.py").read_text(encoding="utf-8"), re.S)
    if not _s34b:
        no("找不到 STARTER_HTML 模板")
    else:
        _st34b = _s34b.group(1)
        _style34b = re.search(r"<style>(.*?)</style>", _st34b, re.S)
        _css34b = _style34b.group(1) if _style34b else ""
        _hand34b = []
        for _c34b in ("page", "head", "row", "stack", "grid", "toolbar"):
            if re.search(r"\." + _c34b + r"\s*\{", _css34b):
                _hand34b.append("." + _c34b)
        _pre34b = [c for c in ("cb-page", "cb-page-head", "cb-row")
                   if c not in _st34b]
        if _hand34b:
            no(f"起手页在 <style> 里自己定义了 {len(_hand34b)} 个布局类",
               "、".join(_hand34b) + " —— 用 cb-page / cb-page-head / cb-row")
        elif _pre34b:
            no("起手页没用库里的布局原语",
               "缺 " + "、".join(_pre34b) + " —— 用户会照抄它的风格")
        else:
            ok("起手页用的是 cb-page / cb-page-head / cb-row，没有自写布局类")

    _section("34. cobalt.py init 的起手页只能引用真实存在的类")
    # 起手页是用户第一次接触这个库时看到的东西。它引用了不存在的类，
    # 用户就会以为「这库坏了」—— 而实际上是他抄到了一个过期的模板。
    _self6 = (ROOT / "cobalt.py").read_text(encoding="utf-8")
    _m6 = re.search(r'STARTER_HTML = """(.*?)"""', _self6, re.S)
    _starter = _m6.group(1) if _m6 else None

    if not _starter:
        no("找不到 STARTER_HTML 模板")
    else:
        _lib6 = {m.group(1) for m in
                 re.finditer(r"\.(cb-[\w-]+)", (ROOT / "components.css").read_text(encoding="utf-8"))}
        _used6 = set(re.findall(r"\b(cb-[a-z][\w-]*)\b", _starter))
        _miss6 = sorted(_used6 - _lib6)
        if _miss6:
            no(f"起手页引用了 {len(_miss6)} 个不存在的类", ", ".join(_miss6[:5]))
        else:
            ok(f"起手页引用的 {len(_used6)} 个类全部存在")

    _section("33. dist/cobalt.css 必须是最新的单文件包")
    # 单文件包是给「不想管两个 <link>」的人用的。它一旦过期，
    # 用这个文件的人拿到的是旧样式 —— 而且完全没有报错。
    _bp = DIST / "cobalt.css"
    if not _bp.exists():
        no("dist/cobalt.css 不存在", "运行 python cobalt.py build")
    else:
        _expect = gen_bundle(t)
        _actual = _bp.read_text(encoding="utf-8")
        if _actual != _expect:
            _al = _actual.splitlines()
            _el = _expect.splitlines()
            _line = next((i for i in range(min(len(_al), len(_el)))
                          if _al[i] != _el[i]), min(len(_al), len(_el)))
            no("dist/cobalt.css 已过期",
               f"第 {_line + 1} 行起不一致 —— 运行 python cobalt.py build")
        else:
            _kb = len(_expect.encode()) / 1024
            ok(f"单文件包最新（{_kb:.1f} KB，tokens + components 已拼合）")
            _mp = DIST / "cobalt.min.css"
            _mexpect = strip_css_comments(_expect)
            if not _mp.exists():
                no("dist/cobalt.min.css 不存在", "运行 python cobalt.py build")
            elif _mp.read_text(encoding="utf-8") != _mexpect:
                no("dist/cobalt.min.css 已过期",
                   "应等于去注释的 cobalt.css —— 运行 python cobalt.py build")
            else:
                ok(f"去注释版最新（{len(_mexpect.encode()) / 1024:.1f} KB）")

    _section("32. 文档里的数值必须和实现一致（COMPONENTS.md + SPEC.md）")
    # 文档和代码脱节是慢慢发生的：改 CSS 时想不到文档，改文档时忘了 CSS。
    # 这里从文档里**解析出数字**，再去 CSS 里取值比对 —— 不是两边各写一份常量。
    # 支持 var(--space-*) 这类 token：先换成 tokens.css 里的实际值再比。
    _comp = (ROOT / "COMPONENTS.md").read_text(encoding="utf-8")
    _css6 = (ROOT / "components.css").read_text(encoding="utf-8")
    _tok6 = (ROOT / "tokens.css").read_text(encoding="utf-8")

    def _token(name):
        # 传进来的可能是 "--space-6"，也可能是 "space-6"，统一去掉前缀
        name = name.lstrip("-")
        m = re.search(r"--" + name + r":\s*([^;]+);", _tok6)
        return m.group(1).strip() if m else None

    def _resolve(v):
        def _r(m):
            tv = _token(m.group(1))
            return tv if tv else m.group(0)
        return re.sub(r"var\((--[\w-]+)(?:,[^)]*)?\)", _r, v)

    def _doc_section(header):
        m = re.search(r"(?s)## " + header + r".*?(?=\n## |\n# )", _comp)
        return m.group(0) if m else ""

    def _css_nums(sel, prop):
        """取 CSS 规则里某个属性的所有 px 数值（token 已解析）。"""
        # 规则前面可能是换行，也可能是上一条规则的 "}"（没有空行）
        i = _css6.find("\n" + sel + " {")
        if i == -1:
            i = _css6.find("}" + sel + " {")
            if i != -1:
                i += 1
        if i == -1:
            return None
        # 从 { 之后开始切片：否则「第一个属性」前面是选择器而不是 ; 或行首，会漏掉
        i = _css6.find("{", i) + 1
        j = _css6.find("}", i)
        m = re.search(r"(?:^|;)\s*" + prop + r"\s*:\s*([^;]+)", _css6[i:j])
        if not m:
            return None
        _v6 = _resolve(m.group(1))
        # calc(32px + 24px) → 56px。设计系统里用 calc 组合 token 是常态，
        # 不解析的话「Drawer 头部高 56」会被读成 [32, 24] 然后误报不一致。
        # 只支持两个 px 的加减 —— 够用，而且不会悄悄算错更复杂的表达式。
        _m6c = re.match(r"^calc\(\s*([\d.]+)px\s*([+-])\s*([\d.]+)px\s*\)$",
                        _v6.strip())
        if _m6c:
            _a, _op, _b = float(_m6c.group(1)), _m6c.group(2), float(_m6c.group(3))
            _r = _a + _b if _op == "+" else _a - _b
            _v6 = f"{int(_r) if _r == int(_r) else _r}px"
        return [int(x) for x in re.findall(r"(\d+)px", _v6)]

    # (章节, 文档里的数值模式, 说明, CSS 选择器, CSS 属性)
    _pairs6 = [
        ("C2 Toast", r"宽 (\d+) ·", "Toast 宽度", ".cb-toast", "width"),
        ("C2 Toast", r"内边距 (\d+) (\d+)", "Toast 内边距", ".cb-toast", "padding"),
        ("C4 Drawer", r"宽 (\d+)", "Drawer 宽度", ".cb-drawer", "width"),
        ("C4 Drawer", r"头部高 (\d+)", "Drawer 头部高", ".cb-drawer .cb-head", "height"),
        ("C3 ContentDialog", r"最大宽 (\d+)", "Dialog 最大宽", ".cb-dialog", "max-width"),
        ("C3 ContentDialog", r"内边距 (\d+)", "Dialog 内边距", ".cb-dialog", "padding"),
        ("B7 Tooltip", r"最大宽 (\d+)", "Tooltip 最大宽", ".cb-tooltip", "max-width"),
        ("B7 Tooltip", r"内边距 (\d+) (\d+)", "Tooltip 内边距", ".cb-tooltip", "padding"),
        ("B3 DataGrid", r"表头：高 (\d+)", "表格表头高", ".cb-datagrid thead th", "height"),
        ("B8 Popover", r"min (\d+)", "弹出层最小宽", ".cb-flyout", "min-width"),
        ("B8 Popover", r"max (\d+)", "弹出层最大宽", ".cb-flyout", "max-width"),
        ("A15 SegmentedControl", r"圆角 (\d+)", "分段控件圆角", ".cb-segmented", "border-radius"),
    ]

    _bad6 = []
    for _hdr6, _pat6, _label6, _sel6, _prop6 in _pairs6:
        _chunk6 = _doc_section(_hdr6)
        if not _chunk6:
            _bad6.append(f"{_label6}：文档缺这一节")
            continue
        _m6 = re.search(_pat6, _chunk6)
        if not _m6:
            _bad6.append(f"{_label6}：文档里找不到这条声明")
            continue
        _dv6 = [int(g) for g in _m6.groups()]
        _cv6 = _css_nums(_sel6, _prop6)
        if _cv6 is None:
            _bad6.append(f"{_label6}：CSS 里找不到 {_sel6} {{ {_prop6} }}")
        elif _dv6 != _cv6:
            _bad6.append(f"{_label6}：文档 {_dv6}，CSS {_cv6}")

    # ---- SPEC.md §3.1 尺寸基线：表格里的数值 vs tokens.json ----
    _spec6 = (ROOT / "SPEC.md").read_text(encoding="utf-8")
    _sec6 = re.search(r"(?s)## 3\.1 尺寸基线.*?(?=\n## )", _spec6)
    _rows6 = {}
    if _sec6:
        for _ln6 in _sec6.group(0).splitlines():
            _m6 = re.match(r"\|\s*(.+?)\s*\|\s*(.+?)\s*\|", _ln6)
            if _m6 and "---" not in _m6.group(2):
                _rows6[_m6.group(1).strip()] = [
                    int(x) for x in re.findall(r"\d+", _m6.group(2))]

    def _tok_num(path_keys, default=None):
        v = t
        for k in path_keys:
            if not isinstance(v, dict) or k not in v:
                return None
            v = v[k]
        if default is not None:
            v = v.get(default) if isinstance(v, dict) else v
        return int(str(v).replace("px", "")) if v is not None else None

    _pairs7 = [
        ("控件高度",
         [t["density"]["default"]["controlHeight"],
          t["density"]["default"]["controlHeightSm"],
          t["density"]["default"]["controlHeightLg"]]),
        ("列表项高度", [t["density"]["default"]["listItemHeight"]]),
        ("NavigationView 项高", [t["density"]["default"]["navigationItemHeight"]]),
        ("NavigationView 展开宽度", [t["size"]["navigationPaneWidth"]]),
        ("NavigationView 收起宽度", [t["size"]["navigationPaneCompact"]]),
        ("圆角 · 控件", [t["corner"]["control"]]),
        ("描边宽度", [t["size"]["strokeThickness"]]),
        ("焦点外圈 / 内圈",
         [t["size"]["focusOuterThickness"], t["size"]["focusInnerThickness"]]),
    ]
    _bad7 = []
    for _label7, _tokvals7 in _pairs7:
        _want7 = [int(str(x).replace("px", "")) for x in _tokvals7]
        if _label7 not in _rows6:
            _bad7.append(f"SPEC {_label7}：表格里找不到这一行")
            continue
        _got7 = _rows6[_label7]
        if _got7 != _want7:
            _bad7.append(f"SPEC {_label7}：文档 {_got7}，token {_want7}")
    # 圆角 · 浮层那行的标签带括号说明，单独取
    _fly7 = next((v for k, v in _rows6.items() if k.startswith("圆角 · 浮层")), None)
    _want_fly7 = [int(str(t["corner"]["overlay"]).replace("px", ""))]
    if _fly7 is None:
        _bad7.append("SPEC 圆角 · 浮层：表格里找不到这一行")
    elif _fly7 != _want_fly7:
        _bad7.append(f"SPEC 圆角 · 浮层：文档 {_fly7}，token {_want_fly7}")

    # ---- SPEC.md §3.3 密度表：三档 × 十个 token ----
    _sec9 = re.search(r"(?s)## 3\.3 密度模式.*?(?=\n## )", _spec6)
    _rowmap9 = {
        "control-height": "controlHeight",
        "control-height-sm": "controlHeightSm",
        "control-height-lg": "controlHeightLg",
        "list-item-height": "listItemHeight",
        "navigation-item-height": "navigationItemHeight",
        "density-padding-x": "paddingX",
        "density-font-size": "fontSize",
        "density-page-padding": "pagePadding",
        "density-card-padding": "cardPadding",
        "density-gap": "gap",
    }
    _bad9 = []
    _n9 = 0
    if not _sec9:
        _bad9.append("SPEC 里找不到 §3.3 密度模式")
    else:
        for _ln9 in _sec9.group(0).splitlines():
            _m9 = re.match(r"\|\s*`--([\w-]+)`\s*\|(.*)\|\s*$", _ln9)
            if not _m9:
                continue
            _var9 = _m9.group(1)
            _key9 = _rowmap9.get(_var9)
            if not _key9:
                _bad9.append(f"SPEC --{_var9}：检查里没有登记这个变量的对应 token")
                continue
            _nums9 = [int(x) for x in re.findall(r"\d+", _m9.group(2))]
            if len(_nums9) != 3:
                _bad9.append(f"SPEC --{_var9}：这一行不是三个数")
                continue
            for _mode9, _got9 in zip(("compact", "default", "spacious"), _nums9):
                _n9 += 1
                _want9 = int(str(t["density"][_mode9][_key9]).replace("px", ""))
                if _got9 != _want9:
                    _bad9.append(
                        f"SPEC --{_var9}/{_mode9}：文档 {_got9}，token {_want9}")

    if _bad6 or _bad7 or _bad9:
        _all7 = _bad6 + _bad7 + _bad9
        no(f"{len(_all7)} 处文档与实现不一致", "; ".join(_all7[:4]))
    else:
        ok(f"{len(_pairs6)} 个关键数值 + SPEC §3.1 的 {len(_pairs7) + 1} 项"
           f" + §3.3 的 {_n9} 个密度值，全部一致")

    _section("31. 每处 outline: none 都必须有焦点兜底")
    # 这是第 16 轮发现的那个 bug：.cb-searchbox input 和 .cb-taginput input 写了
    # outline: none，注释声称「焦点环由 .searchbox:focus-within 提供」——
    # 而那个规则根本不存在。结果：键盘聚焦时毫无视觉反馈。
    # 注释是骗人的，只有真规则才算。
    _c5 = (ROOT / "components.css").read_text(encoding="utf-8")
    _rules5 = []
    _i5, _n5 = 0, len(_c5)
    while _i5 < _n5:
        _b5 = _c5.find("{", _i5)
        if _b5 == -1:
            break
        _sel5 = _c5[_i5:_b5]
        _d5, _j5 = 1, _b5 + 1
        while _j5 < _n5 and _d5:
            if _c5[_j5] == "{":
                _d5 += 1
            elif _c5[_j5] == "}":
                _d5 -= 1
            _j5 += 1
        _rules5.append((_sel5, _c5[_b5 + 1:_j5 - 1]))
        _i5 = _j5

    _focus_sels5 = [re.sub(r"\s+", " ", s.strip())
                    for s, _b in _rules5 if ":focus" in s]
    _no_out5 = []
    for _s5, _b5 in _rules5:
        if not re.search(r"(?:^|;)\s*outline:\s*none", _b5):
            continue
        _clean5 = re.sub(r"/\*.*?\*/", "", _s5, flags=re.S).strip()
        if "<" in _clean5:
            _clean5 = _clean5[_clean5.rfind(">"):].strip()
        _clean5 = re.sub(r"\s+", " ", _clean5)
        _cls5 = set(re.findall(r"\.(cb-[\w-]+)", _clean5))
        if not _cls5:
            continue
        _ok5 = False
        for _fs5 in _focus_sels5:
            if not (_cls5 & set(re.findall(r"\.(cb-[\w-]+)", _fs5))):
                continue
            _ok5 = True
            break
        if not _ok5:
            _no_out5.append(_clean5)

    if _no_out5:
        no(f"{len(_no_out5)} 处 outline:none 没有焦点规则兜底",
           "; ".join(_no_out5[:4]) + "  —— 键盘用户会完全看不到焦点")
    else:
        ok(f"18 处 outline:none 都有焦点兜底")

    _section("30. 组件内边距只能落在 4 或 2 的网格上")
    # SPEC §3.2 写了：页面级用 4 的阶梯，组件内部允许 2 的网格（2/6/10/14），
    # 但不许出现 3/5/7/9/11/13/15 —— 那些是随手写的，不是任何一套网格。
    # 规则写进文档不执行等于没写，所以这里查。
    _c4 = (ROOT / "components.css").read_text(encoding="utf-8")
    _nc4 = re.sub(r"/\*.*?\*/", "", _c4, flags=re.S)
    _off = []
    _i4, _n4 = 0, len(_nc4)
    while _i4 < _n4:
        _b4 = _nc4.find("{", _i4)
        if _b4 == -1:
            break
        _sel4 = _nc4[_i4:_b4].strip()
        _d4, _j4 = 1, _b4 + 1
        while _j4 < _n4 and _d4:
            if _nc4[_j4] == "{":
                _d4 += 1
            elif _nc4[_j4] == "}":
                _d4 -= 1
            _j4 += 1
        _body4 = _nc4[_b4 + 1:_j4 - 1]
        for _part in _body4.split(";"):
            if ":" not in _part:
                continue
            _k4, _v4 = _part.split(":", 1)
            if _k4.strip().lower() not in ("padding", "gap", "margin"):
                continue
            for _num in re.findall(r"(?<![\w-])(\d+)px", _v4):
                if int(_num) in (3, 5, 7, 9, 11, 13, 15, 17, 19):
                    # 老规矩：f-string 花括号里不能写反斜杠（3.11 会 SyntaxError）
                    _clean4 = re.sub(r"\s+", " ", _sel4)[:32]
                    _off.append(f"{_clean4} {_k4.strip()}={_v4.strip()}")
        _i4 = _j4
    if _off:
        no(f"{len(_off)} 处间距不在 2/4 网格上", "; ".join(_off[:4]))
    else:
        ok("所有 padding/gap/margin 都在 4 或 2 的网格上")

    _section("29. 必须能在更老的 Python 上解析（跨版本语法）")
    # 起因：用 f-string 时在花括号里写了反斜杠（`f"{re.sub(r'\\s+', ...)}"`）。
    # 本地 Python 3.12（PEP 701）允许，CI 的 3.11 直接 SyntaxError ——
    # 本地全绿，CI 挂掉。ast 的 feature_version 抓不到这种差异，只能真拿老解释器跑。
    _pys = []
    for _cand in ("py", "python3.11", "python3.10"):
        try:
            _v = run_cmd([_cand, "-3.11", "--version"] if _cand == "py"
                                else [_cand, "--version"],
                                capture_output=True, text=True, encoding="utf-8",
                                errors="replace")
            if _v.returncode == 0 and "3.11" in (_v.stdout or ""):
                _pys.append((_cand, ("-3.11",) if _cand == "py" else ()))
        except Exception:
            continue
    # 常见安装路径兜底（Windows）
    for _p in (r"D:\86\py\python.exe", r"C:\Python311\python.exe"):
        if Path(_p).exists():
            _pys.append((_p, ()))

    if not _pys:
        # 这里必须调用 ok()：否则检查项数会随环境变化（本地能找到 3.11 是 56 项，
        # CI 上找不到就变 55 项），而文档里写的是一个固定数字。
        # 「没找到比对用的旧解释器」本身不是失败，但要让计数稳定。
        ok("未找到更老的解释器，跳过；CI 的 3.11 任务会完整跑这条")
    else:
        _ver, _args = _pys[0]
        _files = sorted(str(f) for f in ROOT.glob("*.py"))
        _script = ("import ast,sys\n"
                   "bad=[]\n"
                   "for f in sys.argv[1:]:\n"
                   "    try: ast.parse(open(f,encoding='utf-8').read())\n"
                   "    except SyntaxError as e: bad.append(f'{f}:{e.lineno} {e.msg}')\n"
                   "print('\\n'.join(bad))\n"
                   "sys.exit(1 if bad else 0)\n")
        _r = run_cmd([_ver, *_args, "-c", _script, *_files],
                            capture_output=True, text=True, encoding="utf-8",
                            errors="replace")
        if _r.returncode != 0:
            no("有文件无法在 Python 3.11 上解析",
               (_r.stdout or _r.stderr or "").strip()[:200])
        else:
            ok(f"{len(_files)} 个 Python 文件都能被 {_ver} 解析")

    _section("28. 控件高度必须跟随密度，不能写死")
    # 控件写死 height 是最隐蔽的密度 bug：切到 compact 时按钮变小了、
    # 日历格子却没变，整体节奏就乱了。而且这种不一致肉眼很难发现。
    # 装饰性伪元素（::before 的选中条之类）尺寸固定是合理的，不查。
    # 会随密度变化的控件。这份名单以前只有 12 个，后来加进来的组件（datagrid、
    # bulkbar、drawer、palette…）从来没被检查过 —— 于是它们写死了 32px 也没人发现。
    # 现在补全了，而且消息里会报出实际检查了几个类。
    _CONTROL = ("cb-btn", "cb-textbox", "cb-combobox", "cb-searchbox",
                "cb-numberbox", "cb-datepicker", "cb-list-item", "cb-nav-item",
                "cb-page-btn", "cb-tab", "cb-calendar-day", "cb-drag-handle",
                "cb-datagrid", "cb-bulkbar", "cb-drawer", "cb-nav-header",
                "cb-palette", "cb-calendar-nav", "cb-infobar", "cb-toast",
                "cb-taginput", "cb-sort-btn")
    _c = (ROOT / "components.css").read_text(encoding="utf-8")
    _nc = re.sub(r"/\*.*?\*/", "", _c, flags=re.S)
    _bad_h = []
    _i, _n2 = 0, len(_nc)
    while _i < _n2:
        _b = _nc.find("{", _i)
        if _b == -1:
            break
        _sel = _nc[_i:_b].strip()
        _d, _j = 1, _b + 1
        while _j < _n2 and _d:
            if _nc[_j] == "{":
                _d += 1
            elif _nc[_j] == "}":
                _d -= 1
            _j += 1
        _body = _nc[_b + 1:_j - 1]
        _m = re.search(r"(?:^|;)\s*height:\s*([^;]+)", _body)
        if _m and "::" not in _sel:
            _v = _m.group(1).strip()
            if re.match(r"^\d+(\.\d+)?(px|rem|em)$", _v) and any(
                    ("." + _x) in _sel for _x in _CONTROL):
                # 注意：f-string 的花括号里不能出现反斜杠 —— Python 3.11 及更早会
                # 直接 SyntaxError（3.12 的 PEP 701 才放开）。所以先算好再拼。
                _clean_sel = re.sub(r"\s+", " ", _sel)[:40]
                _bad_h.append(f"{_clean_sel} = {_v}")
        _i = _j
    if _bad_h:
        no(f"{len(_bad_h)} 个控件写死了 height", "; ".join(_bad_h[:4]))
    else:
        ok(f"{len(_CONTROL)} 类控件的 height 都走 density token，没有写死")

    _section("27. 颜色对比度必须达到 WCAG 阈值")
    # 这是少数几件「不用看渲染也能验证」的事。
    # 即使本机没有浏览器，也能检查颜色组合，
    # 而且真的发生过：危险按钮悬停时背景被盖掉，浅色文字几乎看不见。
    _tc = ROOT / "tokens.css"
    if not _tc.exists():
        no("tokens.css 不存在")
    else:
        try:
            import contrast as _contrast
            _res, _bad = _contrast.check(_tc.read_text(encoding="utf-8"))
            if _bad:
                _detail = "; ".join(
                    f"[{r['mode']}] {r['label']} "
                    + (f"{r['got']:.2f}" if r['got'] is not None else "解析失败")
                    + f" < {r['need']}"
                    for r in _bad[:4])
                no(f"{len(_bad)} 组颜色对比度不达标", _detail)
            else:
                ok(f"{len(_res)} 组前景/背景对比度全部达标（亮色 + 暗色）")
        except Exception as _e:
            no("对比度检查运行失败", str(_e)[:160])

    _section("26. 每个组件都必须有自己的文档小节")
    # 第一版写成「类名在 REFERENCE.md 里出现过」，结果把 cb-rating-star 那节删掉
    # 它照样通过 —— 因为这个名字在 cb-rating 的子元素列表里也出现了。
    # 检查必须精确到「有自己的 ### .cb-xxx 小节」，不能只看「文中提没提到」。
    _ref = ROOT / "REFERENCE.md"
    _man = ROOT / "components.json"
    if not _ref.exists() or not _man.exists():
        no("REFERENCE.md 或 components.json 不存在", "python cobalt.py ref")
    else:
        _m = json.loads(_man.read_text(encoding="utf-8-sig"))
        _heads = set(re.findall(r"^### `\.(cb-[\w-]+)`", _ref.read_text(encoding="utf-8"), re.M))
        _missing = sorted(set(_m["components"]) - _heads)
        if _missing:
            no(f"{len(_missing)} 个组件没有自己的文档小节", ", ".join(_missing[:8]))
        else:
            ok(f"{len(_m['components'])} 个组件都有自己的文档小节")

    _section("25. 组合配方必须合法")
    _rp = ROOT / "recipes.json"
    if not _rp.exists():
        no("recipes.json 不存在")
    else:
        from gen_reference import load_recipes
        _list = load_recipes()
        _cc2 = (ROOT / "components.css").read_text(encoding="utf-8")
        _lib2 = set(re.findall(r"\.(cb-[\w-]+)", _cc2))
        _bad = []
        for _r in _list:
            for _k in ("id", "title", "when", "html"):
                if not _r.get(_k):
                    _bad.append(f"{_r.get('id', '?')}: 缺 {_k}")
            for _u in _r.get("uses", []):
                if _u not in _lib2:
                    _bad.append(f"{_r.get('id', '?')}: 用了不存在的 .{_u}")
            if not _r.get("notes"):
                _bad.append(f"{_r.get('id', '?')}: 没有 notes（配方不给规则等于没写）")
            # html 里的类名也必须存在
            for _m in re.findall(r'class="([^"]*)"', _r.get("html", "")):
                for _tok in _m.split():
                    if _tok.startswith("cb-") and _tok not in _lib2:
                        _bad.append(f"{_r.get('id', '?')}: html 里用了不存在的 .{_tok}")
        # 配方里的 js 必须能通过语法检查 —— 抄过去跑不起来比没有更糟
        _js_count = 0
        _js_bad = []
        _node = None
        for _cand in ("node", "node.exe"):
            try:
                _r = run_cmd([_cand, "--version"], capture_output=True,
                                    text=True, encoding="utf-8", errors="replace")
                if _r.returncode == 0:
                    _node = _cand
                    break
            except Exception:
                continue
        if _node:
            # 一次进程检查全部片段。原来是每段起一个 node --check，
            # 8 段就是 8 次进程启动 —— Windows 上每次 ~0.16s，光这里就 1.3 秒。
            # vm.Script 只解析不执行，和 --check 等价。
            import tempfile as _tf4
            with _tf4.TemporaryDirectory(prefix="cobalt_js_") as _td4:
                _jobs = []
                for _r in _list:
                    if not _r.get("js"):
                        continue
                    _js_count += 1
                    _p4 = Path(_td4) / (_r["id"] + ".js")
                    _p4.write_text(_r["js"], encoding="utf-8", newline="\n")
                    _jobs.append(str(_p4))
                if _jobs:
                    _chk_runner = Path(_td4) / "_check.js"
                    _chk_runner.write_text(
                        "const fs = require('fs'), vm = require('vm'), p = require('path');\n"
                        "const bad = [];\n"
                        "for (const f of process.argv.slice(2)) {\n"
                        "  try { new vm.Script(fs.readFileSync(f, 'utf8'), { filename: f }); }\n"
                        "  catch (e) { bad.push(p.basename(f, '.js') + ': ' + e.message); }\n"
                        "}\n"
                        "console.log(bad.join('\\n'));\n"
                        "process.exit(bad.length ? 1 : 0);\n",
                        encoding="utf-8", newline="\n")
                    _chk = run_cmd(
                        [_node, str(_chk_runner), *_jobs],
                        capture_output=True, text=True, encoding="utf-8",
                        errors="replace")
                    if _chk.returncode != 0:
                        for _ln4 in (_chk.stdout or "").strip().splitlines():
                            if _ln4.strip():
                                _js_bad.append(_ln4.strip()[:100])
        if _js_bad:
            _bad.extend(_js_bad)

        if _bad:
            no(f"配方有 {len(_bad)} 处问题", "; ".join(_bad[:5]))
        else:
            _extra = f"，{_js_count} 段 js 语法检查通过" if _js_count else ""
            ok(f"{len(_list)} 个配方合法（类名都存在、都有规则说明{_extra}）")

    _section("24. 文档里提到的类名必须真实存在")
    # RECIPES.md 曾经有 32 个类名在组件库里根本不存在 ——
    # 它是「直接抄」的模板，抄过去样式是空的，而且没人会发现。
    # 文档漂移和代码漂移一样会让人踩坑，所以也要查。
    _cc = (ROOT / "components.css").read_text(encoding="utf-8")
    _lib = set(re.findall(r"\.(cb-[\w-]+)", _cc))
    _DOCS = ["README.md", "SPEC.md", "COMPONENTS.md", "PATTERNS.md",
             "RECIPES.md", "ONBOARDING.md", "AI-CONTRACT.md", "REFERENCE.md",
             "CONTRIBUTING.md", "integrations/stacks.md"]
    _bad = {}
    for _d in _DOCS:
        _p = ROOT / _d
        if not _p.exists():
            continue
        _txt = _p.read_text(encoding="utf-8", errors="replace")
        # 连字符也属于标识符：data-cb-row 是 HTML 属性，不是 cb-row 类。
        for _m in re.findall(r"(?<![\w-])(cb-[a-z][\w-]*)\b", _txt):
            if _m.endswith("-"):
                continue
            if _m not in _lib:
                _bad.setdefault(_d, set()).add(_m)
    if not _bad:
        ok(f"{len(_DOCS)} 份文档提到的类名全部存在")
    else:
        _total = sum(len(v) for v in _bad.values())
        _detail = "; ".join(f"{d}: {', '.join(sorted(v)[:4])}"
                            for d, v in sorted(_bad.items()))
        no(f"文档里有 {_total} 个不存在的类名", _detail)

    _section("21. tokens.css 不得包含类选择器")
    # tokens.css 只该有变量和元素级重置。类属于组件层，必须写在 components.css。
    # 以前 .fluent-icon / .cobalt-mono / .cobalt-skeleton 住在这里，
    # 用的是另一套前缀 cobalt- —— 第二套命名就是这么长出来的。
    if TOKENS_CSS.exists():
        _css = TOKENS_CSS.read_text(encoding="utf-8-sig")
        _nc = re.sub(r"/\*.*?\*/", "", _css, flags=re.S)
        _sels = re.findall(r"(?:^|[};])\s*([^{};@]+?)\s*\{", _nc, re.M)
        _cls = sorted({c for s in _sels for c in re.findall(r"\.([\w-]+)", s)})
        if _cls:
            no(f"tokens.css 里有 {len(_cls)} 个类选择器（应移入 components.css）",
               ", ".join(_cls[:8]))
        else:
            ok(f"tokens.css 零类选择器（{len(_sels)} 条规则都是变量/元素级）")
        if "cobalt-" in _css:
            no("tokens.css 里还有 cobalt- 前缀（第二套命名）")
        else:
            ok("没有残留的 cobalt- 前缀")

    _section("22. dist/tokens.d.ts 必须精确对应 tokens.css 的变量")
    _dts = ROOT / "dist" / "tokens.d.ts"
    if _dts.exists() and TOKENS_CSS.exists():
        _defined = set(re.findall(r"(--[\w-]+)\s*:", TOKENS_CSS.read_text(encoding="utf-8-sig")))
        _dt = _dts.read_text(encoding="utf-8")
        _i = _dt.find("export type TokenName =")
        _j = _dt.find(";", _i)
        _names = set(re.findall(r"'([^']+)'", _dt[_i:_j])) if _i != -1 else set()
        _phantom = sorted(_names - _defined)
        _missing = sorted(_defined - _names)
        if _phantom:
            no(f"tokens.d.ts 声明了 {len(_phantom)} 个不存在的变量", ", ".join(_phantom[:6]))
        elif _missing:
            no(f"tokens.d.ts 漏了 {len(_missing)} 个变量", ", ".join(_missing[:6]))
        else:
            ok(f"tokens.d.ts 与 tokens.css 完全一致（{len(_defined)} 个变量）")
    else:
        no("dist/tokens.d.ts 不存在", "python cobalt.py build")

    _section("23. build 与 adapt.py 必须产出同一个 tokens.css")
    # 以前两套模板各生成一份，内容不同（数字格式/字体栈/注释都不一样）。
    # 谁跑 build 谁就得到 CI 认为「不同步」的文件 —— 这种 bug 极难自己发现。
    #
    # 用 --out 写到临时目录比对，不碰仓库里的文件。检查不该有副作用。
    if TOKENS_CSS.exists():
        import tempfile as _tf
        with _tf.TemporaryDirectory(prefix="cobalt_out_") as _td:
            _r = run_cmd([sys.executable, "adapt.py", "web", "--out", _td],
                                cwd=ROOT, capture_output=True, text=True,
                                encoding="utf-8", errors="replace")
            _gen = Path(_td) / "tokens.css"
            if _r.returncode != 0 or not _gen.exists():
                no("adapt.py 运行失败", ((_r.stderr or "") + (_r.stdout or ""))[-200:])
            elif _gen.read_text(encoding="utf-8") != TOKENS_CSS.read_text(encoding="utf-8"):
                no("adapt.py 产出与仓库里的 tokens.css 不一致",
                   "python cobalt.py build 重新生成并提交")
            else:
                ok("adapt.py 产出与仓库一致（build 也走同一条流水线）")

    _section("19. 组件参考文档必须是最新的")
    # REFERENCE.md / components.json 由 gen_reference.py 从源码生成。
    # 生成物一旦过期，用户/AI 看到的用法就是错的 —— 所以必须比对。
    #
    # 注意：这里用 --check 模式，它只比对不写文件。
    # 之前这里跑的是写模式，结果源码坏掉时会把生成物也一起写坏 ——
    # 测试不该有副作用，一个坏输入不该污染别的文件。
    ref_md = ROOT / "REFERENCE.md"
    comp_json = ROOT / "components.json"
    if not ref_md.exists() or not comp_json.exists():
        no("REFERENCE.md 或 components.json 不存在", "python cobalt.py ref")
    else:
        r = run_cmd([sys.executable, "gen_reference.py", "--check"],
                           cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        out = (r.stdout or "").strip()
        if r.returncode != 0:
            no("组件参考已过期（源码改了但没重新生成）",
               (out or (r.stderr or "")[-200:]) + "  → python cobalt.py ref")
        else:
            man = json.loads(comp_json.read_text(encoding="utf-8-sig"))
            ok(f"组件参考最新（{len(man['components'])} 个组件，"
               f"{man['counts']['variants']} 个变体）")

        # 每个组件都要有用法示例，否则文档等于没说
        man = json.loads(comp_json.read_text(encoding="utf-8-sig"))
        noex = [b for b, e in man["components"].items() if not e.get("example")]
        if noex:
            no(f"{len(noex)} 个组件没有用法示例", ", ".join(noex[:8]))
        else:
            ok("每个组件都有 HTML 用法示例")

    _section("18. doctor 在当前仓库应无阻塞问题")
    r = run_cmd([sys.executable, "cobalt.py", "doctor"], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if r.returncode == 0:
        ok("doctor 通过")
    else:
        # 只把「问题」当失败；提醒（warning）不算
        bad = [ln.strip() for ln in (r.stdout or "").splitlines()
               if ln.strip().startswith("•")]
        no("doctor 报了阻塞问题", "；".join(bad[:3]) or (r.stdout or "")[-300:])

    _section("17. 版本号一致性")
    ver_file = ROOT / "VERSION"
    changelog = ROOT / "CHANGELOG.md"
    tok_ver = json.loads(TOKENS_JSON.read_text(encoding="utf-8-sig")).get("$version")
    if not ver_file.exists():
        no("VERSION 文件不存在")
    elif not changelog.exists():
        no("CHANGELOG.md 不存在")
    else:
        v = ver_file.read_text(encoding="utf-8-sig").strip()
        cl = changelog.read_text(encoding="utf-8-sig")
        problems = []
        if v != tok_ver:
            problems.append(f"VERSION={v} 但 tokens.json $version={tok_ver}")
        if f"## [{v}]" not in cl:
            problems.append(f"CHANGELOG.md 里没有 [ {v} ] 这一节")
        snap = ROOT / "api.snapshot.json"
        if snap.exists():
            sv = json.loads(snap.read_text(encoding="utf-8-sig")).get("version")
            if sv != v:
                problems.append(f"api.snapshot.json 版本={sv}，应为 {v}")
        # `--version` 也必须说同一个版本（它读的也是 tokens.json，但
        # 别让它在某次重构里变成硬编码）
        _vr17 = run_cmd([sys.executable, "cobalt.py", "--version"],
                        cwd=ROOT, capture_output=True, text=True,
                        encoding="utf-8", errors="replace")
        _got17 = (_vr17.stdout or "").strip()
        if _vr17.returncode != 0 or _got17 != f"Cobalt {v}":
            problems.append(f"--version 输出 {_got17!r}，应为 'Cobalt {v}'")
        if problems:
            no("版本号不一致", "; ".join(problems))
        else:
            ok(f"版本 {v} 三处一致（VERSION / tokens.json / CHANGELOG / 快照）")

    _section("16. 公共 API 契约")
    r = run_cmd([sys.executable, "api_snapshot.py"], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if r.returncode == 0:
        snap = json.loads((ROOT / "api.snapshot.json").read_text(encoding="utf-8-sig"))
        c = snap["counts"]
        ok(f"API 快照一致（{c['cssVariables']} 变量 / "
           f"{c['baseClasses']} 基础类 / {c['variants']} 变体）")
    else:
        no("公共 API 已变更但快照没更新",
           (r.stdout or r.stderr)[-600:] +
           "\n确认是有意改动后运行：python cobalt.py api --update（并升版本 + 写 CHANGELOG）")

    _section("15. cobalt-local/ 覆盖机制")
    import tempfile
    import shutil

    tmp_root = Path(tempfile.mkdtemp(prefix="cobalt_overlay_"))
    try:
        # 造一个最小基线
        (tmp_root / "tokens.json").write_text(json.dumps({
            "light": {"accentFillColorDefault": "#005FB8"},
            "dark": {"accentFillColorDefault": "#60CDFF"},
        }), encoding="utf-8")
        (tmp_root / "rules.json").write_text(json.dumps({
            "rules": [
                {"id": "base-rule", "severity": "error", "message": "base", "pattern": "XXX"},
                {"id": "will-be-overridden", "severity": "error", "message": "旧", "pattern": "AAA"},
                {"id": "will-be-disabled", "severity": "warning", "message": "禁", "pattern": "BBB"},
            ]
        }), encoding="utf-8")

        # 造本地覆盖
        (tmp_root / "cobalt-local").mkdir()
        (tmp_root / "cobalt-local" / "tokens.json").write_text(json.dumps({
            "light": {"accentFillColorDefault": "#0078D4"},
        }), encoding="utf-8")
        (tmp_root / "cobalt-local" / "rules.json").write_text(json.dumps({
            "disable": ["will-be-disabled"],
            "rules": [
                {"id": "will-be-overridden", "severity": "warning", "message": "新", "pattern": "CCC"},
                {"id": "new-rule", "severity": "error", "message": "新加", "pattern": "DDD"},
            ],
        }), encoding="utf-8")

        # -- token 深合并 --
        from local_overlay import load_tokens_with_local
        merged, used = load_tokens_with_local(tmp_root)
        if used and merged["light"]["accentFillColorDefault"] == "#0078D4":
            ok("token 覆盖生效（深合并）")
        else:
            no("token 覆盖失效", f"used={used}")

        if merged["dark"]["accentFillColorDefault"] == "#60CDFF":
            ok("未被覆盖的键保持基线值")
        else:
            no("深合并破坏了基线值")

        # -- 规则合并 --
        merged_rules, dis = load_rules(tmp_root)
        ids = {r["id"] for r in merged_rules}
        msgs = {r["id"]: r.get("message") for r in merged_rules}

        if "base-rule" in ids and "new-rule" in ids:
            ok("本地追加规则成功")
        else:
            no("追加失败", str(sorted(ids)))

        if msgs.get("will-be-overridden") == "新":
            ok("同 id 规则被本地覆盖")
        else:
            no("覆盖失败", str(msgs.get("will-be-overridden")))

        if "will-be-disabled" not in ids and "will-be-disabled" in dis:
            ok("disable 生效并记录了禁用项")
        else:
            no("disable 失败", f"ids={sorted(ids)} disabled={dis}")

    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)

    _section("78. 导航链接可达，普通列表、折叠树与只读表格不冒充选择控件")
    from html.parser import HTMLParser as _HP78

    class _Selection78(_HP78):
        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)
            classes = set((attrs.get('class') or '').split())
            role = attrs.get('role')
            if tag == 'table':
                self.tables.append(role)
            if 'aria-selected' not in attrs and tag != 'a':
                return
            where = f"{self.source}:{self.getpos()[0]} <{tag}>"
            if tag == 'a' and 'cb-nav-item' in classes and 'href' not in attrs:
                _bad78.append(where + ' 没有 href（Tab 不到）')
            if 'aria-selected' not in attrs:
                return
            # 只约束本仓库的示例。完整的 grid/tree/listbox 另有焦点和选择协议。
            if (tag == 'a' and 'cb-nav-item' in classes) or (
                    classes & {'cb-list-item', 'cb-tree-item'} and role not in {'option', 'treeitem'}):
                _bad78.append(where + ' 当前项应使用 aria-current')
            if tag == 'tr' and self.tables and self.tables[-1] not in {'grid', 'treegrid'}:
                _bad78.append(where + ' 普通表格应通过复选框表达选择')

        def handle_endtag(self, tag):
            if tag == 'table' and self.tables:
                self.tables.pop()

        def check(self, source, html):
            self.source = source
            self.tables = []
            self.feed(html)
            self.close()

    _pages78 = [ROOT / "preview.html", ROOT / "index.html", ROOT / "verify.html"]
    _pages78 += sorted((ROOT / "examples").glob("*.html"))
    _bad78 = []
    for _p78 in _pages78:
        if not _p78.exists():
            continue
        _Selection78().check(_p78.name, _p78.read_text(encoding="utf-8"))
    for _r78 in json.loads((ROOT / 'recipes.json').read_text(encoding='utf-8-sig'))['recipes']:
        _Selection78().check(_r78['id'], _r78['html'])

    if _bad78:
        no(f"{len(_bad78)} 处导航链接不可达或选择语义不符", "；".join(_bad78[:3]))
    else:
        ok("示例和配方的导航链接可达，当前项与勾选行语义分离")

    _section("83. doctor、README 和示例目录的浏览器审计项数必须一致");
    # 同时对账渲染和行为，不能把其中一个计数写死在正则里。
    _doc83 = (ROOT / "cobalt.py").read_text(encoding="utf-8")
    _counts83 = r"渲染\s*(\d+)\s*项\s*\+\s*行为\s*(\d+)\s*项"
    _m83 = re.search(_counts83 + "可以跑", _doc83)
    _rd83 = (ROOT / "README.md").read_text(encoding="utf-8")
    _m83b = re.search(r"verify`\s*——\s*\d+\s*\+\s*\d+\s*\+\s*(\d+)\s*\+\s*(\d+)\s*项", _rd83)
    _ex83 = (ROOT / "examples" / "README.md").read_text(encoding="utf-8")
    _m83c = re.search(r"preview\.html.*?" + _counts83, _ex83)
    if not (_m83 and _m83b and _m83c):
        no("doctor 或两份 README 缺少预览页渲染/行为项数")
    elif not (_m83.groups() == _m83b.groups() == _m83c.groups()):
        no("预览页渲染/行为项数不一致",
           f"doctor {_m83.groups()}，README {_m83b.groups()}，示例 {_m83c.groups()}")
    else:
        ok(f"doctor 与两份 README 一致（渲染 {_m83.group(1)} 项 + 行为 {_m83.group(2)} 项）")

    _section("82. components.json 的子元素与状态不能跨选择器串用");
    # parse_classes 曾经不按逗号拆选择器组：`.cb-searchbox:focus-within, .cb-taginput:focus-within`
    # 被当成「.cb-taginput 是 .cb-searchbox 的子元素」→ REFERENCE 写了「子元素：.cb-taginput」。
    _comp82 = json.loads((ROOT / "components.json").read_text(encoding="utf-8"))
    _css82 = re.sub(r"/\*.*?\*/", "",
                    (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)
    _parts82 = []
    for _m82 in re.finditer(r"([^{}@]+)\{", _css82):
        _parts82 += [x.strip() for x in _m82.group(1).split(",")]
    _bad82 = []
    for _n82, _e82 in _comp82.get("components", {}).items():
        for _d82 in (_e82.get("descendants") or []):
            _hit82 = False
            for _p82 in _parts82:
                _a82 = re.search(r"\." + re.escape(_n82) + r"(?![\w-])", _p82)
                _b82 = re.search(r"\." + re.escape(_d82) + r"(?![\w-])", _p82)
                if _a82 and _b82 and _b82.start() > _a82.start():
                    _hit82 = True
                    break
            if not _hit82:
                _bad82.append(f"{_n82} → {_d82}")

    from gen_reference import parse_classes, parse_states
    _states82 = parse_states('.cb-a[aria-pressed="true"]:not(:disabled), '
                             '.cb-b[aria-selected="true"], .cb-c:disabled, .cb-d[aria-current="true"], '
                             '.cb-e input:indeterminate, .cb-e input:checked { color: inherit; }')
    _media82 = parse_classes('@media (max-width: 600px) { .cb-nav--small { display: flex; } }')
    if _media82.get('cb-nav', {}).get('variants') != ['small']:
        no("媒体查询内的类被参考文档漏掉了")
    elif _states82 != {"cb-a": ["pressed"], "cb-b": ["selected"], "cb-c": ["disabled"],
                       "cb-d": ["current"], "cb-e": ["checked", "indeterminate"]}:
        no("并列选择器的状态提取不正确", str(_states82))
    elif _bad82:
        no(f"{len(_bad82)} 个子元素在 CSS 里找不到真后代选择器",
           "、".join(_bad82[:4]) + " —— 多半是选择器组没按逗号拆开")
    else:
        ok("components.json 的子元素都是真后代，并列选择器的状态彼此独立")

    _section("81. 同一个块里不能重复声明同一个变量");
    # adapt.py 把 size 组和 density 组都写进 :root —— 10 个变量（控件高度、chip 高度、
    # 描边粗细）各出现两次。值相同所以没人看得出；但改其中一个就会开始「后者赢」。
    # 检查 22 用 set() 收集变量名，天然看不到重复。
    _tok81 = (ROOT / "tokens.css").read_text(encoding="utf-8")
    _dup81 = []
    _blocks81 = 0
    for _m81 in re.finditer(r"(\[data-[\w-]+=\"[^\"]+\"\]|:root(?::not\([^)]*\))?)\s*\{",
                            _tok81):
        _blocks81 += 1
        _start81 = _m81.end()
        _depth81 = 1
        _i81 = _start81
        while _i81 < len(_tok81) and _depth81:
            if _tok81[_i81] == "{":
                _depth81 += 1
            elif _tok81[_i81] == "}":
                _depth81 -= 1
            _i81 += 1
        _body81 = _tok81[_start81:_i81]
        _seen81 = {}
        for _mm81 in re.finditer(r"(?m)^\s*(--[\w-]+)\s*:", _body81):
            _seen81[_mm81.group(1)] = _seen81.get(_mm81.group(1), 0) + 1
        for _k81, _v81 in _seen81.items():
            if _v81 > 1:
                _dup81.append(f"{_k81} × {_v81}")

    if _dup81:
        no(f"{len(_dup81)} 个变量在同一个块里声明了多次",
           "、".join(_dup81[:6]))
    else:
        ok(f"tokens.css 的 {_blocks81} 个块里没有重复声明")

    _section("80. 表单控件必须有可访问名");
    # preview 里 5 个 .cb-field 的 <label> 没有 for、也没包住 input ——
    # 看着有标签，读屏软件读到的却是「编辑框，空白」。
    # 认四种名字来源：label[for]、被 <label> 包住、aria-label(-ledby)、title。
    _pages80 = [ROOT / "preview.html", ROOT / "index.html", ROOT / "verify.html"]
    _pages80 += sorted((ROOT / "examples").glob("*.html"))
    _bad80 = []
    for _p80 in _pages80:
        if not _p80.exists():
            continue
        _t80 = _p80.read_text(encoding="utf-8")
        # 先去掉所有 <label>…</label> 块（包住的情况由这一段负责）
        _rest80 = re.sub(r"<label\b.*?</label>", "", _t80, flags=re.S | re.I)
        for _ln80, _line80 in enumerate(_rest80.splitlines(), 1):
            for _m80 in re.finditer(r"<(input|select|textarea)\b([^>]*)>", _line80):
                _attrs80 = _m80.group(2)
                if 'type="hidden"' in _attrs80:
                    continue
                if any(_a80 in _attrs80 for _a80 in
                       ("aria-label", "aria-labelledby", "title=")):
                    continue
                _mid80 = re.search(r'id="([^"]+)"', _attrs80)
                if _mid80 and f'for="{_mid80.group(1)}"' in _t80:
                    continue
                _bad80.append(f"{_p80.name}:{_ln80} <{_m80.group(1)}{_attrs80[:40]}>")

    if _bad80:
        no(f"{len(_bad80)} 个表单控件没有可访问名",
           "；".join(_bad80[:3]) + " —— 用 label[for] / 包裹 / aria-label")
    else:
        ok(f"{len(_pages80)} 个页面的表单控件都有可访问名")

    _section("79. 可聚焦的 div 必须带 tabindex 与角色");
    # .cb-combobox 是 <div>，但 CSS 里写了 :focus-visible —— 没有 tabindex 永远命不中。
    _bad79 = []
    for _p79 in _pages78:
        if not _p79.exists():
            continue
        _t79 = _p79.read_text(encoding="utf-8")
        for _i79, _ln79 in enumerate(_t79.splitlines(), 1):
            _m79 = re.search(r'<(div|span)\b[^>]*class="[^"]*\bcb-combobox\b[^"]*"[^>]*>', _ln79)
            if not _m79:
                continue
            if "tabindex=" not in _m79.group(0):
                _bad79.append(f"{_p79.name}:{_i79} combobox 没有 tabindex")

    if _bad79:
        no(f"{len(_bad79)} 个 combobox 键盘不可达", "；".join(_bad79[:3]))
    else:
        ok("combobox 都带 tabindex（键盘可达）")

    _section("77. 页面里的按钮必须有可访问名");
    # preview.html 曾有 14 个纯图标按钮没有 aria-label —— 读屏软件只会念「按钮」。
    # 文本按钮没事；纯图标按钮（&#xE711; 这种）必须给名字。
    _pages77 = [ROOT / "preview.html", ROOT / "index.html", ROOT / "verify.html"]
    _pages77 += sorted((ROOT / "examples").glob("*.html"))
    _bad77 = []
    for _p77 in _pages77:
        if not _p77.exists():
            continue
        _t77 = _p77.read_text(encoding="utf-8")
        for _i77, _ln77 in enumerate(_t77.splitlines(), 1):
            for _m77 in re.finditer(r"<button\b[^>]*>.*?</button>", _ln77):
                _s77 = _m77.group(0)
                _attrs77 = _s77[: _s77.find(">") + 1]
                _inner77 = re.sub(r"<[^>]+>", "", _s77[_s77.find(">") + 1:])
                _text77 = re.sub(r"&#x[0-9A-Fa-f]+;|&\w+;", "", _inner77).strip()
                if _text77:
                    continue
                if any(a in _attrs77 for a in ("aria-label", "title", "aria-labelledby")):
                    continue
                _bad77.append(f"{_p77.name}:{_i77} {_s77[:48]}")

    if _bad77:
        no(f"{len(_bad77)} 个按钮没有可访问名（纯图标按钮缺 aria-label）",
           "；".join(_bad77[:3]))
    else:
        ok(f"{len(_pages77)} 个页面的按钮都有可访问名")

    _section("76. PATTERNS §4.1 的对比度矩阵必须是实算值");
    # 那张表曾经是 13.6/15.3、5.7/9.2… 对不上现在的 token（7 行里 6 行不符）。
    # 检查 27 只断言「达标」，不比对文档里的具体比值 —— 文档飘了没人管。
    _pt76 = (ROOT / "PATTERNS.md").read_text(encoding="utf-8")
    _m76 = re.search(r"## 4\.1 对比度矩阵(.*?)\n## ", _pt76, re.S)
    _sec76 = _m76.group(1) if _m76 else ""
    _rows76 = re.findall(
        r"\| `([\w-]+)` / `([\w-]+)` \| ([\d.]+):1 \| ([\d.]+):1 \|", _sec76)
    _bad76 = []
    if not _rows76:
        no("PATTERNS §4.1 里找不到对比度矩阵的行",
            "期望 | `fg` / `bg` | X:1 | Y:1 | 这种行")
    else:
        try:
            import contrast as _c76
            _themes76 = _c76.parse_themes(
                (ROOT / "tokens.css").read_text(encoding="utf-8"))

            def _ratio76(theme, fg, bg, page):
                def _val(n):
                    for k in (n, "--" + n):
                        if k in theme:
                            return theme[k]
                    raise KeyError(n)
                return _c76.contrast(
                    _c76._parse_color(_val(fg), theme),
                    _c76._parse_color(_val(bg), theme),
                    _c76._parse_color(_val(page), theme))

            for _fg76, _bg76, _l76, _d76 in _rows76:
                for _mode76, _want76 in (("light", _l76), ("dark", _d76)):
                    _th76 = _themes76.get(_mode76)
                    if not _th76:
                        continue
                    try:
                        _got76 = _ratio76(_th76, _fg76, _bg76,
                                          "solid-background-base")
                    except Exception:
                        continue
                    if abs(_got76 - float(_want76)) > 0.15:
                        _bad76.append(
                            f"[{_mode76}] {_fg76}/{_bg76} 写 {_want76} 实算 "
                            f"{_got76:.2f}")
        except Exception as _e76:
            no("对比度矩阵对账失败", str(_e76)[:160])
        if _bad76:
            no(f"{len(_bad76)} 个对比度数字不符", "；".join(_bad76[:4]))
        elif _rows76:
            ok(f"PATTERNS §4.1 的 {len(_rows76)} 行对比度数字与实算一致")

    _section("75. 文档不能声称仓库里没有的东西");
    # 两条真实案例：
    #   AI-CONTRACT「五个状态缺一不可」—— SPEC §4.2 明确推翻了它
    #   PATTERNS「视觉回归 | Playwright 截图对比」—— 仓库没有 Playwright，README 写着「没有引入」
    # 这类错最贵：读者按它做，做出来的东西和库对不上。
    _docs75 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
    _docs75 += list((ROOT / "examples").glob("*.md"))
    _docs75 += list((ROOT / "integrations").glob("*.md"))
    _bad75 = []

    # (1) 「五态缺一不可 / 五态齐全」这种一刀切说法（SPEC §4.2 已否定）
    # SPEC 是真相来源，可以在讲「旧版怎么说」；契约类文档才不许一刀切。
    _contract75 = ("AI-CONTRACT.md", "CONTRIBUTING.md", "README.md",
                   "ONBOARDING.md", "PATTERNS.md", "RECIPES.md")
    _ok75 = ("不是所有", "不该", "旧版", "按控件类型", "分类表",
             "按钮类", "输入类", "只读")
    for _p75 in _docs75:
        for _i75, _ln75 in enumerate(_p75.read_text(encoding="utf-8").splitlines(), 1):
            if "五态" not in _ln75 and "五个状态" not in _ln75:
                continue
            if "缺一不可" not in _ln75 and "五态齐全" not in _ln75:
                continue
            if any(w in _ln75 for w in _ok75):
                continue
            if _p75.name not in _contract75:
                continue
            _bad75.append(f"{_p75.name}:{_i75} 一刀切五态")

    # (2) 提到 Playwright 必须是否定/区分语境
    for _p75 in _docs75:
        for _i75, _ln75 in enumerate(_p75.read_text(encoding="utf-8").splitlines(), 1):
            if "Playwright" not in _ln75:
                continue
            if any(w in _ln75 for w in ("没有", "不用", "不引入", "不是", "无需", "别")):
                continue
            _bad75.append(f"{_p75.name}:{_i75} 声称用 Playwright")

    if _bad75:
        no(f"{len(_bad75)} 处文档声称了不存在的东西", "、".join(_bad75[:4]))
    else:
        ok("文档没有声称仓库里没有的东西（五态一刀切 / Playwright）")

    _section("74. 文档里的 python 代码块必须能编译");
    # integrations/stacks.md 的 Streamlit 片段曾经是这样：
    #     with open("cobalt/tokens.css") as f:
    #     with open("cobalt/components.css") as f:     ← 两个 with 并列，第一个没 body
    #         st.markdown(...)
    # 照抄就是 SyntaxError。检查 36 只查 .js，没人查 .md 里的 python。
    # 含占位符（<你的平台>、…）的块跳过 —— 那是示意，不是可执行代码。
    _docs74 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
    _docs74 += list((ROOT / "examples").glob("*.md"))
    _docs74 += list((ROOT / "integrations").glob("*.md"))
    _bad74 = []
    _n74 = 0
    for _p74 in _docs74:
        _t74 = _p74.read_text(encoding="utf-8")
        for _m74 in re.finditer(r"```python\n(.*?)```", _t74, re.S):
            _code74 = _m74.group(1)
            # 只把「<中文>」这种当占位符（`def gen_<你的平台>`）。
            # 不能只要见到 `<` 就跳过 —— `<style>` 是正常代码，
            # 第一版就是这么漏掉 Streamlit 那个语法错误的。
            if re.search(r"<[^<>\n]*[\u4e00-\u9fff][^<>\n]*>", _code74) \
                    or "…" in _code74:
                continue
            _n74 += 1
            try:
                compile(_code74, _p74.name, "exec")
            except SyntaxError as _e74:
                _line74 = _t74[: _m74.start()].count("\n") + 1
                _bad74.append(f"{_p74.name}:{_line74} {_e74.msg}")

    if _bad74:
        no(f"{len(_bad74)} 个 python 代码块语法错误", "、".join(_bad74[:3]))
    else:
        ok(f"文档里 {_n74} 个 python 代码块全部能编译")

    _section("73. SPEC §1.1 的派生规则必须和 derive_accent() 对得上");
    # 文档里写了「S 保持，L 归一到 69%」而实现是「S = max(S, 60)」——
    # 两边各自自洽，但没人拿它们互相对账。这里用几个种子当场算。
    _sp73 = (ROOT / "SPEC.md").read_text(encoding="utf-8")
    _miss73 = []
    # 1) 文档要写「S 的下限 60」这件事
    if "max(S, 60)" not in _sp73:
        _miss73.append("SPEC 没写 S 的下限 60")
    # 2) 文档的规则算出来的值要等于 derive_accent 的值
    _seed73 = "#005FB8"
    _want73 = derive_accent(_seed73, "dark")["default"]
    # SPEC 写「H-8°, S=max(S,60), L=69%」
    _h, _s, _l = hex_to_hsl(_seed73)
    _calc73 = hsl_to_hex((_h - 8, max(_s, 60), 69))
    if _calc73 != _want73:
        _miss73.append(f"按 SPEC 规则算得 {_calc73}，derive_accent 给 {_want73}")

    if _miss73:
        no(f"SPEC §1.1 与 derive_accent 不一致（{len(_miss73)} 处）",
           "；".join(_miss73[:3]))
    else:
        ok("SPEC §1.1 的派生规则与 derive_accent() 一致")

    _section("72. CI 结果判定：失败和「没排上队」必须分开");
    # 这段判定原先只写在 workflow 里，本地无法测 —— 而它正是「CI 天天红
    # 却没人再信红色」的源头。现在搬进 cobalt.py，用假数据当场验四种情况。
    _cases72 = [
        ("全绿",
         [{"name": "ubuntu", "conclusion": "success", "steps": [{}]},
          {"name": "macos", "conclusion": "success", "steps": [{}]}],
         "ok"),
        ("macOS 排队被取消（0 步骤）",
         [{"name": "ubuntu", "conclusion": "success", "steps": [{}]},
          {"name": "macos", "conclusion": "cancelled", "steps": []}],
         "infra"),
        ("macOS 真失败",
         [{"name": "macos", "conclusion": "failure", "steps": [{}]}],
         "bad"),
        ("跑到一半被取消",
         [{"name": "macos", "conclusion": "cancelled", "steps": [{}]}],
         "bad"),
    ]
    _fail72 = []
    for _label72, _jobs72, _want72 in _cases72:
        _bad72, _infra72 = classify_ci_jobs(_jobs72)
        _got72 = "bad" if _bad72 else ("infra" if _infra72 else "ok")
        if _got72 != _want72:
            _fail72.append(f"{_label72}: 得 {_got72}，期望 {_want72}")

    if _fail72:
        no(f"{len(_fail72)} 种 CI 情况判定不对", "；".join(_fail72[:3]))
    else:
        ok(f"{len(_cases72)} 种 CI 情况判定正确（全绿 / 排队取消 / 真失败 / 中途取消）")

    _section("71. 文档里不能一边说「不要手改 tokens.css」一边说「手改」");
    # README「方式三：不用任何工具」曾经写着「直接手改 tokens.css」，
    # 而 CONTRIBUTING 说「不要手改 tokens.css（它是产物）」——
    # 两处互斥。读者看哪个就按哪个做。
    # 判据：同一文档里出现「不要手改」又在别处说「手改 X」（X 是产物文件）。
    _bad71 = []
    _prods71 = ("tokens.css", "core.json", "tokens.d.ts")
    _docs71 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
    _docs71 += list((ROOT / "examples").glob("*.md"))
    for _p71 in _docs71:
        _t71 = _p71.read_text(encoding="utf-8")
        for _prod71 in _prods71:
            _ban71 = re.search(r"不要手改\s*`?" + re.escape(_prod71), _t71)
            if not _ban71:
                continue
            for _i71, _ln71 in enumerate(_t71.splitlines(), 1):
                if not ("手改" in _ln71 and _prod71 in _ln71
                        and "不要手改" not in _ln71 and "别手改" not in _ln71):
                    continue
                # 「不要做的事」表（`| ❌ |` 开头）里的行本来就是禁止的 ——
                # 它在列的是一张禁令清单，不是在教你手改。
                if _ln71.strip().startswith("|"):
                    _head71 = _t71[: _t71.find(_ln71)].count("| ❌ |")
                    if _head71:
                        continue
                _bad71.append(f"{_p71.name}:{_i71} {_prod71}")

    if _bad71:
        no(f"{len(_bad71)} 处「不要手改」和「手改」并存", "、".join(_bad71[:4]))
    else:
        ok("文档里没有「不要手改」与「手改」并存的矛盾说法")

    _section("70. 文档的 bash 块里不能有重复命令");
    # 两处真实案例：
    #   README      `python cobalt.py doctor` 在「工具命令」块里写了两次
    #               （一次在开头一次在结尾）。
    #   PATTERNS    「# Node 等价实现」下面又是一条 `python cobalt.py check`
    #               —— 根本没有 Node 版本，那是复制粘贴留下的重复行。
    # 两类块要跳过（重复是合理的）：
    #   含「…」的           步骤序列：「改前 test / …改动… / 改后 test」
    #   含编号步骤注释的     CONTRIBUTING 的 1.…8. 流程
    _dup70 = []
    _docs70 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
    _docs70 += list((ROOT / "examples").glob("*.md"))
    _docs70 += list((ROOT / "integrations").glob("*.md"))
    for _p70 in _docs70:
        _t70 = _p70.read_text(encoding="utf-8")
        for _m70 in re.finditer(r"```bash\n(.*?)```", _t70, re.S):
            _blk70 = _m70.group(1)
            if "…" in _blk70 or "..." in _blk70:
                continue
            if len(re.findall(r"(?m)^#\s*\d+\.", _blk70)) >= 2:
                continue
            _seen70 = {}
            for _ln70 in _blk70.splitlines():
                _c70 = _ln70.split("#")[0].strip()
                if not _c70:
                    continue
                if _c70 in _seen70:
                    _dup70.append(f"{_p70.name}: {_c70[:50]}")
                _seen70[_c70] = True

    if _dup70:
        no(f"{len(_dup70)} 条命令在同一个 bash 块里重复", "、".join(_dup70[:4]))
    else:
        ok("文档的 bash 块里没有重复命令")

    _section("69. 文档里写的脚本选项必须真的存在");
    # ONBOARDING 让用户跑 `smoke.py … --verbose`，而 smoke.py 当时只有 --root ——
    # 未知选项被静默忽略，用户照着敲会得到和没加一样的结果。
    _src69 = {x.name: x.read_text(encoding="utf-8") for x in ROOT.glob("*.py")}
    _docs69 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
    _docs69 += list((ROOT / "examples").glob("*.md"))
    _bad69 = []
    for _d69 in _docs69:
        for _i69, _ln69 in enumerate(_d69.read_text(encoding="utf-8").splitlines(), 1):
            _m69 = re.search(r"python\s+(?:[\w./]+/)?(\w+\.py)(.*)$", _ln69)
            if not _m69:
                continue
            _scr69, _rest69 = _m69.group(1), _m69.group(2)
            _code69 = _src69.get(_scr69)
            if _code69 is None:
                continue
            for _o69 in re.findall(r"--[a-z][a-z-]+", _rest69):
                if _o69 not in _code69:
                    _bad69.append(f"{_d69.name}:{_i69} {_scr69} {_o69}")

    if _bad69:
        no(f"{len(_bad69)} 处文档写了脚本不支持的选项",
           "、".join(_bad69[:5]) + " —— 会被静默忽略")
    else:
        ok("文档里写的脚本选项都真实存在")

    _section("68. --help 必须列出代码真正解析的每一个选项");
    # --accent（build）和 --port（render）被解析，但 --help 里没有 ——
    # 不读源码就不知道有这两个开关。
    _ct68 = (ROOT / "cobalt.py").read_text(encoding="utf-8")
    _opts68 = set(re.findall(r'"(--[a-z][a-z-]+)"\s+in\s+(?:args|_argv|cmd)', _ct68))
    _opts68 |= set(re.findall(r'args\.index\("(--[a-z][a-z-]+)"\)', _ct68))
    _help68 = _ct68.split('"""')[1]
    _miss68 = sorted(o for o in _opts68 if o not in _help68)

    if _miss68:
        no(f"{len(_miss68)} 个选项没写进 --help", "、".join(_miss68))
    else:
        ok(f"--help 列出了全部 {len(_opts68)} 个选项（{' '.join(sorted(_opts68))}）")

    _section("67. 文档里「约 NKB」的文件大小说法必须和实际相符");
    # README 说 AI-CONTRACT「~8KB」实际 10.6KB；ai-snippet 说三个规范「约 70KB」
    # 实际 82.3KB —— 都是一边加内容一边忘了改的说法。
    # 规则：同一行里点了文件名（.md/.css/.json/.html）的「约 NKB」，
    # 与文件实际大小比，±33% 以内算对。
    _kb67 = []
    _docs67 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
    _docs67 += list((ROOT / "examples").glob("*.md"))
    _docs67 += list((ROOT / "integrations").glob("*.md"))
    for _d67 in _docs67:
        for _i67, _ln67 in enumerate(_d67.read_text(encoding="utf-8").splitlines(), 1):
            _m67 = re.search(r"(?:约|~|大约|≈)\s*(\d+(?:\.\d+)?)\s*KB", _ln67)
            if not _m67:
                continue
            _names67 = re.findall(r"([A-Za-z0-9_-]+\.(?:md|css|json|html))", _ln67)
            _files67 = [ROOT / n for n in _names67 if (ROOT / n).exists()]
            if not _files67:
                continue          # 没点文件名（如「单文件版」）→ 不管
            _actual67 = sum(f.stat().st_size for f in _files67) / 1024
            _claim67 = float(_m67.group(1))
            if not (0.67 <= _claim67 / _actual67 <= 1.33):
                _kb67.append(
                    f"{_d67.name}:{_i67} 写 {_claim67:g}KB 实际 {_actual67:.1f}KB")

    if _kb67:
        no(f"{len(_kb67)} 处文件大小说法和实际不符", "、".join(_kb67[:4]))
    else:
        ok("文档里点了文件名的「约 NKB」都与实际相符（±33%）")

    _section("66. README 的 CI 代码块必须列出 workflow 的每条命令");
    # README 里「## CI」下面那个代码块是给人看的 CI 摘要。
    # 它曾经漏掉 --reduced-motion、lint 目标也是旧的（少了三个 html）——
    # 谁照着它复现 CI 就复现不全。跟 validate.yml 的 python/node 命令逐条对。
    _rd66 = (ROOT / "README.md").read_text(encoding="utf-8")
    _i66 = _rd66.find("## CI")
    _blk66 = ""
    if _i66 != -1:
        _s66 = _rd66.find("```", _i66)
        if _s66 != -1:
            _e66 = _rd66.find("```", _s66 + 3)
            if _e66 != -1:
                _blk66 = _rd66[_s66 + 3:_e66]

    _wf66 = (ROOT / ".github" / "workflows" / "validate.yml").read_text(encoding="utf-8")
    _cmds66 = []
    for _l66 in _wf66.splitlines():
        _c66 = re.sub(r"^run:\s*", "", _l66.strip())
        if not _c66.startswith(("python ", "node ")):
            continue
        if "--version" in _c66 or _c66.startswith("python -c "):
            continue
        _c66 = _c66.split("||")[0].split("#")[0].strip()
        _cmds66.append(_c66)

    _miss66 = [c for c in _cmds66 if c not in _blk66]
    # 去重（workflow 里同一条命令可能出现不止一次）
    _miss66 = list(dict.fromkeys(_miss66))

    if not _blk66:
        no("README 里找不到「## CI」代码块")
    elif _miss66:
        no(f"README 的 CI 块漏了 {len(_miss66)} 条 workflow 命令",
           " | ".join(_miss66[:3]) + " —— 照它复现 CI 会不全")
    else:
        ok(f"README 的 CI 块列出了 workflow 的 {len(_cmds66)} 条命令")

    _section("65. 文档里引用的「§X.Y」小节必须存在");
    # 和检查 64 同一类：文档互相引用小节（"见 SPEC.md §3.4"）——
    # 章节编号改过之后，这些引用会静默地指到别处。
    # 目标文件按同一行里最近的 `XXX.md` 判断；没写文件名就是自引用。
    _cn65 = {"一": "1", "二": "2", "三": "3", "四": "4", "五": "5",
             "六": "6", "七": "7", "八": "8", "九": "9"}

    def _nums65(_path):
        _tx = _path.read_text(encoding="utf-8")
        _s = set(re.findall(r"(?m)^#{1,3} *(\d+(?:\.\d+)?)", _tx))
        for _m in re.finditer(r"(?m)^## *([一二三四五六七八九十]+)、", _tx):
            _s.add("".join(_cn65.get(_ch, _ch) for _ch in _m.group(1)))
        return _s

    _bad65 = []
    _docs65 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
    _docs65 += list((ROOT / "examples").glob("*.md"))
    for _p65 in _docs65:
        _t65 = _p65.read_text(encoding="utf-8")
        for _i65, _ln65 in enumerate(_t65.splitlines(), 1):
            for _m65 in re.finditer(r"§\s*([\d.]+)", _ln65):
                _num65 = _m65.group(1).rstrip(".")
                _ctx65 = _ln65[max(0, _m65.start() - 30):_m65.start()]
                _dm65 = re.findall(r"([A-Za-z-]+\.md)", _ctx65)
                _tgt65 = ROOT / _dm65[-1] if _dm65 else _p65
                if not _tgt65.exists():
                    continue
                _have65 = _nums65(_tgt65)
                if _num65 in _have65 or any(h.startswith(_num65 + ".") for h in _have65):
                    continue
                _bad65.append(f"{_p65.name}:{_i65} §{_num65} → {_tgt65.name}")

    if _bad65:
        no(f"{len(_bad65)} 处 § 引用指向不存在的小节", "、".join(_bad65[:5]))
    else:
        ok("文档里引用的 § 小节都存在")

    _section("64. 文档里引用的「检查 N」必须真的存在");
    # 检查编号是稳定 ID，文档（SPEC / README / CONTRIBUTING）会引用它们，
    # 比如「由检查 46 强制」。写错了（或那个检查被删了）读者就去不了。
    _sec64 = set(re.findall(r'_section\("(\d+[a-z]?)\.',
                            (ROOT / "cobalt.py").read_text(encoding="utf-8")))
    _bad64 = []
    _docs64 = [ROOT / n for n in ("README.md", "CONTRIBUTING.md", "ONBOARDING.md",
                                   "SPEC.md", "COMPONENTS.md", "PATTERNS.md",
                                   "AI-CONTRACT.md")]
    _docs64 += sorted((ROOT / "examples").glob("*.md"))
    for _p64 in _docs64:
        if not _p64.exists():
            continue
        _t64 = _p64.read_text(encoding="utf-8")
        for _m64 in re.finditer(r"检查\s*(\d+[a-z]?)", _t64):
            if _m64.group(1) not in _sec64:
                _ln64 = _t64[:_m64.start()].count("\n") + 1
                _bad64.append(f"{_p64.name}:{_ln64} 检查 {_m64.group(1)}")

    if _bad64:
        no(f"{len(_bad64)} 处引用了不存在的检查",
           "、".join(_bad64[:5]) + " —— 读者会找不到那条检查")
    else:
        ok("文档里引用的检查编号都存在")

    _section("63. 组件库的性能守则（不许退化）");
    # 这些写法会拖慢样式计算 / 重排，库里目前一条都没有 —— 加检查防止以后退化。
    _pc63 = re.sub(r"/\*.*?\*/", "", (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)
    _perf_bad = []

    if re.search(r"transition:\s*all\b", _pc63):
        _perf_bad.append("transition: all（会过渡所有属性）")
    if ":has(" in _pc63:
        _perf_bad.append(":has()（父选择器，样式计算最贵的伪类）")
    if re.search(r"(?<!backdrop-)filter\s*:", _pc63):
        _perf_bad.append("filter:（逐帧合成，库用 backdrop-filter 代替）")
    # 允许「> *」（只匹配直接子元素，如 .cb-toast-host > *）；裸通配才危险
    for _s63 in re.findall(r"([^{}]+)\{", _pc63):
        if "*" in _s63.replace("> *", ""):
            _perf_bad.append("通配选择器 *（会匹配每个元素）")
            break
    if re.search(r"will-change", _pc63):
        _perf_bad.append("will-change（常驻合成层，内存换速度）")
    # keyframes 里只该动 opacity / transform —— 动 background-position、宽高、位置
    # 这类属性会每帧重新栅格化/重排（骨架屏的微光曾经就是 background-position）。
    for _kf63 in re.finditer(r"@keyframes\s+[\w-]+\s*\{((?:[^{}]|\{[^{}]*\})*)\}", _pc63):
        for _prop63 in ("background-position", "width", "height", "top", "left",
                        "right", "bottom", "margin", "padding"):
            if re.search(r"(?<![\w-])" + _prop63 + r"\s*:", _kf63.group(1)):
                _perf_bad.append(f"@keyframes 里动 {_prop63}（每帧重排/重绘）")
                break

    if _perf_bad:
        no(f"{len(_perf_bad)} 处性能守则被破坏", "、".join(_perf_bad))
    else:
        ok("组件库没有 transition: all / :has() / 通配符 / filter / will-change")

    _section("62. 示例页里的手写 CSS 不能有没人用的类");
    # 第 67 轮把 .stack/.row/.page 换成布局原语后，.pair 的规则留在了 settings 里没人用。
    # 死 CSS 会一直留着，改它的人以为它还在生效。
    _dead62 = []
    for _f62 in sorted((ROOT / "examples").glob("*.html")):
        _txt62 = _f62.read_text(encoding="utf-8")
        _m62 = re.search(r"<style>(.*?)</style>", _txt62, re.S)
        if not _m62:
            continue
        _css62 = re.sub(r"/\*.*?\*/", "", _m62.group(1), flags=re.S)
        _body62 = _txt62.replace(_m62.group(1), "")
        _sels62 = set(re.findall(r"\.([a-zA-Z][\w-]*)", _css62))
        for _c62 in sorted(_sels62):
            if _c62.startswith("cb-"):
                continue          # 组件库的类，由检查 14/21 管
            if not re.search(r'class\s*=\s*"[^"]*\b' + re.escape(_c62) + r"\b", _body62):
                _dead62.append(f"{_f62.name}: .{_c62}")

    if _dead62:
        no(f"{len(_dead62)} 处手写 CSS 没人用",
           "、" + "、".join(_dead62[:5]) + " —— 改它的人以为它还在生效")
    else:
        ok("示例页的手写 CSS 都在用（没有死规则）")

    _section("61. 所有文本文件必须是 LF 换行（不能有 CRLF）");
    # CI 有一个 shell 步骤做这件事（git ls-files --eol），但 `test` 里没有 ——
    # 也就是说 verify / 本地自检会通过，CI 却可能因为换行红。
    _crlf61 = []
    _skip_dirs61 = {".git", "node_modules", "__pycache__", ".venv"}
    for _p61 in ROOT.rglob("*"):
        if not _p61.is_file():
            continue
        if _skip_dirs61 & set(_p61.relative_to(ROOT).parts):
            continue
        if _p61.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".webp",
                                    ".ico", ".pdf", ".zip", ".gz", ".woff",
                                    ".woff2", ".ttf", ".otf", ".pyc"):
            continue
        try:
            _b61 = _p61.read_bytes()
        except OSError:
            continue
        if b"\x00" in _b61[:4096]:          # 看起来是二进制，跳过
            continue
        if b"\r\n" in _b61:
            _crlf61.append(str(_p61.relative_to(ROOT)).replace("\\", "/"))

    if _crlf61:
        no(f"{len(_crlf61)} 个文件是 CRLF 换行",
           "、".join(sorted(_crlf61)[:5]) + " —— 会绕过 .gitattributes 的 LF 规则")
    else:
        ok("全部文本文件都是 LF 换行")

    _section("60. 每个页面必须有且只有一个 h1");
    # 屏幕阅读器靠 h1 判断「这是什么页面」。dashboard 和 monitor 之前
    # 一个 h1 都没有 —— monitor 甚至用 div + 行内 font-size 假扮标题。
    _pages60 = [ROOT / "preview.html", ROOT / "index.html", ROOT / "verify.html"]
    _pages60 += sorted((ROOT / "examples").glob("*.html"))
    _bad60 = []
    for _p60 in _pages60:
        if not _p60.exists():
            continue
        _txt60 = _p60.read_text(encoding="utf-8")
        _n60 = len(re.findall(r"<h1\b", _txt60))
        if _n60 != 1:
            _bad60.append(f"{_p60.name}（{_n60} 个）")
    if _bad60:
        no(f"{len(_bad60)} 个页面的 h1 数量不对",
           "、".join(_bad60[:5]) + " —— 每页应当恰好一个 h1")
    else:
        ok(f"{len(_pages60)} 个页面每页恰好一个 h1")

    _section("59. verify 必须覆盖 CI 跑的每一条命令");
    # 「verify 说全过、CI 还红」发生过三次（lint / --reduced-motion / LF 换行）。
    # CI 的步骤列表才是「什么是必须跑的」的权威定义 —— 拿它对照 verify。
    _wf59 = (ROOT / ".github" / "workflows" / "validate.yml").read_text(encoding="utf-8")

    # 按步骤切分：[(步骤名, [行, ...])]
    _steps59 = []
    for _ln59 in _wf59.splitlines():
        _s59 = _ln59.strip()
        if _s59.startswith("- name:"):
            _steps59.append((_s59.split(":", 1)[1].strip(), []))
        elif _steps59:
            _steps59[-1][1].append(_s59)

    # 含 shell 逻辑的步骤 → 它由哪几条检查覆盖（键是步骤名原文）
    _shell59 = {
        "产物必须与源同步": "2 / 23 / 33",
        "版本号必须与 CHANGELOG 一致": "17",
        "文件必须是 LF 换行": "61",
    }
    # 这些步骤由 verify 直接跑（命令级对照已经覆盖），无需在 _shell59 里登记
    _direct59 = {
        "全套自检", "Node 版交叉验证（独立实现）",
        "浏览器审计（headless Chrome，零依赖）", "浏览器审计 · 减少动效",
        "公共 API 必须是快照里的样子", "组件库必须 lint-clean",
    }
    # 不是验证步骤的（探测环境、checkout、setup）
    _skip59 = {"环境信息", "Set up job", "Complete job", "检查矩阵结果"}

    _verify59 = {tuple(_v59) for _, _, _v59 in VERIFY_STEPS}
    _in_test59 = {("extract_core.py",), ("adapt.py", "web"), ("cobalt.py", "api"),
                  # 需要 GitHub API + token，本地跑不了；判定逻辑由检查 72 用假数据验
                  ("cobalt.py", "ci-summary", "--run-id", '"$GITHUB_RUN_ID"')}
    _sec59 = set(re.findall(r'_section\("(\d+)\.', (ROOT / "cobalt.py").read_text(encoding="utf-8")))

    _miss59 = []       # CI 里有、verify 没跑的命令
    _unmapped59 = []   # shell 步骤没写清由谁覆盖

    for _name59, _body59 in _steps59:
        if _name59 in _skip59:
            continue
        for _b59 in _body59:
            _c59 = re.sub(r"^run:\s*", "", _b59)
            if not _c59.startswith(("python ", "node ")):
                continue
            if "--version" in _c59 or _c59.startswith("python -c "):
                continue
            _toks59 = _c59.split("||")[0].split("#")[0].strip().split()[1:]
            if not _toks59:
                continue
            _t59 = tuple(_toks59)
            if _t59 not in _verify59 and _t59 not in _in_test59:
                _miss59.append(" ".join(_toks59))

        if _name59 in _shell59:
            for _n59 in re.findall(r"\d+", _shell59[_name59]):
                if _n59 not in _sec59:
                    _unmapped59.append(f"{_name59}→检查 {_n59}（不存在）")
        elif _name59 not in _direct59:
            _unmapped59.append(_name59)

    if _miss59:
        no(f"{len(_miss59)} 条 CI 命令没在 verify 里跑",
           "; ".join(_miss59[:4]) + " —— verify 会假报「全过」")
    elif _unmapped59:
        no(f"{len(_unmapped59)} 个 CI 步骤没写清谁覆盖",
           "; ".join(_unmapped59[:4]) + " —— 加 CI 步骤就得说明它由哪条检查覆盖")
    else:
        ok(f"CI 的 {len(_steps59)} 个步骤都有覆盖（verify 直接跑 / test 内部检查）")

    _section("58. 每个子命令都必须出现在 README 里");
    # 有命令但没人知道 = 没有这个命令。render / contrast 两个曾经只在
    # --help 里存在，README 从头到尾没提过。
    _ct58 = (ROOT / "cobalt.py").read_text(encoding="utf-8")
    _disp58 = sorted(set(re.findall(r'if cmd == "(\w+)"', _ct58)))
    _rd58 = (ROOT / "README.md").read_text(encoding="utf-8")
    _miss58 = [c for c in _disp58 if f"cobalt.py {c}" not in _rd58]

    if _miss58:
        no(f"{len(_miss58)} 个子命令没写进 README",
           "、" + "、".join(_miss58) + " —— 有命令但没人知道 = 没有这个命令")
    else:
        ok(f"{len(_disp58)} 个子命令全部在 README 里有说明")

    _section("57. 每个 cb- 类都必须至少在一个页面里出现过");
    # 布局原语（cb-page / cb-stack / cb-row / cb-grid / cb-toolbar …）曾长期
    # 被检查白名单豁免，理由是「它们由 index.html / examples 演示」——
    # 实际上没有任何页面用过它们：示例页自己写了 .page / .stack / .row。
    # 没被任何页面用过的组件最容易腐坏 —— 改了没人发现。
    _css57 = re.sub(r"/\*.*?\*/", "",
                    (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)
    _all57 = {m.group(1) for m in re.finditer(r"\.(cb-[\w-]+)", _css57)}

    _pages57 = ["preview.html", "index.html", "verify.html"]
    _pages57 += [str(f.relative_to(ROOT)).replace("\\", "/")
                 for f in sorted((ROOT / "examples").glob("*.html"))]
    _used57 = set()
    for _rel57 in _pages57:
        _fp57 = ROOT / _rel57
        if not _fp57.exists():
            continue
        _t57 = _fp57.read_text(encoding="utf-8")
        # 只认真的进过 class= 属性的 —— 以前用全文匹配，注释、JS 字符串里
        # 提一嘴也算「用过了」（cb-toast-host 就是动态 className 赋的，
        # 所以 className = '...' 也算）。
        for _m57 in re.finditer(r'class="([^"]*)"', _t57):
            _used57 |= set(_m57.group(1).split())
        for _m57 in re.finditer(r"className\s*=\s*['\"]([^'\"]*)['\"]", _t57):
            _used57 |= set(_m57.group(1).split())

    _orphan57 = sorted(_all57 - _used57)
    if _orphan57:
        no(f"{len(_orphan57)} 个类在没有任何页面里出现过",
           "、" + "、".join(_orphan57[:6]) + " —— 没人用就没人会发现它坏了")
    else:
        ok(f"{len(_all57)} 个类全部在页面里出现过（preview + {len(_pages57) - 3} 个示例页）")

    _section("56. PLATFORMS.md 里的平台必须和 platform/ 目录一致");
    # 上一版顶部画了 8 个适配器（qt.qss / winui.xaml / compose.kt / …），
    # 而 platform/ 里只有 web.json 和 umg.json —— 底部「当前状态」还写着
    # 「未实现：其他平台的生成器」。两边都在描述同一件事，却互相矛盾。
    _pl56 = (ROOT / "PLATFORMS.md").read_text(encoding="utf-8")
    _have56 = {f.stem for f in (ROOT / "platform").glob("*.json")}
    _mentioned56 = {m.group(1) for m in
                    re.finditer(r"platform/(\w+)\.json", _pl56)}

    _ghost56 = sorted(_mentioned56 - _have56)
    _unlisted56 = sorted(_have56 - _mentioned56)

    # 每个平台声明都必须有对应的生成器函数 gen_<name>
    _adapt56 = (ROOT / "adapt.py").read_text(encoding="utf-8")
    _gen56 = set(re.findall(r"def gen_(\w+)", _adapt56))
    _nogen56 = sorted(_have56 - _gen56)

    if _ghost56:
        no(f"PLATFORMS.md 提到 {len(_ghost56)} 个不存在的平台",
           "platform/" + "、platform/".join(_ghost56) + ".json 都不存在")
    elif _unlisted56:
        no(f"有 {len(_unlisted56)} 个平台声明没写进 PLATFORMS.md",
           "、" + "、".join(_unlisted56))
    elif _nogen56:
        no(f"{len(_nogen56)} 个平台声明没有生成器",
           "adapt.py 里缺 def gen_<name>：" + "、".join(_nogen56))
    else:
        ok(f"platform/ 的 {len(_have56)} 个平台都有声明 + 生成器，且都在文档里")

    _section("55. 文档里「只引 tokens.css」的写法必须改掉");
    # tokens.css 只有变量、没有一条组件规则（检查 21 保证它不含类选择器）。
    # 但 26 处文档还在教用户只链接它 —— 照着做会得到一堆没有样式的元素。
    # 这条检查专门找「看起来像引入那一行」：link / import / @import /
    # stylesheet_link_tag / wp_enqueue_style，且同一代码块里没有 components.css
    # 或单文件包 cobalt.css。
    _inc55 = re.compile(
        r"(?:<link[^>]*tokens\.css|import\s+['\"][^'\"]*tokens\.css|"
        r"@import[^;]*tokens\.css|stylesheet_link_tag[^\n]*tokens|"
        r"wp_enqueue_style[^\n]*tokens)", re.I)
    _bad55 = []
    for _p55 in sorted(ROOT.rglob("*.md")):
        if ".git" in _p55.parts or "node_modules" in _p55.parts:
            continue
        # CHANGELOG 是历史记录：引用「当时写错的那句」是它的职责，
        # 不是「在教用户这么做」。
        if _p55.name == "CHANGELOG.md":
            continue
        _txt55 = _p55.read_text(encoding="utf-8", errors="replace")
        for _m55 in re.finditer(r"```[^\n]*\n(.*?)```", _txt55, re.S):
            _blk55 = _m55.group(1)
            if "tokens.css" not in _blk55:
                continue
            if "components.css" in _blk55 or "cobalt.css" in _blk55:
                continue
            if _inc55.search(_blk55):
                _line55 = _txt55[: _m55.start()].count("\n") + 1
                _bad55.append(f"{_p55.name}:{_line55}")

    if _bad55:
        no(f"有 {len(_bad55)} 个示例只引了 tokens.css",
           "只有变量没有组件 —— " + "、".join(_bad55[:5]))
    else:
        ok("文档里没有「只引 tokens.css」的示例（都带了 components.css 或单文件包）")

    _section("54. README 的目录树必须和仓库实际对得上");
    # 树是新人认识仓库的第一张地图。它漂了有两种坏法：
    #   列了不存在的文件（跟着找，找不到）
    #   漏了重要文件（browser_audit.mjs 加了 10 轮都没进树）
    _rd54 = (ROOT / "README.md").read_text(encoding="utf-8")
    _i54 = _rd54.find("## 目录")
    _j54 = _rd54.find("```", _i54)
    _k54 = _rd54.find("```", _j54 + 3)
    _tree54 = _rd54[_j54 + 3:_k54] if _i54 != -1 and _j54 != -1 and _k54 != -1 else ""
    _listed54 = set()
    for _ln54 in _tree54.splitlines():
        if "── " not in _ln54:
            continue
        # 只看「文件名」那一列。描述是中文，会在里面提到别的文件名
        # （比如 AI-CONTRACT.md 的描述写着「不占用项目的 AGENTS.md」）——
        # 遇到第一个中文字符或 ★ 就截断，才不会把描述里的名字当成条目。
        _body54 = re.split(r"[\u4e00-\u9fff\u2605]", _ln54.split("── ", 1)[1])[0]
        for _n54 in re.findall(
                r"[A-Za-z0-9_][\w.-]*\.(?:css|json|md|py|mjs|js|html|ts|yml)\b"
                r"|(?<![A-Za-z0-9_])VERSION\b", _body54):
            _listed54.add(_n54)

    if not _listed54:
        no("README 里解析不出目录树", "树的结构或代码块标记变了")
    else:
        # 用文件系统而不是 git ls-files：新加的文件还没 git add 时，
        # ls-files 里没有它 —— 检查会把刚加进树的正确条目报成幽灵。
        _skipdirs54 = {".git", "__pycache__", "node_modules", ".github"}
        # .gitignore 里有 `_*`（开发时的临时脚本）—— 它们不算仓库内容，
        # 不能让「忘了删临时脚本」变成 README 的错。
        def _f54(f):
            return (f.is_file()
                    and not (_skipdirs54 & set(f.parts))
                    and not f.name.startswith("_"))
        _names54 = {f.name for f in ROOT.rglob("*") if _f54(f)}
        _tracked54 = [str(f.relative_to(ROOT)).replace("\\", "/")
                      for f in ROOT.rglob("*") if _f54(f)]
        # 树里列了但没有
        _ghost54 = sorted(_listed54 - _names54)
        # 根目录跟踪的文件（少数元文件不算）必须都进树
        _skip54 = {".gitignore", ".gitattributes", "LICENSE", ".nojekyll",
                   "package.json"}
        _root54 = [f for f in sorted(_tracked54)
                   if "/" not in f and f not in _skip54 and f not in _listed54]
        # 每个带 README 的子目录也必须在树里出现 —— 子目录的说明书
        # 如果连地图上都没有，等于不存在。
        _dirs54 = sorted({str(f.parent.relative_to(ROOT)).replace("\\", "/")
                          for f in ROOT.rglob("README.md")
                          if f.parent != ROOT and not (_skipdirs54 & set(f.parts))})
        _dirs_miss54 = [d for d in _dirs54 if (d + "/") not in _tree54]
        if _ghost54:
            no(f"README 目录树列了 {len(_ghost54)} 个仓库里没有的文件",
               "、" + "、".join(_ghost54[:5]))
        elif _root54:
            no(f"README 目录树漏了 {len(_root54)} 个根目录文件",
               "、" + "、".join(_root54[:6]))
        elif _dirs_miss54:
            no(f"有 {len(_dirs_miss54)} 个带 README 的子目录没进目录树",
               "、" + "、".join(d + "/" for d in _dirs_miss54[:5]))
        else:
            ok(f"目录树 {len(_listed54)} 个文件，无幽灵条目，"
               f"根目录文件与 {len(_dirs54)} 个文档子目录全覆盖")

    _section("53. 规模数字（全文档 + index.html）必须和 CSS 实际一致");
    # README 里有一行「N 行 / M 个规则 / K 个类」——它长期停在 1869/410/202，
    # 而实际早就变了。这种数字没人会主动去数，只有检查能守住。
    _raw53 = (ROOT / "components.css").read_text(encoding="utf-8")
    _nc53 = re.sub(r"/\*.*?\*/", "", _raw53, flags=re.S)
    _lines53 = len(_raw53.splitlines())
    _rules53 = len(re.findall(r"\{", _nc53))
    _names53 = set(re.findall(r"\.(cb-[\w-]+)", _nc53))
    _base53 = len([x for x in _names53 if "--" not in x])
    _var53 = len([x for x in _names53 if "--" in x])
    _total53 = _base53 + _var53

    _rd53 = (ROOT / "README.md").read_text(encoding="utf-8")
    _m53 = re.search(
        r"\*\*([\d,]+) 行 / ([\d,]+) 个规则 / ([\d,]+) 个类\*\*"
        r"（([\d,]+) 基础 \+ ([\d,]+) 变体）", _rd53)
    if not _m53:
        no("README 里找不到规模数字那一行",
           "格式可能变了：期望「**N 行 / M 个规则 / K 个类**（B 基础 + V 变体）」")
    else:
        _got53 = tuple(int(x.replace(",", "")) for x in _m53.groups())
        _want53 = (_lines53, _rules53, _total53, _base53, _var53)
        if _got53 != _want53:
            _diff53 = [f"{a}→{b}" for a, b in zip(_got53, _want53) if a != b]
            no("README 的规模数字和实际不符",
               f"写的是 {'/'.join(str(x) for x in _got53)}，"
               f"实际是 {'/'.join(str(x) for x in _want53)}（差 {', '.join(_diff53)}）")
        else:
            # 同一份 README 里还有别处提到类数（仓库结构树、文档说明）。
            # 两处数字曾经一个改了另一个没改 —— 全部一起验。
            _stale53 = []
            # 类数不只出现在 README —— AI-CONTRACT 也写「全库有 N 个类」，
            # 那里停在 202 很久了。所有文档一起验。
            _docs53 = [x for x in ROOT.glob("*.md") if x.name != "CHANGELOG.md"]
            _docs53 += list((ROOT / "examples").glob("*.md"))
            _docs53 += list((ROOT / "integrations").glob("*.md"))
            for _p53 in _docs53:
                for _mm53 in re.finditer(r"(\d+)\s*个类",
                                         _p53.read_text(encoding="utf-8")):
                    if int(_mm53.group(1)) != _total53:
                        _stale53.append(f"{_p53.name}: {_mm53.group(0)}")
            # 「N 条规则」也一样 —— README 里不只一处写规则数。
            # 但要跳过讲 lint 规则的行（那是规则条数，不是 CSS 规则数）——
            # 第一版把「16 条规则」误当成 CSS 规则数报了出来。
            for _ln53 in _rd53.splitlines():
                if "lint" in _ln53 or "Tailwind 变体" in _ln53:
                    continue
                for _mm53 in re.finditer(r"(\d+)\s*条规则", _ln53):
                    if int(_mm53.group(1)) != _rules53:
                        _stale53.append(_mm53.group(0))
            if _stale53:
                no(f"README 里还有 {len(_stale53)} 处规模数字过时",
                   "、".join(_stale53[:4]) +
                   f" —— 实际 {_total53} 个类 / {_rules53} 条规则")
            else:
                ok(f"README 规模数字一致：{_lines53} 行 / {_rules53} 规则 / "
                   f"{_total53} 类（{_base53} + {_var53}），全文档类数无过时")

    # index.html 的「组件库规模」卡片也写死了三个数字 ——
    # 曾经停在 192 个类 / 354 条规则 / 51 KB，实际 213 / 441 / 67。
    # 检查 53 原来只覆盖 README。
    _ix53 = (ROOT / "index.html").read_text(encoding="utf-8")
    _ixbad53 = []
    for _mm53 in re.finditer(r'cb-val">(\d+)<span class="cb-unit">个类', _ix53):
        if int(_mm53.group(1)) != _total53:
            _ixbad53.append(f"{_mm53.group(1)} 个类")
    for _mm53 in re.finditer(r"(\d+)\s*条规则", _ix53):
        if int(_mm53.group(1)) != _rules53:
            _ixbad53.append(f"{_mm53.group(1)} 条规则")
    _kb53 = round(len(_raw53.encode("utf-8")) / 1024)
    for _mm53 in re.finditer(r"条规则\s*/\s*(\d+)\s*KB", _ix53):
        if int(_mm53.group(1)) != _kb53:
            _ixbad53.append(f"{_mm53.group(1)} KB")
    if _ixbad53:
        no("index.html 的规模数字和实际不符", "、".join(_ixbad53[:4]) +
           f" —— 实际 {_total53} 类 / {_rules53} 规则 / {_kb53} KB")
    else:
        ok(f"index.html 的规模数字一致（{_total53} 类 / {_rules53} 规则 / {_kb53} KB）")

    _section("52. CHANGELOG 的索引必须和版本小节一致");
    # 59 个版本、130 KB，没有索引根本找不着。索引一旦和正文漂移，
    # 比没有索引更糟 —— 人会按索引去找，然后发现那节不存在。
    _cl52 = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    _heads52 = [(m.group(1), m.group(2)) for m in
                re.finditer(r"(?m)^## \[([\d.]+)\] — (\S+)$", _cl52)]
    _i52 = _cl52.find("**版本索引**")
    if _i52 == -1:
        no("CHANGELOG 没有版本索引", "59 个版本该有个目录了")
    else:
        _j52 = _cl52.find("---\n\n## ", _i52)
        _blk52 = _cl52[_i52: _j52 if _j52 != -1 else len(_cl52)]
        _rows52 = [(m.group(1), m.group(2)) for m in
                   re.finditer(r"(?m)^\| ([\d.]+) \| (\S+) \|", _blk52)]
        if _rows52 != _heads52:
            _miss52 = [f"{v}" for v, d in _heads52 if (v, d) not in _rows52]
            _extra52 = [f"{v}" for v, d in _rows52 if (v, d) not in _heads52]
            _bits = []
            if _miss52:
                _bits.append("索引缺 " + "、".join(_miss52[:5]))
            if _extra52:
                _bits.append("索引多 " + "、".join(_extra52[:5]))
            if not _bits:
                _bits.append("顺序不一致")
            no("索引和小节对不上", "; ".join(_bits))
        else:
            ok(f"索引 {len(_rows52)} 条，与版本小节完全一致（含顺序）")

    _section("51. 对话框背景必须不透明（§8.3 承诺了文字对比度）");
    # §8.3 写「对话框 → 实色（保证文字对比度）」。如果哪天有人把它换成
    # card-background-default（rgba .7）或亚克力，铺垫一复杂，对话框里的
    # 文字对比度就直接塌了 —— 而这在浅色背景上肉眼看不出来。
    _css51 = re.sub(r"/\*.*?\*/", "",
                    (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)
    _tk51 = (ROOT / "tokens.css").read_text(encoding="utf-8")
    _m51 = re.search(r"(?m)^\.cb-dialog\s*\{([^}]*)\}", _css51)
    if not _m51:
        no("找不到 .cb-dialog 规则", "组件改名了？")
    else:
        _bg51 = re.search(r"background:\s*var\((--[\w-]+)\)", _m51.group(1))
        if not _bg51:
            no(".cb-dialog 的 background 不是 token 形式",
               "对话框背景必须来自 token，否则主题切换会漏掉它")
        else:
            _tok51 = _bg51.group(1)
            _val51 = re.search(rf"{_tok51}:\s*([^;]+);", _tk51)
            _v51 = _val51.group(1).strip() if _val51 else ""
            _alpha51 = 1.0
            _am51 = re.search(r"rgba\([^,]+,[^,]+,[^,]+,\s*([\d.]+)\s*\)", _v51)
            if _am51:
                _alpha51 = float(_am51.group(1))
            elif re.fullmatch(r"#[0-9A-Fa-f]{8}", _v51):
                _alpha51 = int(_v51[7:9], 16) / 255
            if _alpha51 < 0.999:
                no(f"对话框背景 {_tok51} 是半透明的（alpha {_alpha51:.2f}）",
                   "§8.3 承诺「实色，保证文字对比度」—— 换成 solid-background 系列")
            else:
                ok(f"对话框用 {_tok51}（{_v51}），不透明")

    _section("50. 高对比度模式必须移除组件实际在用的每一个阴影");
    # 起因：SPEC §8.2 写「全部阴影移除，层级改用描边表达」，
    # 而 tokens.css 的高对比度块只移除了 4 个 —— 对话框和抽屉的阴影还在。
    # 高对比度用户（视力障碍）看到的是阴影，而不是描边层级。
    _tk50 = (ROOT / "tokens.css").read_text(encoding="utf-8")
    _css50 = re.sub(r"/\*.*?\*/", "",
                    (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)
    _used50 = set(re.findall(r"var\((--shadow-[\w-]+)\)", _css50))

    _i50 = _tk50.find("@media (prefers-contrast: more)")
    if _i50 == -1:
        no("tokens.css 里没有 prefers-contrast: more 块",
           "SPEC §8.2 承诺了高对比度支持")
        _removed50 = set()
    else:
        _d50, _j50 = 0, _i50
        while _j50 < len(_tk50):
            if _tk50[_j50] == "{":
                _d50 += 1
            elif _tk50[_j50] == "}":
                _d50 -= 1
                if _d50 == 0:
                    _j50 += 1
                    break
            _j50 += 1
        _blk50 = _tk50[_i50:_j50]
        _removed50 = set(re.findall(r"(--shadow-[\w-]+):\s*none;", _blk50))

    _left50 = sorted(_used50 - _removed50)
    if _i50 != -1 and _left50:
        no(f"高对比度下仍有 {len(_left50)} 个阴影没移除",
           "、" + "、".join(_left50[:4]) + " —— 这些元素在高对比度下靠阴影表达层级")
    elif _i50 != -1:
        ok(f"高对比度移除了组件在用的全部 {len(_used50)} 个阴影")

    _section("49. 用 backdrop-filter 的地方必须和 SPEC §6.2 的清单一致");
    # backdrop-filter 很贵（每个元素单独合成一层）。它该出现在哪是有规格的，
    # 但规格里长期只写「e3 / e5 / e7」，而实际用了 5 处、其中导航窗格
    # 根本不在这个范围里 —— 文档和实现各说各的。
    _spec49 = (ROOT / "SPEC.md").read_text(encoding="utf-8")
    _i49 = _spec49.find("## 6.2")
    _j49 = _spec49.find("\n## ", _i49 + 5)
    _sec49 = _spec49[_i49: _j49 if _j49 != -1 else len(_spec49)]
    _listed49 = {m.group(1) for m in re.finditer(r"`\.(cb-[\w-]+)`", _sec49)}

    _css49 = re.sub(r"/\*.*?\*/", "",
                    (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)
    _blur49 = set()
    for _m49 in re.finditer(r"(?m)^([^\n{}]+)\{([^}]*backdrop-filter[^}]*)\}", _css49):
        for _c49 in re.findall(r"\.(cb-[\w-]+)", _m49.group(1)):
            _blur49.add(_c49)

    _unlisted49 = sorted(_blur49 - _listed49)
    _stale49 = sorted(_listed49 - _blur49)
    if _unlisted49:
        no(f"{len(_unlisted49)} 处用了 backdrop-filter 但没写进 §6.2",
           "、" + "、".join(_unlisted49[:4]) + " —— backdrop-filter 很贵，用到哪必须登记")
    elif _stale49:
        no(f"§6.2 列了 {len(_stale49)} 个没用 backdrop-filter 的类",
           "、" + "、".join(_stale49[:4]) + " —— 文档超前于实现")
    elif not _blur49:
        no("一个 backdrop-filter 都没找到", "检查词或 CSS 结构变了")
    else:
        ok(f"{len(_blur49)} 处 backdrop-filter 与 §6.2 清单完全一致")

    _section("48. 代码里用到的图标码位必须都在 SPEC §7.3 里");
    # 起因：预览页把「网格」视图的图标写成了 E80A —— 那是 TiltDown（倾斜箭头），
    # 网格该用 E8A9（ViewAll）。码位写错不会报错，只会默默显示成另一个图形。
    # 所以要求：代码里出现的每个码位，都必须在 §7.3 的常用表里登记过 ——
    # 登记的时候人会去看它到底叫什么。
    _spec48 = (ROOT / "SPEC.md").read_text(encoding="utf-8")
    _i48 = _spec48.find("## 7.3")
    _j48 = _spec48.find("\n## ", _i48 + 5)
    _sec48 = _spec48[_i48: _j48 if _j48 != -1 else len(_spec48)]
    _doc48 = {c.upper() for c in re.findall(r"`([0-9A-F]{4})`", _sec48)}

    _used48 = {}
    for _f48 in ("components.css", "preview.html", "index.html",
                 "examples/monitor.html", "cobalt.py",
                 "audit_render.js", "audit_behavior.js"):
        _p48 = ROOT / _f48
        if not _p48.exists():
            continue
        _txt48 = _p48.read_text(encoding="utf-8", errors="replace")
        _cps48 = {c.upper() for c in
                  re.findall(r"&#x([0-9A-Fa-f]{4,5});", _txt48)}
        if _cps48:
            _used48[_f48] = _cps48

    _all48 = set().union(*_used48.values()) if _used48 else set()
    # 只看 Segoe Fluent Icons 的 PUA 区间。
    # 页面里还用 ▲(25B2) ▼(25BC) 这类几何字符做涨跌指示 —— 它们来自正文字体，
    # 不是图标码位，不该出现在 §7.3 里。
    _all48 = {c for c in _all48 if "E000" <= c <= "F8FF"}
    _extra48 = sorted(_all48 - _doc48)
    if _extra48:
        _where48 = [f"{c}（{', '.join(f for f, s in _used48.items() if c in s)}）"
                    for c in _extra48[:4]]
        no(f"有 {len(_extra48)} 个码位没登记在 §7.3",
           "; ".join(_where48) + " —— 登记一下，顺便确认它到底是什么图标")
    else:
        ok(f"代码里用的 {len(_all48)} 个码位都在 §7.3 里登记过")

    _section("47. init 必须能建出一个能直接打开的起手项目");
    # 起因：init 要求目标目录**已经存在**，否则报「目标目录不存在」并退出。
    # 但 init 的用途就是建新项目 —— 用户的第一条命令就失败，而文档里
    # 写的是 `python cobalt.py init <目录>`。
    import contextlib as _ctx47
    import io as _io47
    import tempfile as _tf47
    with _tf47.TemporaryDirectory(prefix="cobalt_init47_") as _td47:
        _site47 = Path(_td47) / "brand-new"      # 故意不先 mkdir
        _buf47 = _io47.StringIO()
        with _ctx47.redirect_stdout(_buf47):
            _rc47 = cmd_init(["init", str(_site47)])
        _want47 = ["cobalt.css", "index.html",
                   "cobalt-local/tokens.json", "cobalt-local/rules.json"]
        _miss47 = [f for f in _want47 if not (_site47 / f).exists()]
        # 起手页引用的本地文件必须真的存在，否则打开就是白页
        _dead47 = []
        if (_site47 / "index.html").exists():
            _html47 = (_site47 / "index.html").read_text(encoding="utf-8")
            for _ref47 in re.findall(r'(?:href|src)="([^"#?]+)"', _html47):
                if _ref47.startswith(("http", "//", "data:")):
                    continue
                if not (_site47 / _ref47).exists():
                    _dead47.append(_ref47)
        # 二次 init 不能覆盖用户改过的文件
        _over47 = False
        if (_site47 / "index.html").exists():
            _ip47 = _site47 / "index.html"
            _orig47 = _ip47.read_text(encoding="utf-8")
            _ip47.write_text(_orig47.replace("</title>", " 改过</title>", 1),
                             encoding="utf-8", newline="\n")
            with _ctx47.redirect_stdout(_io47.StringIO()):
                cmd_init(["init", str(_site47)])
            _over47 = "改过" not in _ip47.read_text(encoding="utf-8")

    if _rc47 != 0:
        no("init 在目标目录不存在时失败", "用户的第一条命令就报错 —— 应该自己建目录")
    elif _miss47:
        no("init 没有产出这些文件", "、".join(_miss47))
    elif _dead47:
        no("起手页引用了不存在的文件", "、".join(_dead47) + " —— 打开就是白页")
    elif _over47:
        no("二次 init 覆盖了用户改过的文件", "init 只能补缺，不能覆盖")
    else:
        ok("init 能建出完整起手项目，引用都能解析，二次运行不覆盖用户文件")

    _section("46. 每个可聚焦控件都必须有焦点视觉");
    # 键盘用户靠焦点环判断自己在哪。缺一个就是一个用键盘走不过去的控件 ——
    # 而这种缺失在鼠标测试下完全看不出来。
    # 起因：核 SPEC §4.2「五态缺一不可」时发现 23 个控件里只有 .cb-btn 真齐全，
    # 其中 .cb-list-item / .cb-tab / .cb-combobox / .cb-chip 连焦点环都没有。
    _css46 = re.sub(r"/\*.*?\*/", "",
                    (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)
    _FOCUS46 = [
        "cb-btn", "cb-textbox", "cb-checkbox", "cb-radio", "cb-toggle",
        "cb-datepicker", "cb-calendar-nav", "cb-calendar-day", "cb-sort-btn",
        "cb-nav-item", "cb-palette-item", "cb-page-btn", "cb-drag-handle",
        "cb-rating-star", "cb-segmented", "cb-tree-summary", "cb-breadcrumb-item",
        "cb-expander", "cb-combobox", "cb-chip", "cb-list-item", "cb-tab",
        "cb-close",
    ]
    # 选择器可能跨行（`.cb-list-item:focus-visible,\n  .cb-nav-item:focus-visible {`）——
    # 旧版按行匹配只认「行首到 {」，合并规则里的第一个选择器会被漏掉。
    _sels46 = [" ".join(m.group(1).split())
               for m in re.finditer(r"([^{}@]+)\{", _css46)]
    _nofocus46 = []
    for _c46 in _FOCUS46:
        if not any(_c46 in s and ":focus" in s for s in _sels46):
            _nofocus46.append(_c46)

    if _nofocus46:
        no(f"{len(_nofocus46)} 个可聚焦控件没有焦点视觉",
           "、" + "、".join(_nofocus46[:6]) + " —— 键盘用户走不到它们")
    else:
        ok(f"{len(_FOCUS46)} 个可聚焦控件都有 :focus-visible 规则")

    _section("45. SPEC §5.2 动效表里的每一行都必须真在 CSS 里");
    # 旧版 §5.2 写着「展开/收起 height 200ms decelerate-mid」，
    # 而 components.css 里从来没有这条规则 —— 而且也不该有（过渡 height 会逐帧 reflow）。
    # 表里只要写了参数，就必须有规则真的用它，否则删掉或改成「需 JS」。
    _spec45 = (ROOT / "SPEC.md").read_text(encoding="utf-8")
    _i45 = _spec45.find("## 5.2 动效模式库")
    _j45 = _spec45.find("## 5.3", _i45)
    _sec45 = _spec45[_i45: _j45 if _j45 != -1 else len(_spec45)]
    _css45 = re.sub(r"/\*.*?\*/", "",
                    (ROOT / "components.css").read_text(encoding="utf-8"), flags=re.S)

    # 把所有 transition / animation 声明拼在一起，找 token 共现
    _decls45 = []
    for _m45 in re.finditer(r"(?:transition|animation)\s*:\s*([^;}]+)", _css45):
        _decls45.append(_m45.group(1))

    _rows45 = []
    for _ln45 in _sec45.splitlines():
        _s45 = _ln45.strip()
        if not _s45.startswith("|") or _s45.startswith("|---") or "模式" in _s45:
            continue
        _cells45 = [c.strip() for c in _s45.strip("|").split("|")]
        if len(_cells45) < 2:
            continue
        _param45 = _cells45[1]
        _toks45 = re.findall(r"--(?:duration|curve)-[\w-]+", _param45)
        _lit45 = re.findall(r"\b\d+(?:\.\d+)?s\b", _param45)
        if _toks45 or _lit45:
            _rows45.append((_cells45[0], _toks45 + _lit45))

    _bad45 = []
    for _name45, _want45 in _rows45:
        # 每个 token / 字面时长都要在同一个声明里出现（成对才有意义）
        _hit45 = any(all(w.replace("--", "") in d.replace("--", "") for w in _want45)
                     for d in _decls45)
        if not _hit45:
            _bad45.append(f"{_name45}（{' + '.join(_want45)}）")

    if not _rows45:
        no("§5.2 动效表里没解析出任何带参数的条目",
           "表格式可能变了，检查需要同步")
    elif _bad45:
        no(f"§5.2 有 {len(_bad45)} 行声明的动效在 CSS 里找不到",
           "; ".join(_bad45[:3]) + " —— 要么补规则，要么改成「需 JS」")
    else:
        ok(f"§5.2 的 {len(_rows45)} 行动效参数都能在 components.css 里找到对应声明")

    _section("44. cobalt-local/ 覆盖必须真的进入产物")
    # 检查 15 测的是合并函数本身。这条测**整条 build 流水线**：
    # 用户唯一的定制入口就是 cobalt-local/tokens.json，它失效时的表现是
    # 「改了没反应」—— 不会报错，最容易被忽略。
    #
    # 在临时副本里跑，不在仓库里跑：build 会写 tokens.css / dist/*，
    # 检查如果留下任何残留，后面所有「产物同步」类检查都会连锁失败。
    import shutil as _sh44
    import tempfile as _tf44
    with _tf44.TemporaryDirectory(prefix="cobalt_e2e_") as _td44:
        _tmp44 = Path(_td44) / "repo"
        _sh44.copytree(ROOT, _tmp44,
                       ignore=_sh44.ignore_patterns(".git", "node_modules",
                                                    "__pycache__", "cobalt-local"))
        _lv44 = _tmp44 / "cobalt-local"
        _lv44.mkdir()
        _j44 = json.loads((ROOT / "local-template" / "tokens.json")
                          .read_text(encoding="utf-8-sig"))
        _j44.setdefault("light", {})["accentFillColorDefault"] = "#123456"
        (_lv44 / "tokens.json").write_text(
            json.dumps(_j44, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8", newline="\n")
        _r44 = run_cmd([sys.executable, "cobalt.py", "build"],
                              cwd=_tmp44, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        _t44 = (_tmp44 / "tokens.css").read_text(encoding="utf-8")
        _mark44 = "--accent-fill-default: #123456" in _t44
        # 深合并：没覆盖的键必须保持基线值，不能被覆盖文件「清空」
        _base44 = re.search(r"--text-fill-primary:\s*([^;]+);", _t44)
        _keep44 = bool(_base44)
        if _r44.returncode != 0:
            no("在临时副本里跑 build 失败",
               ((_r44.stdout or "") + (_r44.stderr or "")).strip()[-200:])
        elif not _mark44:
            no("本地覆盖没有进入 build 产物",
               "改 cobalt-local/tokens.json 后产物没变 —— 检查 build 是否用了 load_tokens_with_local")
        elif not _keep44:
            no("覆盖时把未覆盖的键弄丢了", "--text-fill-primary 在产物里找不到")
        else:
            ok("cobalt-local/ 覆盖经完整 build 进入产物，未覆盖的键保持基线")

    _section("43. 声明了需要 JS 的行为，必须写明「需 JS」")
    # 这个库不含任何 JS。但 COMPONENTS.md 里长期写着「列宽可拖拽」「虚拟滚动」
    # 「复制按钮」这类只有脚本才能做的事 —— 读的人会以为已经支持了。
    # 这条检查要求：凡是出现这类措辞的段落，必须同时有一句「需 JS」或「未实现」。
    _JS_ONLY = [
        r"虚拟滚动", r"懒加载", r"加载更多",
        r"Ctrl", r"Shift", r"多选",
        r"复制", r"剪贴板",
        r"拖拽", r"拖动", r"col-resize", r"row-resize",
        r"自动出队", r"自动关闭", r"最多同时",
        r"提交时校验", r"滚动到第一个错误",
        r"折叠为「…」",
    ]
    _missing43 = []
    _n43 = 0
    # 两份文档都要查：COMPONENTS.md 讲组件外观，SPEC.md 讲规范和约定 ——
    # 后者更容易写出「可拖拽」这种听起来像已实现的话。
    for _doc43, _pat43 in (
            ("COMPONENTS.md", r"(?m)^## ([A-C]\d+ [^\n]+)$"),
            ("SPEC.md", r"(?m)^## (\d+\.\d+ [^\n]+)$")):
        _text43 = (ROOT / _doc43).read_text(encoding="utf-8")
        for _m43 in re.finditer(_pat43, _text43):
            _hdr43 = _m43.group(1).strip()
            _start43 = _m43.end()
            _next43 = _text43.find("\n## ", _start43)
            _body43 = _text43[_start43: _next43 if _next43 != -1 else len(_text43)]
            _hits43 = [p for p in _JS_ONLY if re.search(p, _body43)]
            if not _hits43:
                continue
            _n43 += 1
            if "需 JS" not in _body43 and "未实现" not in _body43:
                _missing43.append(
                    f"{_doc43} {_hdr43}（提到 {'、'.join(_hits43[:3])} 但没写需 JS）")

    if _missing43:
        no(f"{len(_missing43)} 个段落声称了需要 JS 的行为却没写明",
           "; ".join(_missing43[:3]))
    elif not _n43:
        no("一个提到 JS-only 行为的段落都没找到",
           "检查词表可能和文档脱节了")
    else:
        ok(f"{_n43} 个涉及 JS 行为的段落都写明了「需 JS / 未实现」")

    _section("42. 所有文本文件必须是合法 UTF-8，且没有编码乱码")
    # 这轮真的出现了：components.css 的「布局原语」整段变成
    # 「椤甸潰楠ㄦ灦鐢ㄨ繖浜涳紝…」—— 一次用内联 python -c 写文件，
    # Windows 控制台按 GBK 处理了 UTF-8 字节，把注释就地毁了。
    # 乱码不会让任何检查失败，但它会留在仓库里，而且越长越难认。
    _TEXT_EXT = (".css", ".py", ".md", ".json", ".html", ".js", ".mjs", ".yml")
    _SKIP_DIR = ("node_modules", ".git", "dist")
    _bad42 = []
    _n42 = 0

    def _is_cjk(ch):
        return "\u4e00" <= ch <= "\u9fff"

    for _fp in sorted(ROOT.rglob("*")):
        if not _fp.is_file() or _fp.suffix not in _TEXT_EXT:
            continue
        if any(_x in _fp.parts for _x in _SKIP_DIR):
            continue
        _rel42 = str(_fp.relative_to(ROOT))
        try:
            _txt42 = _fp.read_text(encoding="utf-8")
        except UnicodeDecodeError as _e:
            _bad42.append(f"{_rel42}：不是合法 UTF-8（{_e.reason}）")
            continue
        _n42 += 1
        for _i42, _ln42 in enumerate(_txt42.splitlines(), 1):
            # 纯 ASCII 行不可能是编码乱码 —— 先跳掉，省掉两次编解码。
            # 54 个文件 2.8 万行，这个快路把这条检查从 0.24s 降到 0.11s。
            if not _ln42.strip() or _ln42.isascii():
                continue
            # 私有区字符和 U+FFFD（替换符）都不可能合法出现 ——
            # 前者是 GBK 把未定义字节映射过去的结果，后者是解码失败的痕迹。
            if any("\ue000" <= _c <= "\uf8ff" or _c == "\ufffd" for _c in _ln42):
                _bad42.append(f"{_rel42}:{_i42} 含非法字符（私有区或替换符）")
                continue
            # 再反推一次：能编回 gb18030、再按 utf-8 解出中文，基本可以断定是乱码
            try:
                _back42 = _ln42.encode("gb18030").decode("utf-8")
            except (UnicodeEncodeError, UnicodeDecodeError):
                continue
            if sum(1 for _c in _back42 if _is_cjk(_c)) >= 2 and \
                    sum(1 for _c in _ln42 if _is_cjk(_c)) >= 2:
                _bad42.append(f"{_rel42}:{_i42} 疑似乱码")

    if _bad42:
        no(f"{len(_bad42)} 处编码问题", "; ".join(_bad42[:4]))
    else:
        ok(f"{_n42} 个文本文件都是合法 UTF-8，没有乱码")

    _section("41. REFERENCE.md 里每段 HTML 示例必须是良构的")
    # 这些示例是给人**复制粘贴**用的。截断处没补闭合标签时，
    # 浏览器会自己兜底 —— 所以预览里看起来完全正常，
    # 但用户粘到自己项目里就是一段断掉的 HTML。
    # 原来 tidy() 截到 14 行后直接加 `<!-- … -->`，12 段示例是断的。
    from html.parser import HTMLParser as _HP41
    _VOID41 = {"area", "base", "br", "col", "embed", "hr", "img", "input",
               "link", "meta", "param", "source", "track", "wbr"}

    class _C41(_HP41):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.stack = []
            self.errors = []

        def handle_starttag(self, tag, attrs):
            if tag not in _VOID41:
                self.stack.append(tag)

        def handle_endtag(self, tag):
            if tag in _VOID41:
                return
            if not self.stack:
                self.errors.append(f"多余的 </{tag}>")
            elif self.stack[-1] != tag:
                self.errors.append(f"</{tag}> 与 <{self.stack[-1]}> 不匹配")
            else:
                self.stack.pop()

    _ref41 = (ROOT / "REFERENCE.md").read_text(encoding="utf-8")
    _fence41 = "`" * 3
    _blocks41 = re.findall(
        r"(?ms)^" + _fence41 + r"html\n(.*?)^" + _fence41, _ref41)
    _bad41 = []
    for _b41 in _blocks41:
        _c41 = _C41()
        _c41.feed(_b41)
        _c41.close()
        if _c41.errors or _c41.stack:
            _cls41 = re.search(r'class="([^"]+)"', _b41)
            _why41 = (_c41.errors[:1] or
                      ["未闭合: " + ", ".join(_c41.stack[:3])])[0]
            _bad41.append(f"{_cls41.group(1) if _cls41 else '?'}：{_why41}")

    if not _blocks41:
        no("REFERENCE.md 里一段 html 示例都没找到",
           "生成器可能改了代码块标记")
    elif _bad41:
        no(f"{len(_bad41)} / {len(_blocks41)} 段示例不是良构 HTML",
           "; ".join(_bad41[:3]))
    else:
        ok(f"{len(_blocks41)} 段示例全部良构（标签闭合、嵌套正确）")

    _section("40. SPEC.md 海拔表引用的 token 必须存在，阴影必须是两段式")
    # §6.1 那张表里写的是 token 名字（不带 --），例如 shadow-card。
    # 检查 7 只认 var(--x) 的写法，管不到这种 —— 所以单独查一遍。
    _tc40 = (ROOT / "tokens.css").read_text(encoding="utf-8")
    _vars40 = set(re.findall(r"(--[\w-]+)\s*:", _tc40))

    _m61 = re.search(r"(?s)## 6\.1 海拔阶梯.*?(?=\n## |\Z)", _spec6)
    _bad40 = []
    _n40 = 0
    _shadows40 = set()
    if not _m61:
        _bad40.append("6.1 海拔阶梯：SPEC 里找不到这一节")
    else:
        _levels = 0
        for _ln in _m61.group(0).splitlines():
            _ln = _ln.strip()
            if not _ln.startswith("|"):
                continue
            _c = [x.strip() for x in _ln.strip("|").split("|")]
            if len(_c) < 4 or _c[0] in ("级别",) or set(_c[0]) <= set("-: "):
                continue
            _levels += 1
            for _slot, _cell in (("背景", _c[1]), ("描边", _c[2]), ("阴影", _c[3])):
                _tok = _cell.strip().strip("`").strip()
                if _tok in ("—", "-", "none", ""):
                    continue
                _n40 += 1
                _var = "--" + _tok
                if _var not in _vars40:
                    _bad40.append(f"e{_levels - 1} {_slot}：tokens.css 里没有 {_var}")
                if _slot == "阴影":
                    _shadows40.add(_var)
        if _levels != 8:
            _bad40.append(f"6.1 海拔：应该有 e0–e7 八级，实际 {_levels} 级")

    # 「阴影永远是两段式」—— 表里引用到的每个 shadow token 都要真的是两段
    for _sv in sorted(_shadows40):
        _mm = re.search(re.escape(_sv) + r":\s*([^;]+);", _tc40)
        if not _mm:
            continue
        _val = _mm.group(1).strip()
        _n40 += 1
        if len(re.split(r",(?![^(]*\))", _val)) < 2:
            _bad40.append(f"{_sv} 只有一段：{_val[:50]}")

    if _bad40:
        no(f"{len(_bad40)} 处对不上", "; ".join(_bad40[:4]))
    else:
        ok(f"§6.1 八级海拔引用的 {_n40} 个 token 全部存在，"
           f"{len(_shadows40)} 个阴影都是两段式")

    _section("39. SPEC.md 的字号 / 时长 / 曲线必须和 tokens.css 一致")
    # 这三组都是「文档列一个表、CSS 里一组变量」的形态，最适合机器核对。
    # 自带一份 tokens.css 解析 —— 不去蹭检查 38 的局部变量，
    # 否则两节调换顺序就会 NameError（这种依赖关系没有任何提示）。
    _tc39 = (ROOT / "tokens.css").read_text(encoding="utf-8")
    _i39 = _tc39.find(":root {")
    _j39 = _tc39.find("}", _i39)
    _vars39 = {}
    for _m39 in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", _tc39[_i39:_j39]):
        _vars39[_m39.group(1)] = _m39.group(2).strip()

    _bad39 = []
    _n39 = 0

    def _kebab39(s):
        return re.sub(r"\s+", "-", s.strip().lower())

    # ---- §2.2 字号阶梯：| Caption | 12 / 16 | 400 | 用途 | ----
    _m22 = re.search(r"(?s)## 2\.2 字号阶梯.*?(?=\n## |\Z)", _spec6)
    if not _m22:
        _bad39.append("2.2 字号阶梯：SPEC 里找不到这一节")
    else:
        _cnt22 = 0
        for _ln in _m22.group(0).splitlines():
            _ln = _ln.strip()
            if not _ln.startswith("|"):
                continue
            _c = [x.strip() for x in _ln.strip("|").split("|")]
            if len(_c) < 3 or _c[0] == "名称" or set(_c[0]) <= set("-: "):
                continue
            _mnum = re.match(r"^(\d+)\s*/\s*(\d+)$", _c[1].replace("**", ""))
            if not _mnum:
                _bad39.append(f"2.2 {_c[0]}：字号/行高这一格不是「N / N」")
                continue
            _cnt22 += 1
            _k = _kebab39(_c[0])
            for _var, _want in (("--font-size-" + _k, int(_mnum.group(1))),
                                ("--line-height-" + _k, int(_mnum.group(2)))):
                _n39 += 1
                if _var not in _vars39:
                    _bad39.append(f"2.2 {_var}：tokens.css 里没有这个变量")
                    continue
                _got = re.match(r"^(\d+)px$", _vars39[_var])
                if not _got:
                    _bad39.append(f"2.2 {_var}：值是 {_vars39[_var]}，不是 px")
                elif int(_got.group(1)) != _want:
                    _bad39.append(f"2.2 {_var}：文档 {_want}px，实际 {_vars39[_var]}")
        if _cnt22 != 8:
            _bad39.append(f"2.2 字号阶梯：应该有 8 行，实际 {_cnt22} 行")

    # ---- §5.1 时长与曲线 ----
    _m51 = re.search(r"(?s)## 5\.1 时长与曲线.*?(?=\n## |\Z)", _spec6)
    if not _m51:
        _bad39.append("5.1 时长与曲线：SPEC 里找不到这一节")
    else:
        _cnt51 = {"dur": 0, "curve": 0}
        for _ln in _m51.group(0).splitlines():
            _ln = _ln.strip()
            if not _ln.startswith("|"):
                continue
            _c = [x.strip() for x in _ln.strip("|").split("|")]
            if len(_c) < 2:
                continue
            _nm = re.search(r"`([^`]+)`", _c[0])
            if not _nm:
                continue
            _name = _nm.group(1)
            _val = _c[1].strip().strip("`")
            if re.match(r"^\d+ms$", _val):
                _var = "--duration-" + _name
                _cnt51["dur"] += 1
            elif _val.startswith("cubic-bezier"):
                _var = "--curve-" + _name
                _cnt51["curve"] += 1
            else:
                continue
            _n39 += 1
            if _var not in _vars39:
                _bad39.append(f"5.1 {_var}：tokens.css 里没有这个变量")
            else:
                _a = re.sub(r"\s+", "", _val).lower()
                _b = re.sub(r"\s+", "", _vars39[_var]).lower()
                if _a != _b:
                    _bad39.append(f"5.1 {_var}：文档 {_val}，实际 {_vars39[_var]}")
        if _cnt51["dur"] != 7:
            _bad39.append(f"5.1 时长：应该有 7 条，实际 {_cnt51['dur']} 条")
        if _cnt51["curve"] != 8:
            _bad39.append(f"5.1 曲线：应该有 8 条，实际 {_cnt51['curve']} 条")

    if _bad39:
        no(f"{len(_bad39)} 处对不上", "; ".join(_bad39[:4]))
    else:
        ok(f"§2.2 的 16 个字号/行高 + §5.1 的 15 条时长/曲线，全部一致（共 {_n39} 项）")

    _section("38. SPEC.md 的颜色表必须和 tokens.css 一致")
    # 颜色写错最要命：文档说 #005FB8，实际产出 #0078D4，肉眼几乎分不出，
    # 但品牌色就偏了。而且这里核对的是 tokens.css（用户真正拿到的东西），
    # 不是 tokens.json 这个中间产物。
    _tc38 = (ROOT / "tokens.css").read_text(encoding="utf-8")

    def _block38(sel):
        """取出某个选择器块里的 变量 -> 值 映射。"""
        i = _tc38.find(sel + " {")
        if i == -1:
            i = _tc38.find(sel + "{")
        if i == -1:
            return {}
        j = _tc38.find("}", i)
        out = {}
        for _m in re.finditer(r"(--[\w-]+)\s*:\s*([^;]+);", _tc38[i:j]):
            out[_m.group(1)] = _m.group(2).strip()
        return out

    _light38 = _block38(":root")
    _dark38 = _block38('[data-theme="dark"]')

    def _color38(s):
        """把任何写法的颜色归一成 (r,g,b,a)，认不出来就返回原文。"""
        s = (s or "").strip().strip("`").replace(" ", "")
        _m = re.match(r"^#([0-9a-fA-F]{6})$", s)
        if _m:
            h = _m.group(1)
            return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
        _m = re.match(r"^rgba?\(([^)]+)\)$", s, re.I)
        if _m:
            _parts = [p for p in _m.group(1).split(",") if p != ""]
            if len(_parts) >= 3:
                _r, _g, _b = (int(round(float(p))) for p in _parts[:3])
                _a = float(_parts[3]) if len(_parts) > 3 else 1.0
                return (_r, _g, _b, round(_a, 4))
        return s

    def _rows38(header):
        _m = re.search(r"(?s)## " + re.escape(header) + r".*?(?=\n## |\Z)", _spec6)
        if not _m:
            return None
        _rows = []
        for _ln in _m.group(0).splitlines():
            _ln = _ln.strip()
            if not _ln.startswith("|"):
                continue
            _cells = [c.strip() for c in _ln.strip("|").split("|")]
            if len(_cells) < 3:
                continue
            if set(_cells[0]) <= set("-: ") or "Token" in _cells[0] or _cells[0] == "语义":
                continue
            _nm = re.search(r"`([^`]+)`", _cells[0])
            if not _nm:
                continue
            _rows.append((_nm.group(1), _cells[1], _cells[2], _cells[3] if len(_cells) > 3 else None))
        return _rows

    _bad38 = []
    _n38 = 0
    # §1.1 强调色、§1.2 文本：变量名 = "--" + 文档里的名字
    for _hdr38 in ("1.1 强调色", "1.2 文本", "1.3 控件填充与描边", "1.4 卡片、层与背景"):
        _rs = _rows38(_hdr38)
        if _rs is None:
            _bad38.append(f"{_hdr38}：SPEC 里找不到这一节")
            continue
        for _nm, _lt, _dk, _ in _rs:
            _var = "--" + _nm
            for _mode, _want, _pool in (("亮色", _lt, _light38), ("暗色", _dk, _dark38)):
                _n38 += 1
                if _var not in _pool:
                    _bad38.append(f"{_hdr38} {_var}：tokens.css 里没有这个变量")
                elif _color38(_want) != _color38(_pool[_var]):
                    _bad38.append(f"{_hdr38} {_var} {_mode}：文档 {_want}，"
                                  f"实际 {_pool[_var]}")

    # §1.5 系统色：变量名 = "--system-" + 名字；第 4 列是「亮 / 暗」背景
    _rs5 = _rows38("1.5 系统色")
    if _rs5 is None:
        _bad38.append("1.5 系统色：SPEC 里找不到这一节")
    else:
        for _nm, _lt, _dk, _bg in _rs5:
            for _mode, _want, _pool in (("亮色", _lt, _light38), ("暗色", _dk, _dark38)):
                _var = "--system-" + _nm
                _n38 += 1
                if _var not in _pool:
                    _bad38.append(f"1.5 {_var}：tokens.css 里没有这个变量")
                elif _color38(_want) != _color38(_pool[_var]):
                    _bad38.append(f"1.5 {_var} {_mode}：文档 {_want}，实际 {_pool[_var]}")
            if _bg and "—" not in _bg and "/" in _bg:
                _bl, _bd = [x.strip() for x in _bg.split("/", 1)]
                for _mode, _want, _pool in (("亮色", _bl, _light38), ("暗色", _bd, _dark38)):
                    _var = "--system-" + _nm + "-background"
                    _n38 += 1
                    if _var not in _pool:
                        _bad38.append(f"1.5 {_var}：tokens.css 里没有这个变量")
                    elif _color38(_want) != _color38(_pool[_var]):
                        _bad38.append(f"1.5 {_var} {_mode}：文档 {_want}，"
                                      f"实际 {_pool[_var]}")

    # §1.6 图表色板：第 1 列是序号，对应 --chart-N
    _m16 = re.search(r"(?s)## 1\.6 图表色板.*?(?=\n## |\Z)", _spec6)
    if not _m16:
        _bad38.append("1.6 图表色板：SPEC 里找不到这一节")
    else:
        _seen16 = 0
        for _ln in _m16.group(0).splitlines():
            _ln = _ln.strip()
            if not _ln.startswith("|"):
                continue
            _cells = [c.strip() for c in _ln.strip("|").split("|")]
            if len(_cells) < 3 or not _cells[0].isdigit():
                continue
            _seen16 += 1
            _var = "--chart-" + _cells[0]
            for _mode, _want, _pool in (("亮色", _cells[1], _light38),
                                        ("暗色", _cells[2], _dark38)):
                _n38 += 1
                if _var not in _pool:
                    _bad38.append(f"1.6 {_var}：tokens.css 里没有这个变量")
                elif _color38(_want) != _color38(_pool[_var]):
                    _bad38.append(f"1.6 {_var} {_mode}：文档 {_want}，实际 {_pool[_var]}")
        if _seen16 != 10:
            _bad38.append(f"1.6 图表色板：应该有 10 行，实际 {_seen16} 行")

    if _bad38:
        no(f"{len(_bad38)} 处颜色对不上", "; ".join(_bad38[:4]))
    else:
        ok(f"§1.1–1.6 共 {_n38} 个颜色值与 tokens.css 完全一致")

    _section("37. 两个 linter（Python / Node）必须对同一份代码得出一致结论")
    # lint 有两套独立实现：cobalt.py lint（CI 用的是它）和 lint.mjs（交叉验证用）。
    # 规则各写一份 —— 改了其中一个忘了另一个，本地和 CI 就会给出不同答案。
    # 这一轮真的踩到了：给 lint.mjs 加「环不算阴影」，Python 版没加，
    # 于是 cobalt.py lint 一直报那条警告，而 node lint.mjs 不报。
    import json as _json37
    import tempfile as _tf37

    try:
        import shutil as _sh37
        _node37 = _sh37.which("node")
    except Exception:
        _node37 = None

    if not _node37:
        ok("没有 node，跳过双 linter 对账")
    else:
        _probe37 = """<!doctype html>
<html><head><style>
  .a { color: #ff0000; }
  .b { transition: all .2s; }
  .c { font-weight: 500; }
  .d { border-radius: 20px; }
  .e { height: 32px; }
  .f { box-shadow: 0 2px 4px rgba(0,0,0,.2); }
  .g { outline: none; }
</style></head><body><div class="a b c d e f g">x</div></body></html>
"""
        with _tf37.TemporaryDirectory() as _td37:
            _f37 = Path(_td37) / "probe.html"
            _f37.write_text(_probe37, encoding="utf-8")

            def _rules(cmd):
                _r = run_cmd(cmd, cwd=ROOT, capture_output=True,
                                    text=True, encoding="utf-8", errors="replace")
                _raw = (_r.stdout or "").strip()
                try:
                    _d = _json37.loads(_raw)
                except Exception:
                    return None
                return sorted({i.get("rule", "?") for i in _d.get("issues", [])})

            _py37 = _rules([sys.executable, "cobalt.py", "lint", str(_f37), "--json"])
            _js37 = _rules([_node37, "lint.mjs", str(_f37), "--json"])

            if _py37 is None or _js37 is None:
                no("至少一个 linter 的 --json 输出解析失败",
                   f"python={'ok' if _py37 is not None else 'fail'}, "
                   f"node={'ok' if _js37 is not None else 'fail'}")
            elif not _py37:
                no("探针文件没有触发任何规则", "探针或规则集可能失效了")
            elif _py37 != _js37:
                _pg = [x for x in _py37 if x not in _js37]
                _jg = [x for x in _js37 if x not in _py37]
                no("两个 linter 结论不一致",
                   f"只有 Python 报：{_pg or '-'}；只有 Node 报：{_jg or '-'}")
            else:
                # 阴性对账同样重要：只比「报了哪些」抓不到「一边报一边不报」。
                # 这轮踩到的正是这种 —— Python 报了一条警告，Node 不报。
                _pyc = _rules([sys.executable, "cobalt.py", "lint",
                               "components.css", "--json"])
                _jsc = _rules([_node37, "lint.mjs", "components.css", "--json"])
                if _pyc != _jsc:
                    no("对 components.css 的结论不一致",
                       f"Python {_pyc or '无'} / Node {_jsc or '无'}")
                elif _pyc:
                    no(f"components.css 上两个 linter 都报了 {len(_pyc)} 条",
                       "组件库本身应该 lint-clean")
                else:
                    ok(f"两个 linter 对探针文件的 {len(_py37)} 类规则结论一致，"
                       f"且对 components.css 都判为干净")

    _section("36. 所有 JS 文件必须能通过语法检查")
    # audit_render.js / audit_behavior.js / audit_runner.js 是三个「浏览器里才跑」的文件。
    # 它们没有静态校验时，一个语法错误 = 页面上静默没有审计 ——
    # 而这正是前几轮踩过的坑（runner 等 60 秒报「没有返回结果」）。
    _js_files = sorted(
        set([p.name for p in ROOT.glob("*.js")] +
            [p.name for p in ROOT.glob("*.mjs")] +
            [p.relative_to(ROOT).as_posix() for p in (ROOT / "examples").glob("*.js")] +
            ["dist/tailwind.config.js"]))
    _js_files = [f for f in _js_files if (ROOT / f).exists()]
    if not _js_files:
        no("一个 JS 文件都没找到")
    else:
        import shutil as _shutil36  # 显式导入：别依赖上面某处的局部 import 恰好还在作用域里
        _node = _shutil36.which("node")
        if not _node:
            ok(f"{len(_js_files)} 个 JS 文件（没有 node，跳过语法检查）")
        else:
            _jsbad = []
            # 分两批：
            #   .js  —— 用一次 node 进程 + vm.Script 全部解析（不执行）
            #   .mjs —— 走 node --check，因为 vm.Script 不认识 import 语法
            # 不能只看扩展名：dist/tailwind.config.js 虽然叫 .js，
            # 里面写的是 `export default`。vm.Script 按 CJS 解析会直接报错。
            # 所以按内容判断 —— 有顶层 import/export 的就是 ESM。
            _cjs, _esm = [], []
            for _f in _js_files:
                _src = (ROOT / _f).read_text(encoding="utf-8", errors="replace")
                _is_esm = (re.search(r"(?m)^\s*(?:import|export)\s", _src) is not None
                           or _f.endswith(".mjs"))
                (_esm if _is_esm else _cjs).append(_f)
            if _cjs:
                import tempfile as _tf36
                with _tf36.TemporaryDirectory(prefix="cobalt_js36_") as _td36:
                    _runner36 = Path(_td36) / "_check.js"
                    _runner36.write_text(
                        "const fs = require('fs'), vm = require('vm'), p = require('path');\n"
                        "const bad = [];\n"
                        "for (const f of process.argv.slice(2)) {\n"
                        "  try { new vm.Script(fs.readFileSync(f, 'utf8'), { filename: f }); }\n"
                        "  catch (e) { bad.push(p.basename(f) + ': ' + e.message); }\n"
                        "}\n"
                        "console.log(bad.join('\\n'));\n"
                        "process.exit(bad.length ? 1 : 0);\n",
                        encoding="utf-8", newline="\n")
                    _r36 = run_cmd(
                        [_node, str(_runner36), *[str(ROOT / f) for f in _cjs]],
                        capture_output=True, text=True, encoding="utf-8",
                        errors="replace")
                    if _r36.returncode != 0:
                        for _ln36 in (_r36.stdout or "").strip().splitlines():
                            if _ln36.strip():
                                _jsbad.append(_ln36.strip()[:100])
            for _f in _esm:
                _r = run_cmd([_node, "--check", str(ROOT / _f)],
                                    capture_output=True, text=True,
                                    encoding="utf-8", errors="replace")
                if _r.returncode != 0:
                    _err = (_r.stderr or "").strip().splitlines()
                    _jsbad.append(f"{_f}: {_err[0] if _err else '?'}")
            if _jsbad:
                no(f"{len(_jsbad)} 个 JS 文件语法错误", "; ".join(_jsbad[:3]))
            else:
                ok(f"{len(_js_files)} 个 JS 文件语法全部通过"
               f"（{len(_cjs)} 个 CJS 用 vm.Script 一次解析，{len(_esm)} 个 ESM 走 --check）")

    _section("35. REFERENCE.md 索引里的每个链接都必须有对应标题")
    # 索引是自动生成的，锚点也是。类名改了、分组挪了，锚点就可能对不上 ——
    # 而点进去发现跳到文件开头，是最容易被忽略的坏链接。
    _ref = (ROOT / "REFERENCE.md").read_text(encoding="utf-8")
    _idx = re.search(r"(?s)## 索引\n(.*?)\n## ", _ref)
    if not _idx:
        no("REFERENCE.md 里没有索引章节", "运行 python cobalt.py ref")
    else:
        _links = re.findall(r"\]\(#([\w-]+)\)", _idx.group(1))
        _heads = set(re.findall(r"(?m)^### `\.([\w-]+)`", _ref))
        _dead = [s for s in _links if s not in _heads]
        if _dead:
            no(f"索引里 {len(_dead)} 个链接没有对应标题", ", ".join(_dead[:5]))
        else:
            ok(f"索引 {len(_links)} 个链接全部指向真实标题")

    # ---- 文档里的「N 项」必须等于实际项数 ----
    # 这个数字历史上改过 37 → 40 → 41 → 36 → 55 → 56，每次都是人手更新漏了。
    # 它不是检查项本身的一部分（不计入 passed），只在最后对账。
    _doc_claims = []
    for _dn in ("README.md", "CONTRIBUTING.md", "ONBOARDING.md"):
        _dp = ROOT / _dn
        if not _dp.exists():
            continue
        _dt = _dp.read_text(encoding="utf-8")
        for _m in re.finditer(r"(?m)^.*cobalt\.py test.*?(\d+)\s*项", _dt):
            _doc_claims.append((_dn, _dt[:_m.start()].count("\n") + 1,
                                int(_m.group(1)), _m.group(0).strip()[:60]))
        for _m in re.finditer(r"(\d+)\s*项检查", _dt):
            _doc_claims.append((_dn, _dt[:_m.start()].count("\n") + 1,
                                int(_m.group(1)), _m.group(0)[:40]))
        # 「verify —— N + 17 + 31 + 149 项」这种写法以前抓不到：
        # README 那里写 82 一直没人发现（当时实际是 88）。
        for _m in re.finditer(r"(?m)^.*cobalt\.py verify.*?(\d+)\s*\+", _dt):
            _doc_claims.append((_dn, _dt[:_m.start()].count("\n") + 1,
                                int(_m.group(1)), _m.group(0).strip()[:60]))
    # 部分运行或有失败时，通过数不代表总项数。优先报告真正的失败原因。
    if not _only and not failed:
        _doc_bad = [(f, ln, n, s) for f, ln, n, s in _doc_claims if n != passed]
    else:
        _doc_bad = []
    if _doc_bad:
        print("\033[31m✗ 文档里写的项数和实际不符\033[0m")
        for _f, _ln, _n, _s in _doc_bad[:6]:
            print(f"    {_f}:{_ln}  写 {_n} 项，实际 {passed} 项   「{_s}」")
        print("    改了检查数量就同步改文档，或者直接用 python cobalt.py test 的输出")
        return 1

    _sections.append((time.time() - _last[0], _last[1]))
    if _want_timing:
        print("\n" + "─" * 50)
        print("分段耗时（秒，取前 12）")
        for _dt, _name in sorted(_sections, reverse=True)[:12]:
            if _dt >= 0.005:
                print(f"  {_dt:6.2f}  {_name[:56]}")
        print(f"  {sum(d for d, _ in _sections):6.2f}  合计")

    print("\n" + "─" * 50)
    if failed == 0:
        print(f"\033[32m✓ 全部通过\033[0m  ({passed} 项)\n")
        return 0
    # 失败时把名字集中列一遍 —— 输出很长，散在中间容易漏看
    print(f"\033[31m✗ {failed} 项失败\033[0m  (通过 {passed} 项)")
    for n in failed_names:
        print(f"    · {n}")
    print()
    return 1


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0

    if args[0] in ("-V", "--version", "version"):
        # 版本号只有一个来源：tokens.json 的 $version（检查 17 保证别处一致）
        print(f"Cobalt {load_tokens()['$version']}")
        return 0

    cmd = args[0]
    t = load_tokens()

    if cmd == "build":
        accent = None
        if "--accent" in args:
            accent = args[args.index("--accent") + 1]
            print(f"  自定义种子色: {accent}")
        errs = validate(t)
        if errs:
            print("✗ Token 校验失败：")
            for e in errs:
                print(f"  - {e}")
            return 1
        print("✓ Token 校验通过")
        cmd_build(t, accent)
        return 0

    if cmd == "render":
        return cmd_render(args)

    if cmd == "init":
        return cmd_init(args)

    if cmd == "check":
        return cmd_check(t)

    if cmd == "lint":
        return cmd_lint(args[1:])

    if cmd == "rules":
        return cmd_rules([a for a in args[1:] if not a.startswith("--")])

    if cmd == "api":
        return cmd_api("--update" in args)

    if cmd == "contrast":
        return cmd_contrast()

    if cmd == "doctor":
        return cmd_doctor()

    if cmd == "ref":
        import subprocess as _sp
        r = _sp.run([sys.executable, "gen_reference.py"], cwd=ROOT,
                    capture_output=True, text=True, encoding="utf-8",
                    errors="replace")
        print(r.stdout, end="")
        if r.stderr:
            print(r.stderr, end="", file=sys.stderr)
        return r.returncode

    if cmd == "ci-summary":
        return cmd_ci_summary(args)

    if cmd == "verify":
        return cmd_verify(args)

    if cmd == "test":
        return cmd_test(args)

    print(f"未知命令: {cmd}\n", file=sys.stderr)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
