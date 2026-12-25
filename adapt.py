#!/usr/bin/env python3
"""
Cobalt 适配器 —— 由 core.json + platform/*.json 生成目标平台产物
=================================================================
    python adapt.py web            # → tokens.css
    python adapt.py umg            # → dist/umg-tokens.json
    python adapt.py web umg        # 同时生成
    python adapt.py --list         # 列出可用平台
    python adapt.py --check        # 校验所有平台声明是否合法

设计原则：
  core.json 提供值，platform/*.json 提供「怎么落地」与「哪些做不到」。
  降级规则是声明式的，且每条必须写理由 —— 这样妥协可被审计。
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
PLATFORMS = ROOT / "platform"
DIST = ROOT / "dist"

core = json.loads((ROOT / "core.json").read_text(encoding="utf-8-sig"))
NAMES = json.loads((ROOT / "names.json").read_text(encoding="utf-8-sig"))


def size_var(k: str) -> str:
    """size 的键名也走 names.json，避免 navigationPaneWidth 之类被改坏。"""
    return "--" + NAMES["size"].get(k, re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", k).lower())


# =============================================================================
# 颜色空间转换（UMG 需要）
# =============================================================================

def srgb_to_linear(c: float) -> float:
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def color_to_linear(col: dict) -> list:
    """sRGB → Linear。UE 若按 sRGB 数值直接传入会整体偏暗。"""
    rgb = col.get("rgb")
    if not rgb:
        return [0.0, 0.0, 0.0, 1.0]
    return [round(srgb_to_linear(v), 6) for v in rgb] + [round(col.get("a", 1.0), 4)]


def color_to_css(col: dict) -> str:
    if col.get("mode") == "hex":
        return col["hex"]
    if col.get("mode") == "rgba":
        r, g, b = col["rgb"]
        a = col["a"]
        return f"rgba({r},{g},{b},{a})" if a < 1 else f"rgb({r},{g},{b})"
    if col.get("mode") == "keyword":
        return col["value"]
    return col.get("value", "")


def color_to_unreal(col: dict) -> dict:
    """LinearColor 结构，UE 的 FLinearColor 用 R/G/B/A 浮点。"""
    lin = color_to_linear(col)
    return {"r": lin[0], "g": lin[1], "b": lin[2], "a": lin[3]}


def color_to_hex_named(col: dict) -> str:
    if col.get("mode") == "hex":
        return col["hex"]
    r, g, b = col["rgb"]
    a = col.get("a", 1.0)
    if a >= 1:
        return "#%02X%02X%02X" % (r, g, b)
    return "rgba(%d,%d,%d,%.3f)" % (r, g, b, a)


# =============================================================================
# 动效
# =============================================================================

def curve_to_css(pts) -> str:
    if not pts:
        return "linear"
    return "cubic-bezier(%s)" % ", ".join(f"{p:g}" for p in pts)


# =============================================================================
# 平台加载
# =============================================================================

def load_platform(name: str) -> dict:
    p = PLATFORMS / f"{name}.json"
    if not p.exists():
        raise SystemExit(f"未知平台: {name}（{PLATFORMS} 下没有 {name}.json）")
    return json.loads(p.read_text(encoding="utf-8-sig"))


def flatten_colors(mode: str) -> dict:
    """{accent: {'accent-fill-default': {...}}} → {'accent-fill-default': {...}}

    core.json 的键名**已经**是完整的 kebab-case（来自 names.json 的显式映射），
    分组名纯粹用于分类。所以直接展平，不加任何前缀 ——
    加前缀会产出 --accent-accent-fill-default / --background-solid-background-base 这类错误。
    """
    out = {}
    for group, entries in core["color"][mode].items():
        out.update(entries)
    return out


# =============================================================================
# Web 适配器
# =============================================================================

def gen_web(plat: dict) -> dict:
    light = flatten_colors("light")
    dark = flatten_colors("dark")

    def theme_block(colors: dict, indent="  ") -> str:
        lines = []
        for name, col in colors.items():
            lines.append(f"{indent}--{name}: {color_to_css(col)};")
        return "\n".join(lines)

    def density_block(name: str) -> str:
        d = core["density"][name]
        return "\n".join([
            f"  --control-height-sm: {d['controlHeight']['sm']:g}px;",
            f"  --control-height: {d['controlHeight']['md']:g}px;",
            f"  --control-height-lg: {d['controlHeight']['lg']:g}px;",
            f"  --chip-height: {d['chipHeight']:g}px;",
            f"  --list-item-height-dense: {d['listItemHeight']['dense']:g}px;",
            f"  --list-item-height: {d['listItemHeight']['default']:g}px;",
            f"  --navigation-item-height: {d['navigationItemHeight']:g}px;",
            f"  --density-padding-x: {d['paddingX']:g}px;",
            f"  --density-font-size: {d['fontSize']:g}px;",
            f"  --density-page-padding: {d['pagePadding']:g}px;",
            f"  --density-card-padding: {d['cardPadding']:g}px;",
            f"  --density-gap: {d['gap']:g}px;",
        ])

    spacing = "\n".join(f"  --space-{k}: {v:g}px;" for k, v in core["spacing"].items())
    radius = "\n".join(f"  --corner-{k}: {v:g}px;" for k, v in core["radius"].items())
    ramp = "\n".join(
        f"  --font-size-{NAMES['typeRamp'].get(k, k)}: {v['size']:g}px;\n"
        f"  --line-height-{NAMES['typeRamp'].get(k, k)}: {v['lineHeight']:g}px;"
        for k, v in core["typeRamp"].items()
    )
    dur = "\n".join(f"  --duration-{k}: {v:g}ms;" for k, v in core["motion"]["duration"].items())
    curve = "\n".join(
        f"  --curve-{k}: {curve_to_css(v)};" for k, v in core["motion"]["curve"].items()
    )
    shadows = "\n".join(
        f"  --shadow-{k}: {v};" for k, v in core["elevation"]["shadows"]["light"].items()
    )
    shadows_dark = "\n".join(
        f"  --shadow-{k}: {v};" for k, v in core["elevation"]["shadows"]["dark"].items()
    )
    chart_l = "\n".join(f"  --chart-{i+1}: {v};" for i, v in enumerate(core["chart"]["categorical"]["light"]))
    chart_d = "\n".join(f"  --chart-{i+1}: {v};" for i, v in enumerate(core["chart"]["categorical"]["dark"]))
    seq_l = "\n".join(f"  --chart-sequential-{i}: {v};" for i, v in enumerate(core["chart"]["sequential"]["light"]))
    seq_d = "\n".join(f"  --chart-sequential-{i}: {v};" for i, v in enumerate(core["chart"]["sequential"]["dark"]))
    z = "\n".join(f"  --z-{k}: {v};" for k, v in core["zIndex"].items())
    fam = core["font"]["family"]
    css_fam = lambda f: ", ".join([f'"{f["primary"]}"'] + [f'"{x}"' if " " in x else x for x in f["fallback"]])
    # size 组里有几项和「密度（默认）」/「描边」重复：同样名字同样值，
    # 在同一个 :root 里声明两遍（之前 10 个变量各出现两次）。
    # core["density"]["default"] 是嵌套的（controlHeight: {sm,md,lg}），
    # 拿它的顶层键去过滤只能挡住一半 —— 所以这里按「谁输出」显式列。
    _dup_keys = {
        "controlHeightSm", "controlHeight", "controlHeightLg", "chipHeight",
        "listItemHeight", "listItemHeightDense", "navigationItemHeight",
        "strokeThickness", "focusOuterThickness", "focusInnerThickness",
    }
    size = "\n".join(
        f"  {size_var(k)}: {v:g}px;"
        for k, v in core["size"].items()
        if k not in _dup_keys
    )

    css = f"""/* ==========================================================================
   Cobalt Design Language — Web 产物
   --------------------------------------------------------------------------
   由 core.json + platform/web.json 生成，请勿手改。
   重新生成：python adapt.py web
   ========================================================================== */

