#!/usr/bin/env python3
"""
从 tokens.json 提取跨平台内核 core.json
=================================================================
core.json 只包含"任何渲染环境都成立"的值：
色值、透明度、字号、字重、间距、圆角、描边、尺寸、动效（控制点数值）。

不含任何平台概念：没有 CSS 变量名、没有 var()、没有 unit 字符串后缀隐含的 Web 假设。

用法：python extract_core.py
"""

from __future__ import annotations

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

# 叠加 cobalt-local/tokens.json（若存在）。项目自己的调整不会被上游更新覆盖。
try:
    from local_overlay import load_tokens_with_local
    tokens, _used_local = load_tokens_with_local(ROOT)
    if _used_local:
        print("  · 已叠加 cobalt-local/tokens.json")
except ImportError:
    tokens = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8-sig"))


def num(v):
    """'16px' → 16 ; 'rgba(...)' → 原样 ; 数字 → 数字"""
    if isinstance(v, (int, float)):
        return v
    if isinstance(v, str):
        m = re.fullmatch(r"-?\d+(?:\.\d+)?(?:px)?", v.strip())
        if m:
            return float(v.replace("px", ""))
    return v


def hex_to_rgb(h: str):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def parse_rgba(s: str):
    """'rgba(0,95,184,0.9)' → {'mode':'rgba','rgb':[0,95,184],'a':0.9}"""
    m = re.match(r"rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)", s)
    if not m:
        return None
    return {
        "mode": "rgba",
        "rgb": [int(float(m.group(1))), int(float(m.group(2))), int(float(m.group(3)))],
        "a": float(m.group(4)) if m.group(4) is not None else 1.0,
    }


def color(v):
    """颜色 → 平台中立表示：{mode:'hex',hex:'#RRGGBB'} 或 {mode:'rgba',rgb:[r,g,b],a:float}"""
    if not isinstance(v, str):
        return v
    s = v.strip()
    if s.startswith("#"):
        return {"mode": "hex", "hex": s.upper(), "rgb": hex_to_rgb(s)}
    p = parse_rgba(s)
    if p:
        return p
    if s == "transparent":
        return {"mode": "rgba", "rgb": [0, 0, 0], "a": 0.0}
    if s == "currentColor":
        return {"mode": "keyword", "value": "currentColor"}
    return {"mode": "raw", "value": s}


def bezier(v: str):
    """'cubic-bezier(0.2, 0, 0, 1)' → [0.2, 0.0, 0.0, 1.0]
    存控制点数值而非字符串：UE 的 FCurve、Compose 的 CubicBezierEasing、
    SwiftUI 的 timingCurve 都需要四个独立数字。"""
    m = re.search(r"cubic-bezier\(\s*([\d.-]+)\s*,\s*([\d.-]+)\s*,\s*([\d.-]+)\s*,\s*([\d.-]+)\s*\)", v)
    if not m:
        return None
    return [float(x) for x in m.groups()]


def ms(v: str):
    """'160ms' → 160 ; '1.6s' → 1600"""
    s = v.strip()
    if s.endswith("ms"):
        return float(s[:-2])
    if s.endswith("s"):
        return float(s[:-1]) * 1000
    return float(s)


# =============================================================================
# 颜色
# =============================================================================

# 命名真相在 names.json —— 显式映射，不做启发式推导。
# （启发式会让 --accent-fill-default 变成 --accent-color-default，破坏已有样式表）
NAMES = json.loads((ROOT / "names.json").read_text(encoding="utf-8-sig"))

COLOR_GROUPS = {
    "accent": [
        "accentFillColorDefault", "accentFillColorSecondary", "accentFillColorTertiary",
        "accentFillColorDisabled", "accentFillColorSubtle",
        "accentTextFillColorPrimary", "accentTextFillColorSecondary",
        "textOnAccentFillColorPrimary", "textOnAccentFillColorSecondary",
        "textOnAccentFillColorDisabled",
        "controlStrokeColorOnAccentDefault", "controlStrokeColorOnAccentSecondary",
        "controlStrokeColorOnAccentTertiary", "controlStrokeColorOnAccentDisabled",
    ],
    "text": [
        "textFillColorPrimary", "textFillColorSecondary",
        "textFillColorTertiary", "textFillColorDisabled", "textFillColorOnImage",
    ],
    "control": [
        "controlFillColorDefault", "controlFillColorSecondary", "controlFillColorTertiary",
        "controlFillColorDisabled", "controlFillColorTransparent", "controlFillColorInputActive",
        "controlStrokeColorDefault", "controlStrokeColorSecondary",
    ],
    "card": [
        "cardBackgroundFillColorDefault", "cardBackgroundFillColorSecondary",
        "cardStrokeColorDefault",
    ],
    "background": [
        "solidBackgroundFillColorBase", "solidBackgroundFillColorSecondary",
        "solidBackgroundFillColorTertiary", "solidBackgroundFillColorQuarternary",
        "solidBackgroundFillColorBaseAlt",
    ],
    "layer": [
        "layerFillColorDefault", "layerOnAcrylicFillColorDefault",
        "layerAltFillColorDefault", "layerOnMicaBaseAltFillColorDefault",
    ],
    "subtle": [
        "subtleFillColorTransparent", "subtleFillColorSecondary",
        "subtleFillColorTertiary", "subtleFillColorDisabled",
        "dividerStrokeColorDefault",
    ],
    "system": [
        "systemFillColorSuccess", "systemFillColorCaution", "systemFillColorCritical",
        "systemFillColorCriticalHover", "systemFillColorCriticalActive",
        "systemFillColorNeutral", "systemFillColorAttention",
        "systemFillColorSuccessBackground", "systemFillColorCautionBackground",
        "systemFillColorCriticalBackground", "systemFillColorNeutralBackground",
        "systemFillColorSolidNeutral", "systemFillColorSolidNeutralBackground",
    ],
    "focus": ["focusStrokeColorOuter", "focusStrokeColorInner"],
    "material": [
        "acrylicBackgroundFillColorDefault", "acrylicBackgroundFillColorBase",
        "smokeFillColorDefault",
    ],
}


