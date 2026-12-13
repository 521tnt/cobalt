#!/usr/bin/env python3
"""
Cobalt 工具链（Python 实现，零依赖）
=================================================================
设计系统本身不需要工具链 —— tokens.css 是完整的纯 CSS，任何栈直接 <link> 即可。
本脚本是**可选**的便利工具，用于改 token 后重新生成产物，或检查代码是否符合规范。

选择 Python 而不是 Node，是因为它更通用：macOS / Linux 通常自带，
Windows 装一次即可，且不要求你的项目使用任何特定语言。

用法：
    python cobalt.py build                    # 由 tokens.json 生成 tokens.css 与 dist/
    python cobalt.py check                    # 校验 token 完整性 + 产物是否同步
    python cobalt.py lint <路径...>            # 检查代码是否符合规范
    python cobalt.py lint --strict src/       # warning 也算失败
    python cobalt.py lint --json src/         # JSON 输出
    python cobalt.py test                     # 自检（40 项）
    python cobalt.py doctor                   # 体检：接入有没有配错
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


# =============================================================================
# WinUI 资源名 → CSS 变量名
# =============================================================================

CSS_NAME = {
    "accentFillColorDefault": "--accent-fill-default",
    "accentFillColorSecondary": "--accent-fill-secondary",
    "accentFillColorTertiary": "--accent-fill-tertiary",
    "accentFillColorDisabled": "--accent-fill-disabled",
    "accentFillColorSubtle": "--accent-fill-subtle",
    "accentTextFillColorPrimary": "--accent-text-primary",
    "accentTextFillColorSecondary": "--accent-text-secondary",
    "textOnAccentFillColorPrimary": "--text-on-accent-primary",
    "textOnAccentFillColorSecondary": "--text-on-accent-secondary",
    "textOnAccentFillColorDisabled": "--text-on-accent-disabled",
    "textFillColorPrimary": "--text-fill-primary",
    "textFillColorSecondary": "--text-fill-secondary",
    "textFillColorTertiary": "--text-fill-tertiary",
    "textFillColorDisabled": "--text-fill-disabled",
    "textFillColorOnImage": "--text-fill-on-image",
    "controlFillColorDefault": "--control-fill-default",
    "controlFillColorSecondary": "--control-fill-secondary",
    "controlFillColorTertiary": "--control-fill-tertiary",
    "controlFillColorDisabled": "--control-fill-disabled",
    "controlFillColorTransparent": "--control-fill-transparent",
    "controlFillColorInputActive": "--control-fill-input-active",
    "controlStrokeColorDefault": "--control-stroke-default",
    "controlStrokeColorSecondary": "--control-stroke-secondary",
    "controlStrokeColorOnAccentDefault": "--control-stroke-on-accent-default",
    "controlStrokeColorOnAccentSecondary": "--control-stroke-on-accent-secondary",
    "controlStrokeColorOnAccentTertiary": "--control-stroke-on-accent-tertiary",
    "controlStrokeColorOnAccentDisabled": "--control-stroke-on-accent-disabled",
    "cardBackgroundFillColorDefault": "--card-background-default",
    "cardBackgroundFillColorSecondary": "--card-background-secondary",
    "cardStrokeColorDefault": "--card-stroke-default",
    "solidBackgroundFillColorBase": "--solid-background-base",
    "solidBackgroundFillColorSecondary": "--solid-background-secondary",
    "solidBackgroundFillColorTertiary": "--solid-background-tertiary",
    "solidBackgroundFillColorQuarternary": "--solid-background-quarternary",
    "solidBackgroundFillColorBaseAlt": "--solid-background-base-alt",
    "layerFillColorDefault": "--layer-fill-default",
    "layerOnAcrylicFillColorDefault": "--layer-on-acrylic-fill-default",
    "layerAltFillColorDefault": "--layer-alt-fill-default",
    "layerOnMicaBaseAltFillColorDefault": "--layer-on-mica-base-alt-default",
    "subtleFillColorTransparent": "--subtle-fill-transparent",
    "subtleFillColorSecondary": "--subtle-fill-secondary",
    "subtleFillColorTertiary": "--subtle-fill-tertiary",
    "subtleFillColorDisabled": "--subtle-fill-disabled",
    "dividerStrokeColorDefault": "--divider-stroke-default",
    "systemFillColorSuccess": "--system-success",
    "systemFillColorCaution": "--system-caution",
    "systemFillColorCritical": "--system-critical",
    "systemFillColorNeutral": "--system-neutral",
    "systemFillColorAttention": "--system-attention",
    "systemFillColorSuccessBackground": "--system-success-background",
    "systemFillColorCautionBackground": "--system-caution-background",
    "systemFillColorCriticalBackground": "--system-critical-background",
    "systemFillColorNeutralBackground": "--system-neutral-background",
    "focusStrokeColorOuter": "--focus-stroke-outer",
    "focusStrokeColorInner": "--focus-stroke-inner",
    "acrylicBackgroundFillColorDefault": "--acrylic-background-default",
    "acrylicBackgroundFillColorBase": "--acrylic-background-base",
    "smokeFillColorDefault": "--smoke-fill-default",
}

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


def css_name(k: str) -> str:
    return CSS_NAME.get(k, "--" + kebab(k))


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


def theme_block(t: dict, mode: str, indent: str = "  ") -> str:
    """亮色/暗色主题块。强调色直接用 tokens.json 的权威值，不派生。"""
    lines = []
    for k, v in t[mode].items():
        if k.startswith("$"):
            continue
        lines.append(f"{indent}{css_name(k)}: {v};")
    return "\n".join(lines)


def density_block(t: dict, name: str) -> str:
    out = []
    for k, v in t["density"][name].items():
        if k.startswith("$"):
            continue
        out.append(f"  {DENSITY_NAME.get(k, '--' + kebab(k))}: {v};")
    return "\n".join(out)


def gen_css(t: dict) -> str:
    spacing = "\n".join(
        f"  --space-{k}: {v};" for k, v in t["spacing"].items() if not k.startswith("$")
    )
    corner = "\n".join(
        f"  --corner-{kebab(k)}: {v};" for k, v in t["corner"].items()
    )
    size = "\n".join(f"  --{kebab(k)}: {v};" for k, v in t["size"].items())
    ramp = "\n".join(
        f"  --font-size-{kebab(k)}: {v['size']};\n  --line-height-{kebab(k)}: {v['lineHeight']};"
        for k, v in t["typeRamp"].items()
    )
    shadows = "\n".join(
        f"  --shadow-{k}: {v};" for k, v in t["elevation"]["shadows"]["light"].items()
    )
    shadows_dark = "\n".join(
        f"  --shadow-{k}: {v};" for k, v in t["elevation"]["shadows"]["dark"].items()
    )
    dur = "\n".join(
        f"  --duration-{kebab(k)}: {v};" for k, v in t["motion"]["duration"].items()
    )
    curve = "\n".join(
        f"  --curve-{kebab(k)}: {v};" for k, v in t["motion"]["curve"].items()
    )
    chart_l = "\n".join(
        f"  --chart-{i + 1}: {v};" for i, v in enumerate(t["chart"]["categorical"]["light"])
    )
    chart_d = "\n".join(
        f"  --chart-{i + 1}: {v};" for i, v in enumerate(t["chart"]["categorical"]["dark"])
    )
    seq_l = "\n".join(
        f"  --chart-sequential-{i}: {v};"
        for i, v in enumerate(t["chart"]["sequential"]["light"])
    )
    seq_d = "\n".join(
        f"  --chart-sequential-{i}: {v};"
        for i, v in enumerate(t["chart"]["sequential"]["dark"])
    )
    z = "\n".join(f"  --z-{k}: {v};" for k, v in t["zIndex"].items())

    fam = t["font"]["family"]
    wt = t["font"]["weight"]

    return f"""/* ==========================================================================
   Cobalt Design Language — tokens
   --------------------------------------------------------------------------
   由 adapt.py 从 core.json + platform/*.json 生成。
   本文件是**完整的纯 CSS**，任何技术栈 <link> 即可使用，无需任何构建工具。

   如果你不想用工具链，也可以直接手改本文件 —— check 会提示与 JSON 的差异。
   ========================================================================== */