:root {{
  color-scheme: light;

  /* ---- 字体 ---- */
  --font-family: {css_fam(fam['ui'])};
  --font-family-display: {css_fam(fam['display'])};
  --font-family-mono: {css_fam(fam['mono'])};
  --font-family-icon: {css_fam(fam['icon'])};
  --font-weight-regular: {core['font']['weight']['regular']};
  --font-weight-semibold: {core['font']['weight']['semibold']};

  /* ---- 字号阶梯 ---- */
{ramp}

  /* ---- 间距 ---- */
{spacing}

  /* ---- 圆角 ---- */
{radius}

  /* ---- 描边 ---- */
  --stroke-thickness: {core['stroke']['hairline']:g}px;
  --focus-outer-thickness: {core['stroke']['focusOuter']:g}px;
  --focus-inner-thickness: {core['stroke']['focusInner']:g}px;

  /* ---- 尺寸 ---- */
{size}

  /* ---- 密度（默认） ---- */
{density_block('default')}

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

  /* ---- 焦点环（Web 支持双圈） ---- */
  --focus-ring: 0 0 0 var(--focus-inner-thickness) var(--focus-stroke-inner),
                0 0 0 calc(var(--focus-inner-thickness) + var(--focus-outer-thickness)) var(--focus-stroke-outer);
  --acrylic-blur: blur(30px) saturate(125%);

  /* ---- 布局 ---- */
  --grid-columns: {core['layout']['gridColumns']};
  --grid-gutter: {core['layout']['gutter']:g}px;
  --grid-margin: {core['layout']['margin']:g}px;
  --content-max: {core['layout']['contentMax']:g}px;
  --content-reading: {core['layout']['contentReading']:g}px;
  --pane-min: {core['layout']['paneMin']:g}px;
  --pane-max: {core['layout']['paneMax']:g}px;

  /* ---- 主题：亮色 ---- */
{theme_block(light)}
}}

