# Cobalt · 多平台架构

> **一句话：`tokens.json` 是本体。CSS 只是一种输出格式。**

上一版我把 `tokens.css` 当主产物，那是错的——它只服务浏览器。你的技术栈是开放的（Web / UE5 / Unity / Qt / WinUI / 移动端 / 以后还会有别的），任何"逐个平台适配"的方案都会在下一个平台出现时失效。

正确的分层是：

```
tokens.json                     ← 唯一事实来源（语言中立、平台中立）
   │
   ├─ core.json                 ← 跨平台内核：色值、字号、间距、圆角、尺寸、动效
   ├─ platform/*.json           ← 每个平台的降级规则（声明式，不是代码）
   └─ adapt.py                  ← 由 core + platform 生成目标平台产物
        ├── tokens.css          Web（浏览器）—— tokens.json 的 CSS 变量输出
        └── umg-tokens.json     UE5 UMG 数据表
```

**当前只有 web 和 umg 两个适配器。**
Qt / WinUI / Compose / SwiftUI / Flutter **还没有生成器** —— 按需再加，不预先造。

**加一个新平台 = 加一个 JSON 声明 + 一个生成器函数。不动 tokens.json，不动其他平台的产物。**

---

## 一、内核 / 平台 的边界

这是整套架构的核心决策。哪些是**所有平台共有**的，哪些是**平台特有的**。

### 跨平台内核（`core.json`）

这些在**任何**渲染环境里都成立——不管是浏览器、游戏引擎还是终端：

| 类别 | 内容 |
|---|---|
| 色值 | 全部颜色的字面值（十六进制 / 通道值） |
| 透明度 | 所有 alpha 通道 |
| 字号 | 字号与行高（数值，单位由平台决定） |
| 字重 | 400 / 600 |
| 间距 | 4px 基的阶梯 |
| 圆角 | 半径值 |
| 描边宽度 | 1px / 2px / 3px |
| 控件尺寸 | 三档高度 + 行高 + 图标网格 |
| 动效 | 时长（毫秒）+ 贝塞尔控制点（四个数） |

**关键**：贝塞尔曲线存**控制点数值**而不是 `cubic-bezier(...)` 字符串——因为 UE 的 `FCurve`、Compose 的 `CubicBezierEasing`、SwiftUI 的 `Animation.timingCurve` 都要四个独立数字。存字符串就锁死了 Web。

### 平台特有（`platform/*.json`）

这些是**渲染能力**，不是设计值：

| 能力 | Web | Fluent/Windows | UE5/UMG | Qt | 移动端 |
|---|---|---|---|---|---|
| 背景材质 | CSS 渐变 | **Mica / 亚克力** | 无 | 无 | 无 |
| 背景模糊 | backdrop-filter | 系统级 | 无后处理 | 无 | 部分 |
| 阴影 | 两段式 | 两段式 | **不支持** | 单段 | 单段/系统 |
| 焦点环 | 双圈 box-shadow | 双圈 | 2px 描边 | 1px 虚线 | 系统焦点 |
| 圆角裁剪 | 支持 | 支持 | 支持 | 支持 | 支持 |
| 内阴影 | 支持 | 支持 | **不支持** | 不支持 | 部分 |
| 动画曲线 | cubic-bezier | 同 | 同（Bezier） | 有限 | 同 |

平台声明长这样（`platform/umg.json`）：

```json
{
  "$platform": "umg",
  "$name": "Unreal Engine 5 · UMG / Slate",
  "capabilities": {
    "backgroundMaterial": false,
    "backdropBlur": false,
    "boxShadow": false,
    "innerShadow": false,
    "doubleFocusRing": false,
    "borderRadius": true,
    "perCornerRadius": true,
    "opacity": true,
    "gradient": true
  },
  "fallbacks": {
    "boxShadow": {
      "$strategy": "outline",
      "$reason": "Slate 不支持投影。用 1px 描边替代层级表达",
      "map": {
        "shadow-card":    "1px solid {border-subtle}",
        "shadow-flyout":  "1px solid {border-strong}",
        "shadow-dialog":  "1px solid {border-strong}",
        "shadow-tooltip": "1px solid {border-strong}"
      }
    },
    "backgroundMaterial": {
      "$strategy": "solid",
      "$reason": "UMG 无材质合成。Mica / 亚克力降级为实色",
      "map": {
        "mica":    "{solid-background-base}",
        "acrylic": "rgba(32,32,32,0.94)"
      }
    },
    "doubleFocusRing": {
      "$strategy": "single-stroke",
      "$reason": "UMG 只能画一层描边",
      "map": { "focus": "2px solid {focus-stroke-outer}" }
    }
  },
  "units": {
    "fontSize": "px",
    "spacing": "px",
    "radius": "px",
    "$note": "UMG 用 Slate 单位，与 px 近似 1:1"
  },
  "motion": {
    "curveFormat": "bezier-control-points",
    "$note": "UE 用 FCurve，需要四个控制点数值"
  },
  "output": {
    "format": "json",
    "target": "DataTable 或 Blueprint 可读的扁平映射"
  }
}
```