:root {{
  color-scheme: light;

  /* ---- 字体 ---- */
  --font-family: {fam['text']['value']};
  --font-family-display: {fam['display']['value']};
  --font-family-mono: {fam['mono']['value']};
  --font-family-icon: {fam['icon']['value']};
  --font-weight-regular: {wt['regular']['value']};
  --font-weight-semibold: {wt['semibold']['value']};

  /* ---- 字号阶梯 ---- */
{ramp}

  /* ---- 间距 ---- */
{spacing}

  /* ---- 圆角 ---- */
{corner}

  /* ---- 尺寸 ---- */
{size}

  /* ---- 密度（默认） ---- */
{density_block(t, 'default')}

  /* ---- 阴影 ---- */
{shadows}

  /* ---- 动效 ---- */
{dur}

{curve}

  /* ---- 图表 ---- */
{chart_l}
{seq_l}

  /* ---- 层级 ---- */
{z}

  /* ---- 焦点 ---- */
  --focus-ring: 0 0 0 var(--focus-inner-thickness) var(--focus-stroke-inner),
                0 0 0 calc(var(--focus-inner-thickness) + var(--focus-outer-thickness)) var(--focus-stroke-outer);
  --acrylic-blur: blur(30px) saturate(125%);

  /* ---- 布局 ---- */
  --grid-columns: {t['layout']['gridColumns']};
  --grid-gutter: {t['layout']['gutter']};
  --grid-margin: {t['layout']['margin']};
  --content-max: {t['layout']['contentMax']};
  --content-reading: {t['layout']['contentReading']};
  --pane-min: {t['layout']['paneMin']};
  --pane-max: {t['layout']['paneMax']};

  /* ---- 主题：亮色 ---- */
{theme_block(t, 'light')}
}}