/* ==========================================================================
   密度模式
   ========================================================================== */

[data-density="compact"] {{
{density_block('compact')}
}}

[data-density="spacious"] {{
{density_block('spacious')}
}}

/* ==========================================================================
   暗色主题
   ========================================================================== */

[data-theme="dark"] {{
  color-scheme: dark;

{theme_block(dark)}

{shadows_dark}

{chart_d}
{seq_d}
}}

@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    color-scheme: dark;

{theme_block(dark, '    ')}

{chr(10).join('    ' + l.strip() for l in shadows_dark.splitlines())}

{chr(10).join('    ' + l.strip() for l in chart_d.splitlines())}
{chr(10).join('    ' + l.strip() for l in seq_d.splitlines())}
  }}
}}

/* ==========================================================================
   高对比度
   ========================================================================== */

@media (prefers-contrast: more) {{
  /* 与系统暗色选择器同权重；局部暗色容器也会重新声明颜色和阴影。 */
  :root, :root:not([data-theme="light"]), [data-theme="dark"] {{
    --control-stroke-default: currentColor;
    --control-stroke-secondary: currentColor;
    --control-stroke-on-accent-default: currentColor;
    --control-stroke-on-accent-secondary: currentColor;
    --control-stroke-on-accent-tertiary: currentColor;
    --control-stroke-on-accent-disabled: currentColor;
    --card-stroke-default: currentColor;
    --divider-stroke-default: currentColor;
    --text-fill-secondary: var(--text-fill-primary);
    --text-fill-tertiary: var(--text-fill-primary);
    --shadow-card: none;
    --shadow-dialog: none;
    --shadow-drawer: none;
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

/* 强制配色会清除 box-shadow，且不一定同时开启 prefers-contrast。
   只在此处覆盖各组件为双圈焦点写的 outline: none。 */
@media (forced-colors: active) {{
  :focus-visible {{
    outline: var(--focus-outer-thickness) solid Highlight !important;
    outline-offset: 2px;
  }}
}}

::selection {{
  background: var(--accent-fill-default);
  color: var(--text-on-accent-primary);
}}

@media (prefers-reduced-motion: reduce) {{
  *, *::before, *::after {{
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    /* 默认 transition-property 是 all，即使极短的非零时长也会给焦点轮廓插值。 */
    transition-duration: 0s !important;
    transition-delay: 0s !important;
    scroll-behavior: auto !important;
  }}
}}
"""
    return {"tokens.css": css}


# =============================================================================
# UMG 适配器
# =============================================================================

def gen_umg(plat: dict) -> dict:
    caps = {k: v["value"] for k, v in plat["capabilities"].items()}
    fb = plat.get("fallbacks", {})

    def resolve_shadow(role: str, mode: str) -> dict:
        """阴影降级：核心价值所在。必须带回 strategy 与 reason，供审计。"""
        if caps.get("boxShadow") and caps.get("multiLayerShadow"):
            return {"kind": "shadow", "value": core["elevation"]["shadows"][mode].get(role)}
        f = fb.get("boxShadow", {})
        spec = f.get("map", {}).get(role, "")
        return {
            "kind": "outline",
            "value": spec,
            "degraded": True,
            "strategy": f.get("$strategy"),
            "reason": f.get("$reason"),
        }

    def resolve_material(name: str) -> dict:
        """材质降级：Mica / 亚克力。

        关键：查不到映射必须**报错**。静默返回空值会让 UE 里出现透明或黑色块，
        而且没有任何线索指出原因。
        """
        cap = "mica" if name.startswith("mica") else "acrylic"
        if caps.get(cap):
            return {"kind": "material", "value": name}

        f = fb.get(cap, {})
        m = f.get("map", {})
        if name not in m:
            raise KeyError(
                f"platform/umg.json 的 fallbacks.{cap}.map 缺少 '{name}' 的降级映射"
            )
        return {
            "kind": "solid",
            "value": m[name],
            "degraded": True,
            "strategy": f.get("$strategy"),
            "reason": f.get("$reason"),
        }

    def resolve_inner_shadow() -> dict:
        if caps.get("innerShadow"):
            return {"kind": "inner-shadow", "value": "inset 0 1px 0 rgba(0,0,0,0.06)"}
        f = fb.get("innerShadow", {})
        return {
            "kind": "stroke",
            "value": "1px inner {border-subtle}",
            "degraded": True,
            "strategy": f.get("$strategy"),
            "reason": f.get("$reason"),
        }

    def resolve_focus() -> dict:
        if caps.get("doubleFocusRing"):
            return {"kind": "double", "inner": 1, "outer": 2}
        f = fb.get("doubleFocusRing", {})
        return {
            "kind": "single",
            "spec": f.get("map", {}).get("focus"),
            "degraded": True,
            "strategy": f.get("$strategy"),
            "reason": f.get("$reason"),
        }

    light = flatten_colors("light")
    dark = flatten_colors("dark")

    out = {
        "$name": "Cobalt → Unreal Engine 5 (UMG/Slate)",
        "$generatedBy": "adapt.py",
        "$sourceCore": "core.json",
        "$platform": "platform/umg.json",

        "$readme": [
            "本文件由 core.json + platform/umg.json 生成。",
            "色值已从 sRGB 转为 Linear（UE 默认色彩空间），否则颜色会明显偏暗。",
            "标记 degraded=true 的项表示该平台不支持原能力，已按声明式规则降级。",
        ],

        "colorSpace": plat.get("colorSpace", {}),

        "color": {
            "light": {k: color_to_unreal(v) for k, v in light.items()},
            "dark": {k: color_to_unreal(v) for k, v in dark.items()},
            # 每个主题各配一份 sRGB 对照。混用会让暗色值对不上亮色参考。
            "$srgbReference": {
                "light": {k: color_to_hex_named(v) for k, v in light.items()},
                "dark": {k: color_to_hex_named(v) for k, v in dark.items()},
            },
            "$note": "程序用上面的 Linear 值；sRGB 参考只给美术对照",
        },

        "font": {
            "weight": core["font"]["weight"],
            "role": {
                "ui": {"primary": core["font"]["family"]["ui"]["primary"]},
                "mono": {"primary": core["font"]["family"]["mono"]["primary"]},
            },
            "$note": "字体需在 UE 里建 Font Asset；tabular figures 在资产里开启，运行时无 API",
        },

        "typeRamp": {
            k: {"size": v["size"], "lineHeight": v["lineHeight"], "weight": v["weight"]}
            for k, v in core["typeRamp"].items()
        },

        "spacing": core["spacing"],
        "radius": core["radius"],
        "stroke": core["stroke"],
        "size": core["size"],
        "density": core["density"],

        "motion": {
            "duration": {k: round(v / 1000, 4) for k, v in core["motion"]["duration"].items()},
            "$durationUnit": "seconds（UE 用秒）",
            "curve": {k: v for k, v in core["motion"]["curve"].items()},
            "$curveFormat": "bezier-control-points —— 直接喂给 FCurve",
            "patterns": core["motion"]["patterns"],
        },

        "elevation": {
            "levels": {
                lvl: {
                    "order": v["order"],
                    "background": v["background"],
                    "stroke": v["stroke"],
                    "shadow": resolve_shadow(v["shadowRole"], "dark") if v["shadowRole"] != "none"
                              else {"kind": "none"},
                }
                for lvl, v in core["elevation"]["levels"].items()
            },
        },

        "material": {
            "mica": resolve_material("mica"),
            "micaAlt": resolve_material("micaAlt"),
            "acrylic": resolve_material("acrylic"),
            "smoke": resolve_material("smoke"),
        },

        "innerShadow": resolve_inner_shadow(),

        "focus": resolve_focus(),

        "chart": core["chart"],

        "layout": core["layout"],
        "zIndex": core["zIndex"],
        "icons": core["icons"],
    }
    return {"umg-tokens.json": json.dumps(out, indent=2, ensure_ascii=False) + "\n"}


# =============================================================================
# 通用降级报告
# =============================================================================

def degradation_report(plat: dict) -> dict:
    """返回两类信息：能力降级（影响视觉）与机制替代（不影响视觉）。"""
    caps, mechs = [], []
    for cap, info in plat["capabilities"].items():
        if info["value"]:
            continue
        f = plat.get("fallbacks", {}).get(cap)
        caps.append({
            "capability": cap,
            "strategy": f.get("$strategy") if f else "n/a",
            "reason": (f.get("$reason") if f else None) or info.get("note") or "—",
        })
    for mech, info in plat.get("mechanisms", {}).items():
        if mech.startswith("$") or info["value"]:
            continue
        mechs.append({
            "mechanism": mech,
            "substitute": info.get("substitute", "—"),
        })
    return {"capabilityFallbacks": caps, "mechanismSubstitutes": mechs}


def print_report(name: str, plat: dict):
    rep = degradation_report(plat)
    caps_total = len(plat["capabilities"])
    caps_deg = len(rep["capabilityFallbacks"])
    mechs_deg = len(rep["mechanismSubstitutes"])
    mechs_total = len([k for k in plat.get("mechanisms", {}) if not k.startswith("$")])

    print(f"\n  平台 {name}：{plat['$name']}")
    print(f"  渲染能力 {caps_total - caps_deg}/{caps_total} 原生支持 —— 降级 {caps_deg} 项")
    for r in rep["capabilityFallbacks"]:
        print(f"    ! {r['capability']:20s} → {r['strategy']:14s} {r['reason']}")
    if mechs_deg:
        print(f"  实现机制 {mechs_total - mechs_deg}/{mechs_total} 原生支持 —— 替代 {mechs_deg} 项（不影响视觉）")
        for r in rep["mechanismSubstitutes"]:
            print(f"    ~ {r['mechanism']:20s} → {r['substitute']}")


# =============================================================================
# 校验
# =============================================================================

def validate_platform(name: str, plat: dict) -> list:
    """校验平台声明。

    区分两个概念：
      capabilities —— 渲染能力。不支持时**必须**有降级策略 + 理由，否则视觉语义会丢。
      mechanisms   —— 实现机制（怎么把值送进去）。用 substitute 说明替代方案即可，
                      不影响视觉结果，所以不要求写降级规则。
    """
    errs = []
    for key in ["$platform", "$name", "capabilities", "mechanisms", "units", "output"]:
        if key not in plat:
            errs.append(f"{name}: 缺少 {key}")
    if plat.get("$platform") != name:
        errs.append(f"{name}: $platform 与文件名不一致（{plat.get('$platform')}）")

    # capabilities：不支持的必须有可审计的降级规则
    for cap, info in plat.get("capabilities", {}).items():
        if not isinstance(info, dict) or "value" not in info:
            errs.append(f"{name}: capabilities.{cap} 缺少 value")
            continue
        if info["value"]:
            continue
        f = plat.get("fallbacks", {}).get(cap)
        if not f:
            errs.append(f"{name}: 能力 {cap} 不支持但没有 fallbacks 规则")
            continue
        if not f.get("$strategy"):
            errs.append(f"{name}: fallbacks.{cap} 缺少 $strategy")
        if not f.get("$reason"):
            errs.append(f"{name}: fallbacks.{cap} 缺少 $reason（降级必须可审计）")

    # mechanisms：不支持的必须有 substitute
    for mech, info in plat.get("mechanisms", {}).items():
        if mech.startswith("$"):
            continue
        if not isinstance(info, dict) or "value" not in info:
            errs.append(f"{name}: mechanisms.{mech} 缺少 value")
            continue
        if not info["value"] and not info.get("substitute"):
            errs.append(f"{name}: 机制 {mech} 不支持但未提供 substitute")

    # 多余/拼错的 fallback
    unsupported = {c for c, i in plat.get("capabilities", {}).items()
                   if isinstance(i, dict) and not i["value"]}
    for cap in plat.get("fallbacks", {}):
        if cap.startswith("$"):
            continue
        if cap not in unsupported:
            errs.append(f"{name}: fallbacks.{cap} 对应的能力并非不支持（多余规则）")
    return errs


ADAPTERS = {"web": gen_web, "umg": gen_umg}

# --out <目录>：Web 产物写到这个目录而不是仓库根目录（自检用，避免副作用）
OUT_DIR = None


def main():
    global OUT_DIR
    raw = sys.argv[1:]
    if "--out" in raw:
        k = raw.index("--out")
        if k + 1 < len(raw):
            OUT_DIR = Path(raw[k + 1]).resolve()
            OUT_DIR.mkdir(parents=True, exist_ok=True)
            raw = raw[:k] + raw[k + 2:]

    args = [a for a in raw if not a.startswith("--")]

    if "--list" in raw:
        print("可用平台：")
        for p in sorted(PLATFORMS.glob("*.json")):
            plat = json.loads(p.read_text(encoding="utf-8-sig"))
            mark = "有生成器" if p.stem in ADAPTERS else "仅声明"
            print(f"  {p.stem:12s} {mark:8s} {plat.get('$name', '')}")
        return 0

    if "--check" in raw or not args:
        print("校验平台声明：\n")
        all_errs = []
        for p in sorted(PLATFORMS.glob("*.json")):
            plat = json.loads(p.read_text(encoding="utf-8-sig"))
            errs = validate_platform(p.stem, plat)
            all_errs.extend(errs)
            status = "✗" if errs else "✓"
            print(f"  {status} {p.stem}")
        if all_errs:
            print("\n问题：")
            for e in all_errs:
                print(f"  - {e}")
            return 1
        print("\n✓ 全部平台声明合法")
        return 0

    # 校验平台名
    unknown = [a for a in args if a not in ADAPTERS]
    if unknown:
        print(f"未知或未实现生成器的平台: {', '.join(unknown)}", file=sys.stderr)
        print(f"已实现: {', '.join(ADAPTERS)}", file=sys.stderr)
        return 2

    DIST.mkdir(exist_ok=True)
    for name in args:
        plat = load_platform(name)
        errs = validate_platform(name, plat)
        if errs:
            print(f"✗ {name} 声明非法：", file=sys.stderr)
            for e in errs:
                print(f"  - {e}", file=sys.stderr)
            return 1

        files = ADAPTERS[name](plat)

        # 主产物：web 的 CSS 放根目录（方便直接 <link>）
        # --out <路径> 可以把产物写到别处 —— 自检用它来比对「重新生成会不会一样」，
        # 而不真的覆盖仓库里的文件。检查不该有副作用。
        if name == "web":
            for fn, content in files.items():
                p = ROOT / fn
                if OUT_DIR is not None and fn.endswith(".css"):
                    p = OUT_DIR / fn
                with open(p, "w", encoding="utf-8", newline="\n") as f:
                    f.write(content)
                print(f"  → {fn}  ({p.stat().st_size / 1024:.1f} KB)")
        else:
            for fn, content in files.items():
                p = DIST / fn
                with open(p, "w", encoding="utf-8", newline="\n") as f:
                    f.write(content)
                print(f"  → dist/{fn}  ({p.stat().st_size / 1024:.1f} KB)")

        print_report(name, plat)

    print("\n✓ 适配完成")
    return 0


if __name__ == "__main__":
    sys.exit(main())