def short_name(k: str) -> str:
    """查表。查不到就报错 —— 静默 fallback 会悄悄改名。"""
    if k in NAMES["color"]:
        return NAMES["color"][k]
    raise KeyError(f"names.json 中缺少颜色映射: {k}")


def build_colors(mode: str) -> dict:
    out = {}
    src = tokens[mode]
    for group, keys in COLOR_GROUPS.items():
        g = {}
        for k in keys:
            if k in src:
                g[short_name(k)] = color(src[k])
        if g:
            out[group] = g
    return out


# =============================================================================
# 动效
# =============================================================================

def build_motion() -> dict:
    # 时长与曲线的键名走 names.json，避免 ultraFast → ultra-fast 之类的改名
    dur_names = NAMES["motion"]["duration"]
    curve_names = NAMES["motion"]["curve"]

    dur = {
        dur_names.get(k, k): ms(v)
        for k, v in tokens["motion"]["duration"].items()
    }
    curve = {}
    for k, v in tokens["motion"]["curve"].items():
        pts = bezier(v)
        # 只存控制点数值。不存 cubic-bezier(...) 字符串 ——
        # 那会让内核带上 Web 概念，UE / Compose / SwiftUI 都读不懂。
        curve[curve_names.get(k, k)] = pts if pts else None

    patterns = {}
    for name, p in tokens["motion"].get("patterns", {}).items():
        if name.startswith("$"):
            continue
        entry = {
            "duration": dur.get(dur_names.get(p["duration"], p["duration"])),
            "curve": curve.get(curve_names.get(p["curve"], p["curve"])),
        }
        if "stagger" in p:
            entry["stagger"] = ms(p["stagger"])
        if "maxStagger" in p:
            entry["maxStagger"] = int(p["maxStagger"])
        if "iteration" in p:
            entry["iteration"] = p["iteration"]
        patterns[name] = entry
    return {"duration": dur, "curve": curve, "patterns": patterns}


# =============================================================================
# 其余
# =============================================================================