/* ==========================================================================
   密度模式
   ========================================================================== */

[data-density="compact"] {{
{density_block(t, 'compact')}
}}

[data-density="spacious"] {{
{density_block(t, 'spacious')}
}}

/* ==========================================================================
   暗色主题
   ========================================================================== */

[data-theme="dark"] {{
  color-scheme: dark;

{theme_block(t, 'dark')}

{shadows_dark}

{chart_d}
{seq_d}
}}

@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    color-scheme: dark;

{theme_block(t, 'dark', '    ')}

{shadows_dark.replace('  ', '    ')}

{chart_d.replace('  ', '    ')}
{seq_d.replace('  ', '    ')}
  }}
}}

/* ==========================================================================
   高对比度
   ========================================================================== */

@media (prefers-contrast: more) {{
  :root {{
    --control-stroke-default: currentColor;
    --control-stroke-secondary: currentColor;
    --divider-stroke-default: currentColor;
    --text-fill-secondary: var(--text-fill-primary);
    --text-fill-tertiary: var(--text-fill-primary);
    --shadow-card: none;
    --shadow-flyout: none;
    --shadow-tooltip: none;
    --shadow-sticky: none;
  }}
}}

/* ==========================================================================
   基础层
   ========================================================================== */

*, *::before, *::after {{ box-sizing: border-box; }}

html {{
  font-family: var(--font-family);
  font-size: var(--density-font-size);
  line-height: var(--line-height-body);
  color: var(--text-fill-primary);
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}}

body {{
  margin: 0;
  background: var(--solid-background-base);
  color: var(--text-fill-primary);
}}

:focus-visible {{
  outline: none;
  box-shadow: var(--focus-ring);
  border-radius: var(--corner-control);
}}

::selection {{
  background: var(--accent-fill-default);
  color: var(--text-on-accent-primary);
}}

.fluent-icon {{
  font-family: var(--font-family-icon);
  font-weight: 400; font-style: normal; font-size: 16px;
  line-height: 1; display: inline-block;
}}

.cobalt-num, .cobalt-table td, .cobalt-table th {{
  font-variant-numeric: tabular-nums;
}}

.cobalt-mono {{
  font-family: var(--font-family-mono);
  font-variant-numeric: tabular-nums;
}}

@keyframes cobalt-shimmer {{
  0%   {{ background-position: 100% 0; }}
  100% {{ background-position: -100% 0; }}
}}

.cobalt-skeleton {{
  background: linear-gradient(90deg,
    var(--subtle-fill-secondary) 25%,
    var(--subtle-fill-tertiary) 37%,
    var(--subtle-fill-secondary) 63%);
  background-size: 200% 100%;
  animation: cobalt-shimmer 1.6s var(--curve-linear) infinite;
  border-radius: var(--corner-control);
}}