**降级是声明式的，而且必须写理由。** 这样一个平台的妥协可以被审计，不会悄悄蔓延到其他平台。

---

## 二、降级阶梯

当平台不支持某项能力时，按固定顺序降级。这个阶梯本身是设计语言的一部分。

| 缺失能力 | 降级顺序 |
|---|---|
| **阴影** | ① 两段式阴影 → ② 单段阴影 → ③ 1px 描边（提高颜色对比）→ ④ 无（靠背景亮度差） |
| **背景材质** | ① Mica → ② 亚克力 → ③ 半透明实色（取材质平均色）→ ④ 完全实色 |
| **焦点环** | ① 双圈（1px 内 + 2px 外）→ ② 单圈 2px → ③ 1px 虚线 → ④ 系统默认焦点 |
| **动效曲线** | ① cubic-bezier → ② 控制点数值 → ③ 最接近的内置曲线 → ④ 线性 |
| **圆角** | ① 精确值 → ② 最近可用档位 → ③ 0（方角） |

**降级必须保持"层级语义"不丢。** 比如阴影没了，就要用描边补上——不能让"浮层"和"内容层"看起来一样高。

---

## 三、新平台怎么加

假设你明天要用 Godot —— **它现在还没有适配器**，下面只是照现有两个（web / umg）的写法示范：

**第一步：写 `platform/<你的平台>.json`**

```json
{
  "$platform": "godot",
  "$name": "Godot 4 · Control 节点",
  "capabilities": {
    "backgroundMaterial": false,
    "backdropBlur": false,
    "boxShadow": true,
    "innerShadow": false,
    "doubleFocusRing": false,
    "borderRadius": true,
    "gradient": true
  },
  "fallbacks": {
    "doubleFocusRing": {
      "$strategy": "single-stroke",
      "$reason": "Godot Theme 只能设一层 focus StyleBox",
      "map": { "focus": "2px {focus-stroke-outer}" }
    },
    "backgroundMaterial": {
      "$strategy": "solid",
      "map": { "mica": "{solid-background-base}", "acrylic": "{acrylic-background-solid}" }
    }
  },
  "output": { "format": "tres", "target": "Theme 资源" }   /* 示例：Godot 还没有适配器 */
}
```

**第二步：加一个生成器**

在 `adapt.py` 里加一个 `def gen_<你的平台>(core, platform):`，读 `core.json` + `platform/<你的平台>.json` → 输出目标格式。

**就这样。** 不用碰 `tokens.json`，不用碰 Web / Qt / UE 的产物，不用改规范文档。

---

## 四、为什么不是"给每个平台手写一套"

手写六套的代价：

1. **漂移**：改一个色值要改六个地方，漏一个就出现"这个平台看起来不对"
2. **不可审计**：没人知道 Qt 版为什么比 Web 版圆角大 2px
3. **加平台成本高**：每个新平台都要重新对一遍规范

用内核 + 声明式降级：

1. **单一事实来源**：改 `tokens.json`，所有平台重新生成
2. **可审计**：每个降级都在 `platform/*.json` 里写着理由
3. **加平台便宜**：两个文件

---

## 五、诚实的边界

必须说清楚：**"视觉细节完全一致"在跨平台时不可能 100% 达成。**

能做到一致的（约 95%）：

- 色值、透明度、字号、行高、字重
- 间距、圆角、描边宽度、控件尺寸
- 动效时长与曲线（用控制点数值传递）
- 焦点环几何

**物理上无法一致的：**

| 项 | 为什么 |
|---|---|
| Mica | 需要 Windows 桌面窗口合成器。其他平台没有这个东西 |
| 亚克力 | WinUI 是系统级材质，Web 是模糊采样，UE 无后处理通道。**三者不是同一个东西** |
| 两段式阴影 | UMG 不支持投影；Qt QSS 只有单段 |
| Segoe UI Variable | 微软独占字体，其他平台没有 |
| 亚像素渲染 | 各平台字体光栅化算法不同，同一字体渲染结果有差异 |

**所以正确的目标不是"看起来一模一样"，而是"意图一致 + 按能力降级 + 差异有据可查"。**

如果你要的是字面意义的完全一致，那唯一的做法是**所有端都用同一套自绘渲染**（比如全用 Skia / NanoVG 自己画），代价是放弃各平台原生控件的行为与无障碍支持。这是个可以做的选择，但它是一个**技术路线决策**，不是设计语言能解决的。

---

## 六、当前状态

```
已实现
  core.json                 内核提取（色值/字号/间距/圆角/尺寸/动效）
  adapt.py                  两个生成器：gen_web / gen_umg
  platform/web.json         Web 能力声明
  platform/umg.json         UE5 UMG 能力声明（含降级理由）
  dist/tokens.css           Web 产物
  dist/umg-tokens.json      UE5 产物

未实现
  Qt / WinUI / Compose / SwiftUI / Flutter 的生成器
```

**按需再加，不预先造。** 因为你的技术栈是开放的，所以架构的价值在于
"加平台便宜"，而不是"预置很多平台"