def build_core() -> dict:
    t = tokens
    return {
        "$name": "Cobalt Core",
        "$version": t["$version"],
        "$description": "跨平台内核。任何渲染环境都成立的值。不含平台概念。",
        "$generatedBy": "extract_core.py",

        "color": {
            "light": build_colors("light"),
            "dark": build_colors("dark"),
        },

        "font": {
            "family": {
                "$note": "字族是平台相关的，这里给的是首选与回退的语义角色",
                "ui": {"primary": "Segoe UI Variable Text", "fallback": ["Segoe UI", "Inter", "system-ui", "PingFang SC", "Microsoft YaHei UI"]},
                "display": {"primary": "Segoe UI Variable Display", "fallback": ["Segoe UI", "Inter", "system-ui"]},
                "mono": {"primary": "Cascadia Code", "fallback": ["JetBrains Mono", "Consolas", "monospace"]},
                "icon": {"primary": "Segoe Fluent Icons", "fallback": ["Segoe MDL2 Assets"]},
            },
            "weight": {
                "regular": int(t["font"]["weight"]["regular"]["value"]),
                "semibold": int(t["font"]["weight"]["semibold"]["value"]),
            },
        },

        "typeRamp": {
            k: {
                "size": num(v["size"]),
                "lineHeight": num(v["lineHeight"]),
                "weight": int(v["weight"]),
                "ratio": round(num(v["lineHeight"]) / num(v["size"]), 3),
            }
            for k, v in t["typeRamp"].items()
        },

        "spacing": {k: num(v) for k, v in t["spacing"].items() if not k.startswith("$")},

        "radius": {k: num(v) for k, v in t["corner"].items()},

        "stroke": {
            "hairline": num(t["size"]["strokeThickness"]),
            "focusOuter": num(t["size"]["focusOuterThickness"]),
            "focusInner": num(t["size"]["focusInnerThickness"]),
        },

        "size": {
            k: num(v) for k, v in t["size"].items()
        },

        "density": {
            name: {
                "controlHeight": {"sm": num(d["controlHeightSm"]), "md": num(d["controlHeight"]), "lg": num(d["controlHeightLg"])},
                "chipHeight": num(d["chipHeight"]),
                "listItemHeight": {"dense": num(d["listItemHeightDense"]), "default": num(d["listItemHeight"])},
                "navigationItemHeight": num(d["navigationItemHeight"]),
                "paddingX": num(d["paddingX"]),
                "fontSize": num(d["fontSize"]),
                "pagePadding": num(d["pagePadding"]),
                "cardPadding": num(d["cardPadding"]),
                "gap": num(d["gap"]),
            }
            for name, d in t["density"].items() if not name.startswith("$")
        },

        "motion": build_motion(),

        "elevation": {
            "$note": "层级用「语义顺序」表达；具体阴影/材质由平台降级规则决定",
            "levels": {
                lvl: {
                    "order": int(lvl[1:]),
                    "background": v["background"],
                    "stroke": v["stroke"],
                    "shadowRole": v["shadow"],
                }
                for lvl, v in t["elevation"].items() if lvl.startswith("e")
            },
            "shadows": {
                mode: {k: v for k, v in t["elevation"]["shadows"][mode].items()}
                for mode in ("light", "dark")
            },
        },

        "chart": {
            "categorical": t["chart"]["categorical"],
            "sequential": t["chart"]["sequential"],
            "diverging": t["chart"]["diverging"],
            "chrome": t["chart"]["chrome"],
            # 规则里的长度值也转成纯数字，不带 px 后缀
            "rules": {
                k: (num(v) if isinstance(v, str) else v)
                for k, v in t["chart"]["rules"].items()
            },
        },

        "layout": {
            "gridColumns": t["layout"]["gridColumns"],
            "gutter": num(t["layout"]["gutter"]),
            "margin": num(t["layout"]["margin"]),
            "contentMax": num(t["layout"]["contentMax"]),
            "contentReading": num(t["layout"]["contentReading"]),
            "paneMin": num(t["layout"]["paneMin"]),
            "paneMax": num(t["layout"]["paneMax"]),
            "breakpoints": t["layout"]["breakpoints"],
        },

        "zIndex": t["zIndex"],

        "icons": {
            "grids": {k: num(v) for k, v in t["icons"]["grids"].items()},
            "defaultGrid": num(t["icons"]["defaultGrid"]),
            "strokeWidth": {k: num(v) for k, v in t["icons"]["strokeWidth"].items()},
            "gapWithText": {k: num(v) for k, v in t["icons"]["gapWithText"].items()},
        },

        "accentSource": {
            "seed": t["accent"]["seed"],
            "presets": t["accent"]["presets"],
        },
    }


core = build_core()

# --out <路径>：写到别处而不是仓库根目录（自检用，避免副作用）
_out_idx = sys.argv.index("--out") if "--out" in sys.argv else -1
if _out_idx != -1 and _out_idx + 1 < len(sys.argv):
    out = Path(sys.argv[_out_idx + 1]).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
else:
    out = ROOT / "core.json"
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(core, f, indent=2, ensure_ascii=False)
    f.write("\n")

# 统计
def count_colors(c):
    n = 0
    for v in c.values():
        if isinstance(v, dict):
            n += count_colors(v) if not ("mode" in v) else 1
    return n

print(f"✓ core.json  ({out.stat().st_size / 1024:.1f} KB)")
print(f"  颜色（亮色）: {count_colors(core['color']['light'])} 个")
print(f"  颜色（暗色）: {count_colors(core['color']['dark'])} 个")
print(f"  字号阶梯:     {len(core['typeRamp'])} 档")
print(f"  间距阶梯:     {len(core['spacing'])} 档")
print(f"  密度模式:     {len(core['density'])} 档")
print(f"  动效时长:     {len(core['motion']['duration'])} 档")
print(f"  动效曲线:     {len(core['motion']['curve'])} 条（已转为控制点数值）")
print(f"  动效模式:     {len(core['motion']['patterns'])} 个")
print(f"  海拔层级:     {len(core['elevation']['levels'])} 级")

# 检查：core.json 里不应出现平台字符串
text = out.read_text(encoding="utf-8-sig")
bad = [s for s in ["var(--", "cubic-bezier(", "px\"", "backdrop-filter", "@media"] if s in text]
if bad:
    print(f"\n✗ 内核里混入了平台概念: {bad}")
    sys.exit(1)
print("\n✓ 内核纯净：无 CSS 变量、无 cubic-bezier 字符串、无 px 后缀、无 media query")