@media (prefers-reduced-motion: reduce) {{
  *, *::before, *::after {{
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }}
  .cobalt-skeleton {{ animation: none; }}
}}
"""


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
    names = [css_name(k) for k in t["light"] if not k.startswith("$")]
    names += [
        "--space-0", "--space-1", "--space-2", "--space-3", "--space-4",
        "--space-5", "--space-6", "--space-8", "--space-10", "--space-12", "--space-16",
        "--corner-control", "--corner-overlay", "--corner-window", "--corner-circle",
        "--control-height-sm", "--control-height", "--control-height-lg", "--chip-height",
        "--shadow-card", "--shadow-flyout", "--shadow-dialog", "--shadow-tooltip",
        "--shadow-drawer", "--shadow-sticky",
        "--duration-ultra-fast", "--duration-faster", "--duration-fast",
        "--duration-normal", "--duration-gentle", "--duration-slow", "--duration-slower",
        "--focus-ring",
    ]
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


def parse_css_rules(css: str) -> dict:
    """把 CSS 解析成 {selector: {property: value}}。

    只用于比较两个文件的「实质内容」，忽略顺序和空白。
    """
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = {}
    i, n = 0, len(css)
    while i < n:
        brace = css.find("{", i)
        if brace == -1:
            break
        sel = css[i:brace].strip()
        depth, j = 1, brace + 1
        while j < n and depth:
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
            j += 1
        body = css[brace + 1:j - 1]
        if sel and not sel.startswith("@"):
            decls = {}
            for d in body.split(";"):
                if ":" not in d:
                    continue
                k, v = d.split(":", 1)
                k, v = k.strip().lower(), v.strip()
                if k:
                    decls[k] = re.sub(r"\s+", " ", v)
            out.setdefault(sel, {}).update(decls)
        i = j
    return out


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
                if val not in ("none",) and not val.startswith("var(") and "inset" not in val:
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


def cmd_build(t, custom_accent=None):
    write_lf(TOKENS_CSS, gen_css(t))
    print(f"  → tokens.css  ({TOKENS_CSS.stat().st_size / 1024:.1f} KB)")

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
            r = subprocess.run([cand, "--version"], capture_output=True,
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
            if uses_cb and "components.css" not in text:
                issues += 1
                warn(f"{h.name}: 用了 cb- 类但没引用 components.css",
                     '加 <link rel="stylesheet" href=".../components.css">')
            if uses_tok and "tokens.css" not in text:
                issues += 1
                warn(f"{h.name}: 用了 Cobalt token 但没引用 tokens.css",
                     '加 <link rel="stylesheet" href=".../tokens.css">')
        if issues == 0:
            print(f"  ✓ 检查了 {min(len(htmls), 20)} 个 HTML，引用正常")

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


def cmd_test() -> int:
    t = load_tokens()
    passed = failed = 0
    failed_names = []

    def ok(n):
        nonlocal passed
        passed += 1
        print(f"  \033[32m✓\033[0m {n}")

    def no(n, d=""):
        nonlocal failed
        failed += 1
        failed_names.append(n)
        print(f"  \033[31m✗\033[0m {n}")
        if d:
            print(f"    \033[2m{d}\033[0m")

    print("\nCobalt 自检 (Python)\n")
    print("1. Token 校验")
    errs = validate(t)
    ok("tokens.json 通过全部断言") if not errs else no("校验失败", "\n".join(errs))

    print("\n2. 产物同步")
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

    print("\n3. 组件样式单一来源")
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

    print("\n4. linter 检出能力")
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

    print("\n5. cobalt-ignore 指令")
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

    print("\n6. 文档完整性")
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

    print("\n7. 文档引用的 token 必须真实存在")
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

    print("\n8. 目录整洁")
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

    print("\n9. 本地资源引用")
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

    print("\n10. 内核一致性与平台声明")
    if not ((ROOT / "core.json").exists() and (ROOT / "names.json").exists()):
        no("core.json / names.json 缺失")
    else:
        # 10a. core.json 必须与 tokens.json 同步
        before = (ROOT / "core.json").read_text(encoding="utf-8-sig")
        subprocess.run([sys.executable, "extract_core.py"], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
        after = (ROOT / "core.json").read_text(encoding="utf-8-sig")
        if before == after:
            ok("core.json 与 tokens.json 同步")
        else:
            no("core.json 已过期", "运行 python extract_core.py 重新生成")

        # 10b. 平台声明合法
        if (ROOT / "platform").exists():
            r = subprocess.run([sys.executable, "adapt.py", "--check"], cwd=ROOT,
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

            # 先重新生成，确保比对的是「定义」而非「上次残留」
            subprocess.run([sys.executable, "adapt.py", "web"], cwd=ROOT,
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
            css = (ROOT / "tokens.css").read_text(encoding="utf-8-sig")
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

    print("\n11. 非 Web 平台产物正确性")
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

    print("\n12. smoke 能否抓到坏页面")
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
        r = subprocess.run([sys.executable, "smoke.py", str(bad), "--root", str(ROOT)],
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
        r2 = subprocess.run([sys.executable, "smoke.py", str(good), "--root", str(ROOT)],
                            cwd=ROOT, capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
        if r2.returncode == 0:
            ok("smoke.py 对正常页面不误报")
        else:
            no("smoke.py 误报", (r2.stdout or "")[-300:])

        import shutil
        shutil.rmtree(tmpdir, ignore_errors=True)

    print("\n13. 语义色必须成对定义（否则 hover 会翻车）")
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

    print("\n14. 组件库 components.css")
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

        # 14f. preview.html 不能落后于组件库
        # preview 是视觉陈列页，组件库里每加一个组件都该能在里面看到。
        # 否则用户浏览预览时会以为组件库只有旧的那些。
        prev = ROOT / "preview.html"
        if prev.exists():
            ptext = prev.read_text(encoding="utf-8-sig")
            pdefs = set(_re.findall(r"\.([\w-]+)", ptext))
            # 布局原语是结构性的，不适合做视觉陈列；它们由 index.html / examples 演示
            LAYOUT_PRIMITIVES = {
                "cb-page", "cb-page-head", "cb-page-title", "cb-page-desc",
                "cb-page-actions", "cb-toolbar", "cb-toolbar-spacer",
                "cb-stack", "cb-stack--tight", "cb-stack--loose",
                "cb-row", "cb-row--between", "cb-row--end",
                "cb-grid", "cb-grid--wide", "cb-grid--narrow",
            }
            comp_cls = set(_re.findall(r"\.(cb-[\w-]+)", cc))
            stale = []
            for c in sorted(comp_cls):
                if c in LAYOUT_PRIMITIVES:
                    continue
                bare = c[3:]
                if bare in pdefs or c in pdefs:
                    continue
                stale.append(c)
            if not stale:
                ok(f"preview.html 已覆盖全部 {len(comp_cls) - len(LAYOUT_PRIMITIVES)} 个组件类")
            else:
                no(f"preview.html 落后于组件库（{len(stale)} 个类没展示）",
                   ", ".join(stale[:10]) + "  —— 新增组件时记得加进 preview.html")

            # 14g. preview 与组件库的声明必须逐条一致
            # preview.html 里有一份内联的组件样式（历史原因：components.css 从它提取而来）。
            # 只要两边声明一致，就不存在「预览页展示的不是组件库实际样子」的问题。
            # 这条检查把「两份实现」变成「同一份内容，两种写法」，漂移立刻被抓。
            comp_rules = parse_css_rules(cc)
            prev_rules = parse_css_rules(ptext)

            def base(rules, prefixed):
                out = {}
                for sel, d in rules.items():
                    s = sel.strip()
                    if not re.fullmatch(r"\.[\w-]+", s):
                        continue
                    nm = s[1:]
                    if prefixed:
                        if not nm.startswith("cb-"):
                            continue
                        nm = nm[3:]
                    out[nm] = d
                return out

            cb = base(comp_rules, True)
            pb = base(prev_rules, False)
            common = sorted(set(cb) & set(pb))
            mismatch = []
            for nm in common:
                a, b = cb[nm], pb[nm]
                for k in set(a) | set(b):
                    if a.get(k) != b.get(k):
                        mismatch.append(f".{nm} 的 {k}")
            if not mismatch:
                ok(f"preview 与组件库声明逐条一致（{len(common)} 个类）")
            else:
                no(f"preview 与组件库有 {len(mismatch)} 处声明不一致",
                   ", ".join(mismatch[:8]) + "  —— 改了组件库要同步 preview.html")

    print("\n19. 组件参考文档必须是最新的")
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
        r = subprocess.run([sys.executable, "gen_reference.py", "--check"],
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

    print("\n18. doctor 在当前仓库应无阻塞问题")
    r = subprocess.run([sys.executable, "cobalt.py", "doctor"], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    if r.returncode == 0:
        ok("doctor 通过")
    else:
        # 只把「问题」当失败；提醒（warning）不算
        bad = [ln.strip() for ln in (r.stdout or "").splitlines()
               if ln.strip().startswith("•")]
        no("doctor 报了阻塞问题", "；".join(bad[:3]) or (r.stdout or "")[-300:])

    print("\n17. 版本号一致性")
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
        if problems:
            no("版本号不一致", "; ".join(problems))
        else:
            ok(f"版本 {v} 三处一致（VERSION / tokens.json / CHANGELOG / 快照）")

    print("\n16. 公共 API 契约")
    r = subprocess.run([sys.executable, "api_snapshot.py"], cwd=ROOT,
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

    print("\n15. cobalt-local/ 覆盖机制")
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

    if cmd == "check":
        return cmd_check(t)

    if cmd == "lint":
        return cmd_lint(args[1:])

    if cmd == "rules":
        return cmd_rules([a for a in args[1:] if not a.startswith("--")])

    if cmd == "api":
        return cmd_api("--update" in args)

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

    if cmd == "test":
        return cmd_test()

    print(f"未知命令: {cmd}\n", file=sys.stderr)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
