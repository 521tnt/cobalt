# Cobalt

一套面向**多产品线复用**的界面语言。

- **基线层**取自 WinUI 3 / Fluent 2 —— 颜色、字号阶梯、控件尺寸、焦点视觉、Mica 分层，全部沿用微软公开的资源名与数值，可以直接对照 [WinUI 3 Gallery](https://github.com/microsoft/WinUI-Gallery) 和官方文档。
- **扩展层**是 Cobalt 自己的 —— 密度模式、强调色生成、图表色板、数据密集型组件、内容规范、动效模式。这些 WinUI 没有，或者不足以支撑 Web 产品。

文中用两个标记区分：**【Fluent】** 表示照搬 WinUI 3 的既定规格；**【Cobalt】** 表示本语言自定的部分。

```
cobalt/
├── SPEC.md          本文件：基础规范
├── COMPONENTS.md    组件规格
├── PATTERNS.md      模式、内容规范、数据可视化、无障碍
├── tokens.json      Token 唯一事实来源（手写：数值）
├── names.json       手写：Win32 资源名 → CSS 变量名
├── adapt.py         平台适配器
├── preview.html     全部组件的可视化预览
├── verify.html      生成产物验证页（运行时读数）
└── dist/            生成产物，禁止手改
    ├── cobalt.css            单文件版（tokens + components + 基础）
    ├── tokens.d.ts            TS 字面量类型
    ├── tailwind.config.js     Tailwind 主题映射
    ├── figma-variables.json   Figma Variables 导入格式
    ├── umg-tokens.json        UE5 UMG 数据表
    └── theme-*.json           各预设强调色的完整主题包
```

---

# 一、颜色

## 1.1 强调色 【Fluent】

Cobalt 默认使用 Fluent 2 的蓝色。

| Token | 亮色 | 暗色 |
|---|---|---|
| `accent-fill-default` | `#005FB8` | `#60CDFF` |
| `accent-fill-secondary`（悬停） | `rgba(0,95,184,.90)` | `rgba(96,205,255,.90)` |
| `accent-fill-tertiary`（按下） | `rgba(0,95,184,.80)` | `rgba(96,205,255,.80)` |
| `accent-fill-disabled` | `rgba(0,0,0,.2161)` | `rgba(255,255,255,.1581)` |
| `accent-fill-subtle` | `rgba(0,95,184,.08)` | `rgba(96,205,255,.10)` |
| `accent-text-primary`（链接） | `#003E92` | `#99EBFF` |
| `text-on-accent-primary` | `#FFFFFF` | `#000000` |

**暗色下强调色变亮、其上的文字转黑**，这是 WinUI 的固定行为，不要改成白字。

### 换一个强调色 【Cobalt】

只需要给一个种子色，其余由规则生成：

```
1. accent-fill-default   = seed
2. accent-fill-secondary = seed @ 90% alpha
3. accent-fill-tertiary  = seed @ 80% alpha
4. accent-fill-subtle    = seed @ 8% alpha（亮色）/ 10%（暗色）
5. accent-fill-disabled  = #000 @ 21.61%（亮色）/ #FFF @ 15.81%（暗色）
6. accent-text-primary   = 亮色：H 不变，S+4，L-14
                           暗色：H-8°，S+10，L = min(88, 69+19)
7. 暗色 seed             = 亮色 seed 的 H-8°，S = max(S, 60)，L 归一到 69
8. text-on-accent        = 亮色 #FFFFFF；暗色 #000000
```

> **S 有个下限 60**（规则 7）：低饱和的种子（紫 S=54.6、品红 S=51.1）会被抬到 60，
> 否则暗色强调色灰得不像强调色。
>
> **这些规则在 `cobalt.py` 的 `derive_accent()` 里**，`build --accent '#xxxxxx'`
> 会按它重新派生并把种子写回 `tokens.json`。

预设（**暗色值是预设里写死的**，用的是各配色的官方值，不是按上面规则派生的 ——
所以它们和 `derive_accent()` 的结果会略有差异）：

| 名称 | 亮色 seed | 暗色 seed（写死） |
|---|---|---|
| Fluent 默认（当前） | `#005FB8` | `#60CDFF` |
| Windows 经典蓝 | `#0078D4` | `#4CC2FF` |
| Steel | `#106EBE` | `#3FA0E8` |
| Deep | `#004578` | `#2E86C1` |
| 紫 | `#6B2FA0` | `#C99BF0` |
| 青 | `#0B6A6A` | `#4FD1C5` |
| 品红 | `#B33A8C` | `#F5A3D0` |

## 1.2 文本 【Fluent】

| Token | 亮色 | 暗色 |
|---|---|---|
| `text-fill-primary` | `rgba(0,0,0,.8956)` | `rgba(255,255,255,1)` |
| `text-fill-secondary` | `rgba(0,0,0,.6063)` | `rgba(255,255,255,.786)` |
| `text-fill-tertiary` | `rgba(0,0,0,.56)` | `rgba(255,255,255,.5442)` |
| `text-fill-disabled` | `rgba(0,0,0,.3614)` | `rgba(255,255,255,.3628)` |

**文本色是带 alpha 的黑/白，不是固定灰。** 这样才能在 Mica / 亚克力背景上正确叠加。不要替换成 `#1a1a1a` 这类实色。

亮色三级文字是 Cobalt 对 Fluent 基线的调整：黑色不透明度从 44.58% 提高到 56%，保证跨月日期等小字在默认页面和卡片底色上达到 4.5:1。禁用文字用独立的 `text-fill-disabled`。

## 1.3 控件填充与描边 【Fluent】

| Token | 亮色 | 暗色 |
|---|---|---|
| `control-fill-default` | `rgba(255,255,255,.70)` | `rgba(255,255,255,.0605)` |
| `control-fill-secondary`（悬停） | `rgba(249,249,249,.50)` | `rgba(255,255,255,.0837)` |
| `control-fill-tertiary`（按下） | `rgba(249,249,249,.30)` | `rgba(255,255,255,.0326)` |
| `control-fill-disabled` | `rgba(249,249,249,.30)` | `rgba(255,255,255,.0419)` |
| `control-fill-input-active`（输入框聚焦） | `#FFFFFF` | `#1E1E1E` |
| `control-stroke-default` | `rgba(0,0,0,.0578)` | `rgba(255,255,255,.0698)` |
| `control-stroke-secondary` | `rgba(0,0,0,.1622)` | `rgba(255,255,255,.0698)` |

> **关键**：控件的边框用 `default`，**底边单独用 `secondary`**。这给按钮和输入框一个极轻的下沉感，是 Fluent 控件最容易辨认的特征。

## 1.4 卡片、层与背景 【Fluent】

| Token | 亮色 | 暗色 |
|---|---|---|
| `card-background-default` | `rgba(255,255,255,.70)` | `rgba(255,255,255,.0512)` |
| `card-background-secondary` | `rgba(246,246,246,.50)` | `rgba(255,255,255,.0326)` |
| `card-stroke-default` | `rgba(0,0,0,.0578)` | `rgba(0,0,0,.10)` |
| `solid-background-base` | `#F3F3F3` | `#202020` |
| `solid-background-secondary` | `#EEEEEE` | `#1C1C1C` |
| `solid-background-tertiary` | `#F9F9F9` | `#282828` |
| `solid-background-quarternary` | `#FFFFFF` | `#2C2C2C` |
| `solid-background-base-alt` | `#DADADA` | `#0A0A0A` |
| `layer-fill-default` | `rgba(255,255,255,.50)` | `rgba(58,58,58,.30)` |
| `subtle-fill-secondary` | `rgba(0,0,0,.0373)` | `rgba(255,255,255,.0605)` |
| `subtle-fill-tertiary` | `rgba(0,0,0,.0241)` | `rgba(255,255,255,.0419)` |
| `divider-stroke-default` | `rgba(0,0,0,.0803)` | `rgba(255,255,255,.0837)` |

## 1.5 系统色 【Fluent】

| 语义 | 亮色 | 暗色 | 背景（亮 / 暗） |
|---|---|---|---|
| success | `#0F7B0F` | `#6CCB5F` | `#DFF6DD` / `#393D1B` |
| caution | `#9D5D00` | `#FCE100` | `#FFF4CE` / `#433519` |
| critical | `#C42B1C` | `#FF99A4` | `#FDE7E9` / `#442726` |
| neutral | `rgba(0,0,0,.6063)` | `rgba(255,255,255,.786)` | `rgba(0,0,0,.0605)` / `rgba(255,255,255,.0605)` |
| attention | `#005FB8` | `#60CDFF` | — |

## 1.6 图表色板 【Cobalt】

WinUI 没有数据可视化配色。Cobalt 补一套 10 色分类板，第一位跟随强调色，整体通过红绿色盲检验。

| # | 亮色 | 暗色 | 建议语义 |
|---|---|---|---|
| 1 | `#005FB8` | `#60CDFF` | 主序列（= 强调色） |
| 2 | `#C42B1C` | `#FF99A4` | 对比 / 异常 |
| 3 | `#0F7B0F` | `#6CCB5F` | 正向 / 成功 |
| 4 | `#9D5D00` | `#FCE100` | 警告 / 阈值 |
| 5 | `#6B2FA0` | `#C99BF0` | 第五序列 |
| 6 | `#0B6A6A` | `#4FD1C5` | 第六序列 |
| 7 | `#B33A8C` | `#F5A3D0` | 第七序列 |
| 8 | `#5A6B1F` | `#B8CC6A` | 第八序列 |
| 9 | `#2F3FA0` | `#9BA6F0` | 第九序列 |
| 10 | `#7A4A21` | `#D9A87A` | 第十序列 |

超过 10 个序列时不要继续加色，改用**小倍数图（small multiples）**或**分面**。

**连续色阶**（6 级）：`#EBF3FB → #C3DDF5 → #8CBEE8 → #4E96D6 → #1A6FBF → #005FB8`

**发散色阶**：负 `#C42B1C` → 中 `#E8E8E8` → 正 `#005FB8`

**图表框架色**：网格线 `rgba(0,0,0,.06)`、轴线 `rgba(0,0,0,.0803)`、标签 `rgba(0,0,0,.6063)`

> **`--chart-*` 和 `--chart-sequential-*` 是给应用层的，组件本身不消费。**
> 组件库只提供壳（`cb-chart-card` / `cb-chart-head` / `cb-chart-label`），
> 画布和坐标系是你的事 —— 这里统一的是数值，不是图表实现。

---

# 二、字体

## 2.1 字族 【Fluent】

```
文本   "Segoe UI Variable Text" → "Segoe UI Variable" → "Segoe UI" → system-ui → PingFang SC / Microsoft YaHei UI
标题   "Segoe UI Variable Display"
等宽   "Cascadia Code" → "Cascadia Mono" → ui-monospace → Consolas
图标   "Segoe Fluent Icons" → "Segoe MDL2 Assets"
```

**非 Windows 环境回退**：文本用 `Inter`，等宽用 `JetBrains Mono`。这是【Cobalt】的补充，WinUI 只考虑 Windows。

```css
--font-family: "Segoe UI Variable Text", "Segoe UI Variable", "Segoe UI",
               system-ui, Inter, -apple-system, "PingFang SC", "Microsoft YaHei UI", sans-serif;
--font-family-mono: "Cascadia Code", ui-monospace, "JetBrains Mono", Consolas, monospace;
```

## 2.2 字号阶梯 【Fluent】

| 名称 | 字号 / 行高 | 字重 | 用途 |
|---|---|---|---|
| Caption | 12 / 16 | 400 | 辅助文字、时间戳、快捷键提示 |
| Body | 14 / 20 | 400 | **默认正文**、控件文字、表单标签 |
| Body Strong | 14 / 20 | **600** | InfoBar 标题、卡片标题、强调 |
| Body Large | 18 / 24 | 400 | 引导段落 |
| Subtitle | 20 / 28 | **600** | 区块标题、对话框标题 |
| Title | 28 / 36 | **600** | 页面标题 |
| Title Large | 40 / 52 | **600** | 大型页面标题 |
| Display | 68 / 92 | **600** | 极少使用 |

**字重只有 400 和 600。** 没有 500，没有 700。

## 2.3 排版规则 【Cobalt】

- 中英混排时，中英文之间不加空格，由字体本身的字距处理。
- 标题不额外加字距（WinUI 的字距就是 `0`，不要学 Material 收 `-0.02em`）。
- 数字、ID、时间戳、路径、代码、金额一律用等宽字族 + `font-variant-numeric: tabular-nums`。
- 表格中的数字列右对齐。
- 段落最大宽度 `--content-reading` = **720px**。
- 禁止用字号小于 12px 表达层级；需要更弱就用 `text-fill-tertiary`。

---

# 三、尺寸与密度

## 3.1 尺寸基线 【Fluent】

| 项目 | 值 |
|---|---|
| 控件高度 | 32（默认）· 24（紧凑）· 40（大） |
| 列表项高度 | 40 |
| NavigationView 项高 | 36 |
| NavigationView 展开宽度 | 320 |
| NavigationView 收起宽度 | 48 |
| 圆角 · 控件 | 4 |
| 圆角 · 浮层（Flyout / Dialog / Tooltip） | 8 |
| 圆角 · 窗口 | 8 |
| 描边宽度 | 1 |
| 焦点外圈 / 内圈 | 2 / 1 |

## 3.2 间距 【Fluent】

`0 · 4 · 8 · 12 · 16 · 20 · 24 · 32 · 40 · 48 · 64`

这是 WinUI 的间距阶梯。**间距阶梯不随密度变化**，密度只改控件高度与内边距。

### 但组件内部还有一套 2 的网格

看 `components.css` 会发现不少 `2px` / `6px` / `10px` / `14px` —— 不是 4 的倍数。
它们不是随手写的，是**组件内部的光学调整**：

| 值 | 用在哪 | 为什么不是 4 的倍数 |
|---|---|---|
| `2px` | 分段控件内边距、日历格间隙、评分星间隙 | 贴在一起的一组元素，4px 会显得松散 |
| `6px` | TextBox 右侧内边距、chip/status 的图标间距 | 右侧要给清除按钮留位置；图标与文字要贴紧 |
| `10px` | TextBox 左侧内边距、搜索框左右 | WinUI 原文规格；比 8 更接近字形视觉左边缘 |
| `14px` | 列表项/导航项左侧 | 要让开 3px 的选中指示条 + 间距 |

**规则**：

- **页面级布局用 4 的阶梯**（`--space-*`）。区块之间、卡片之间、表单行之间。
- **组件内部可以用 2 的网格**，但必须是上表里的用途，且写固定值。
- **不要引入新的非 2 倍数**（如 3、5、7）。写之前先问：能不能用上面的某一档？

> 为什么不把 2/6/10/14 也做成 token？
> 因为它们只在组件内部出现，不参与页面级布局，做成 token 反而会诱导外部使用。
> 页面作者应该只用 `--space-*`。

## 3.3 密度模式 【Cobalt】

WinUI 只给了三个固定控件高度，没有整体密度概念。Cobalt 把它提升为一个维度，因为开发工具、控制台、数据后台需要紧凑，而面向普通用户的产品需要宽松。

切换 `data-density` 即整体生效：

| | compact | default | spacious |
|---|---|---|---|
| `--control-height` | 24 | **32** | 40 |
| `--control-height-sm` | 20 | 24 | 32 |
| `--control-height-lg` | 32 | 40 | 48 |
| `--list-item-height` | 28 | 40 | 48 |
| `--navigation-item-height` | 28 | 36 | 44 |
| `--density-padding-x` | 8 | 12 | 16 |
| `--density-font-size` | 12 | 14 | 14 |
| `--density-page-padding` | 16 | 24 | 32 |
| `--density-card-padding` | 8 | 12 | 16 |
| `--density-gap` | 6 | 8 | 12 |

```html
<html data-density="compact">
```

**用法约定**
- 开发者工具 / 控制台 / 数据后台 → `compact`
- 通用产品 → `default`
- 营销页 / 引导页 / 面向非技术用户 → `spacious`
- 一个产品内只用一个密度，不要逐页切换（切换会让用户重新学习视觉位置）
- 唯一例外：**数据表格允许单独使用 `compact`**，即使外层是 `default`

## 3.4 布局栅格 【Cobalt】

**断点**

| 名称 | 范围 | 列数 | 间距 | 页边距 |
|---|---|---|---|---|
| sm | 0 – 639 | 4 | 16 | 16 |
| md | 640 – 1023 | 8 | 16 | 24 |
| lg | 1024 – 1439 | 12 | 16 | 24 |
| xl | 1440 – 1919 | 12 | 24 | 32 |
| 2xl | 1920 + | 12 | 24 | 自动居中，内容最大 1440 |

断点值（CSS 自定义属性无法用于媒体查询，需硬编码或用 JS 常量）：

```js
export const breakpoints = { sm: 0, md: 640, lg: 1024, xl: 1440, xxl: 1920 };
```

**页面骨架模板**

| 模板 | 结构 | 适用 |
|---|---|---|
| 单列阅读 | 内容居中，最大 720px | 设置页、文档、表单 |
| 列表-详情 | 左列表 320 + 右详情自适应 | 邮件、消息、资源管理 |
| 导航-内容 | NavigationView 320 + 内容区 | 通用后台 |
| 三栏 | 导航 320 + 列表 320 + 内容 | 开发者工具、IDE 类 |
| 仪表盘 | 12 列栅格，卡片跨 3/4/6/12 列 | 监控、分析 |
| 全屏画布 | 无边距，浮层叠加 | 编辑器、图表、地图 |

**栅格 token**：`--grid-columns` / `--grid-gutter` / `--grid-margin` 与上面的断点表同源，
**同样只给应用层**（组件 CSS 里没有任何栅格类 —— 用你的布局工具，比如 CSS Grid）。

**窗格宽度**：`--pane-min` 240 · `--pane-max` 480，可拖拽时默认 320。

> **这两个 token 是给应用层用的，组件本身不消费。** 组件 CSS 里没有一处
> `var(--pane-min)` —— 布局是你的事，这里只统一数值。

> **需 JS（可选配方）**：这里的「可拖拽」用
> [可调整窗格分隔条](REFERENCE.md#可调整窗格分隔条) 配方或 `examples/splitter.js`。
> 脚本只增强「同一单行 flex 容器一个分隔条 + 后窗格已可伸缩」的两栏结构；不满足时保持静态。
> 未加载脚本时 `.cb-splitter` 只负责「看起来可以拖」，不进入 Tab 顺序。

---

# 四、焦点与交互状态

## 4.1 焦点视觉 【Fluent】

WinUI 的焦点是一个**双圈矩形**：

```css
box-shadow: 0 0 0 1px var(--focus-stroke-inner),
            0 0 0 3px var(--focus-stroke-outer);
```

| Token | 亮色 | 暗色 |
|---|---|---|
| `focus-stroke-outer` | `rgba(0,0,0,.8956)` | `#FFFFFF` |
| `focus-stroke-inner` | `#FFFFFF` | `rgba(0,0,0,.8956)` |

亮色下是「白内圈 + 黑外圈」，暗色下反过来。内圈的作用是把焦点环和控件本身隔开，避免混在一起。

用 `:focus-visible` 判断是否显示键盘焦点。**任何情况下不要 `outline: none` 而不给替代。** 强制配色会移除阴影，基础层改用系统色轮廓，见 §8.2。

## 4.2 状态阶梯 【Cobalt】

**旧版这里写的是「每个可交互控件必须实现完整五态，缺一不可」。**
照着核了一遍：23 个交互控件里只有 `.cb-btn` 一个真的五态齐全。

但那不全是漏洞 —— **有些状态本来就不该有**：
多行输入框没有「按下」态，只读标签没有「禁用」态。
为了让表格好看去硬凑，做出来的就是假反馈。

按控件类型分：

| 类型 | Rest | Hover | Pressed | Focus | Disabled | 例子 |
|---|---|---|---|---|---|---|
| 按钮类 | ✓ | ✓ | ✓ | ✓ | ✓ | `.cb-btn` / `.cb-page-btn` / `.cb-segmented` |
| 输入类 | ✓ | ✓ | — | ✓ | ✓ | `.cb-textbox` / `.cb-datepicker` / `.cb-calendar-day` |
| 行与标签类 | ✓ | ✓ | — | ✓ | 视情况 | `.cb-list-item` / `.cb-nav-item` / `.cb-tab` / `.cb-chip` |
| 只读展示 | ✓ | — | — | — | — | `.cb-badge` / `.cb-tag` |

当前项、用户勾选和业务状态分开表达。列表和树的当前项用左侧 3×16 标记；表格勾选以复选框为准，部分勾选时表头显示 10×2 横杠；失败等业务状态用文字和状态点。长服务名、树叶和键值允许换行，不用省略号隐藏关键标识符。

### 底线只有一条：可聚焦就必须有焦点视觉

没有焦点环，键盘用户就不知道自己在哪。这条**不分类、不视情况**，
由检查 46 强制 —— 每一个可聚焦控件都必须有 `:focus-visible` 规则。

焦点环的写法有两种，按元素位置选：

```css
/* 独立控件：外扩双圈 */
.cb-btn:focus-visible { outline: none; box-shadow: var(--focus-ring); }

/* 行式控件：inset，否则外扩的环会被列表 / 标签栏裁掉 */
.cb-list-item:focus-visible {
  outline: none;
  box-shadow: inset 0 0 0 2px var(--focus-stroke-outer);
}
```

**Hover 用 `--duration-faster`（100ms），Press 用 `--duration-ultra-fast`（50ms）。**
不要一律用 200ms。

标签选中和焦点分开表达：选中加 2px 下划线，键盘焦点用 2px 内圈，强制配色时保留系统轮廓。内容面板立即切换，不对高度做过渡。长标签只在栏内滚动；窄屏外壳可选 `.cb-navview--responsive`，在 ≤959px 时把左栏改为横排文字导航。

## 4.3 指针与光标 【Cobalt】

| 元素 | 光标 | 本库是否已应用 |
|---|---|---|
| 按钮、链接、菜单项、可点卡片、滑块 | `pointer` | 是 —— `.cb-btn` / `.cb-nav-item` / `.cb-tab` / `.cb-tree-summary` / `.cb-slider` 等 |
| 文本、输入框 | `text` | 由浏览器默认提供，不用写 |
| 可拖拽手柄 | `grab` / `grabbing` | 是 —— `.cb-drag-handle`（`:active` 切 `grabbing`） |
| 禁用 | `not-allowed` | 是 —— `.cb-btn[disabled]` 等 |
| 竖向分隔条 | `col-resize` | 是 —— `.cb-splitter::before`（9px 命中区） |
| 横向分隔条 | `row-resize` | **无对应组件** —— 要横向分隔得自己写 |
| 表格列分隔 | `col-resize` | **未实现** —— 列宽拖拽需要 JS |

**需 JS**：表格列宽拖拽、横向分隔条和自绘控件的拖动逻辑由应用层实现；
竖向窗格分隔条可用[可选配方](REFERENCE.md#可调整窗格分隔条)。
原生范围输入例外：保留浏览器提供的拖动、触摸和键盘行为，不再模拟指针坐标或拦截方向键。

列表排序见[可选配方](REFERENCE.md#拖拽排序)。把抓取光标限定在手柄，另提供可点按的移动按钮。以目标行中线区分前插与后插，落点用 2px 虚线标记，强制配色改用系统 `Highlight`。拖动经过时不改变行高、顺序或焦点。

---

# 五、动效

## 5.1 时长与曲线 【Fluent】

| Token | 值 | 用途 |
|---|---|---|
| `ultra-fast` | 50ms | 按下反馈 |
| `faster` | 100ms | 悬停变色 |
| `fast` | 150ms | 控件状态切换 |
| `normal` | 200ms | 展开 / 收起 / 淡入 |
| `gentle` | 250ms | 较大位移动画 |
| `slow` | 300ms | 页面级过渡 |
| `slower` | 400ms | 上限，仅抽屉/全屏转场 |

| 曲线 | 值 |
|---|---|
| `decelerate-max` | `cubic-bezier(0, 0, 0, 1)` |
| `decelerate-mid` | `cubic-bezier(0.1, 0.9, 0.2, 1)` |
| `decelerate-min` | `cubic-bezier(0.33, 0, 0.1, 1)` |
| `accelerate-max` | `cubic-bezier(1, 0, 1, 1)` |
| `accelerate-mid` | `cubic-bezier(0.7, 0, 1, 0.5)` |
| `accelerate-min` | `cubic-bezier(0.8, 0, 1, 1)` |
| `easy-ease` | `cubic-bezier(0.33, 0, 0.67, 1)` |
| `linear` | `cubic-bezier(0, 0, 1, 1)` |

**核心规则：进入用 decelerate，离开用 accelerate。** 不要两边用同一条曲线——这是 Fluent 动效手感的关键。

## 5.2 动效模式库 【Cobalt】

**这张表是可校验的**：每一行声明使用的时长 / 曲线 token，检查 45 会验证
components.css 里真有规则在用它们。改了 token 却忘了改表，检查会红。

| 模式 | 参数 | 用在哪 |
|---|---|---|
| 悬停变色 | `--duration-faster` + `--curve-easy-ease` | `.cb-btn` / `.cb-nav-item` / `.cb-tab` / `.cb-list-item` 等 12 处 |
| 按下反馈 | `--duration-ultra-fast` + `--curve-easy-ease` | `.cb-calendar-day` / `.cb-rating-star` |
| 开关滑动 | `--duration-fast` + `--curve-easy-ease` | `.cb-toggle input::after` |
| 对话框出现 | `--duration-normal` + `--curve-decelerate-mid` | `.cb-scrim > .cb-dialog` |
| 命令面板出现 | `--duration-normal` + `--curve-decelerate-mid` | `.cb-scrim--palette > .cb-palette` |
| Flyout 出现 | `--duration-fast` + `--curve-decelerate-min` | `.cb-flyout-anchor > .cb-flyout` |
| Drawer 滑入 | `--duration-slow` + `--curve-decelerate-mid` | `.cb-scrim--drawer > .cb-drawer` |
| 遮罩淡入 | `--duration-fast` + `--curve-easy-ease` | `.cb-scrim` / `.cb-scrim--palette` |
| Toast 进入 | `--duration-normal` + `--curve-decelerate-mid` | `.cb-toast` |
| 折叠面板箭头 | `--duration-normal` + `--curve-decelerate-mid` | `.cb-expander-chevron` |
| 树形展开箭头 | `--duration-fast` + `--curve-easy-ease` | `.cb-tree-chevron` |
| 分隔条悬停 | `--duration-faster` + `--curve-easy-ease` | `.cb-splitter` |
| 骨架屏微光 | `1.6s` + `--curve-linear` | `.cb-skeleton` |
| 进度条不确定态 | `2s` + `--curve-linear` | `.cb-progressbar--ind .cb-fill` |
| ProgressRing | `1.5s` + `linear` | `.cb-ring` |

**对话框、Flyout、Drawer 和 InfoBar 关闭时立即隐藏。** 使用 `hidden` 退出布局和焦点顺序，
没有「淡出 → 再移除」。原因很实际：本库不含 JS，而纯 CSS 的退出动画要等
过渡结束才能隐藏元素，一旦过渡不触发元素就会永久留在屏幕上。
`display` 过渡 + `@starting-style` 能做到，但那是新特性，加了就得处理兼容分支。

> Toast 是唯一有退出动画的 —— 因为它的进出由演示脚本接管，脚本里同时写了
> `transitionend` 和 600ms 兜时。

**展开 / 收起不做高度过渡。** 旧版这里写着「`height 200ms decelerate-mid`」，
但 CSS 里从来没有这条规则 —— 而且**也不该有**：过渡 `height` 会让每一帧都
触发 reflow，树形列表展开时能明显掉帧。折叠由原生 `<details>` 完成，瞬时。

需要滚动 / 高度动画的地方，用 `transform` 或 `opacity`，不要动布局属性。

**以下需要应用层自己实现**（本库不含 JS）：

```
列表项入场（错峰 30ms × 5）    需要 JS 逐个设置 animation-delay
列表重排（FLIP）              需要 JS 记录首尾位置并反转 transform
页面转场                       需要路由层
数字滚动                       需要 JS 插值
```

## 5.3 动效禁令 【Cobalt】

- 不用 `transition: all`
- 不用弹跳 / 回弹曲线（`cubic-bezier` 中含负值或 >1 的过冲）
- 不用入场表演：页面加载时不要做元素逐个飞入
- 不用视差滚动
- 不用装饰性循环动画（呼吸灯、流光边框）
- 动画时长不超过 400ms
- 必须尊重 `prefers-reduced-motion`。减少动效时 CSS 过渡时长和延迟归零，不能依赖 `transitionend` 完成清理。

---

# 六、层级与材质

## 6.1 海拔阶梯 【Cobalt】

WinUI 只有 Mica/Acrylic 两层材质，没有完整的海拔表。Cobalt 补一张：

| 级别 | 背景 | 描边 | 阴影 | 典型元素 |
|---|---|---|---|---|
| e0 | `solid-background-base` | — | none | 窗口底 / Mica |
| e1 | `layer-fill-default` | `divider-stroke-default` | none | 内容层、导航窗格 |
| e2 | `card-background-default` | `card-stroke-default` | `shadow-card` | 卡片、列表容器 |
| e3 | `acrylic-background-default` | `control-stroke-default` | `shadow-flyout` | Flyout、菜单、下拉 |
| e4 | `solid-background-base` | `control-stroke-default` | `shadow-dialog` | ContentDialog |
| e5 | `acrylic-background-default` | `control-stroke-default` | `shadow-drawer` | Drawer / 侧边面板 |
| e6 | `solid-background-quarternary` | `control-stroke-default` | `shadow-tooltip` | Tooltip |
| e7 | `acrylic-background-default` | `control-stroke-default` | `shadow-dialog` | 命令面板 |

**阴影永远是两段式**：一个大范围柔和 + 一个 2px 贴边。这是 Fluent 的特征。

**控件本身不加阴影。** 按钮、输入框、标签一律无阴影。

## 6.2 Mica 与亚克力 【Fluent】

**三层背景**

```
Mica          solid-background-base                 窗口底，透出桌面壁纸色调
内容层         layer-fill-default (半透明)            主内容区
卡片层         card-background-default (半透明)      卡片、列表容器
```

内容层是**半透明**的（亮色 50%、暗色 30%），否则 Mica 透不上来。

Web 上无法还原真 Mica（需要桌面窗口合成器）。用 `solid-background-base` 平替，色值一致。

**亚克力**

```css
background: var(--acrylic-background-default);
backdrop-filter: var(--acrylic-blur);   /* blur(30px) saturate(125%) */
```

**实际用亚克力的地方（共 5 处，检查 49 强制这份清单和 CSS 一致）：**

| 元素 | 海拔 | 背景 |
|---|---|---|
| `.cb-flyout` | e3 | `acrylic-background-default` |
| `.cb-calendar` | e3 | `acrylic-background-default` |
| `.cb-toast` | e3 | `acrylic-background-default` |
| `.cb-palette` | e7 | `acrylic-background-default` |
| `.cb-navview` | e1 | `layer-fill-default` |

`.cb-navview` 是个例外：按海拔表 e1 只该有 `layer-fill-default`、不该有亚克力。
但 Web 上做不到真 Mica，导航窗格如果完全不透明，整页的层次感就塌了 ——
所以这里给它加了 `backdrop-filter`，**作为 Mica 的近似**，背景色仍用 e1 的
`layer-fill-default`。这是本项目唯一一处偏离海拔表的地方，单独记在这里。

**不要给卡片和按钮用亚克力。**

**遮罩 Smoke**：`rgba(0,0,0,.30)`，两个主题相同。**不要用 backdrop-filter 模糊遮罩。**

---

# 七、图标

## 7.1 图标来源 【Cobalt】

WinUI 只有 Segoe Fluent Icons 字体。Web 项目需要跨平台，Cobalt 定义优先级：

| 环境 | 图标源 |
|---|---|
| Windows 原生 / 允许字体图标 | `Segoe Fluent Icons`（Win11）/ `Segoe MDL2 Assets`（Win10） |
| Web / 跨平台 | **Fluent UI System Icons 的 SVG 版本** |
| 自定义图标 | 按 7.2 的网格规则绘制 |

```html
<span class="fluent-icon">&#xE80F;</span>       <!-- 字体方式 -->
<svg class="icon" viewBox="0 0 20 20">…</svg>  <!-- SVG 方式 -->
```

> **`fluent-icon` 的字体方式依赖 `Segoe Fluent Icons` / `Segoe MDL2 Assets` —— 只有 Windows 自带。**
> 库不带字体文件，macOS / Linux 上会显示成方框。模板和预览页里的 `&#xE…;` 码位都是字体方式；
> **跨平台请换成 SVG**（Fluent UI System Icons），别直接抄字体码位。

## 7.2 图标网格 【Cobalt】

| 网格 | 描边 | 用途 |
|---|---|---|
| 16 | 1 | 行内、表格、紧凑控件（compact 密度默认） |
| 20 | 1.5 | **默认**，按钮、导航、菜单 |
| 24 | 1.5 | 卡片标题、空状态 |
| 28 | 2 | 页面级 |
| 32 | 2 | 大空状态、引导页 |

规则：
- 线性风格，`fill: none`，`stroke: currentColor`
- 颜色永远跟随 `currentColor`，**禁止彩色图标**
- 图标与文字间距 8px（compact 6px）
- 图标按钮点击区不小于 32×32（compact 24×24）
- 同一屏内不混用不同网格

## 7.3 常用码位（Segoe Fluent Icons）【Fluent】

| 图标 | 码位 | 图标 | 码位 | 图标 | 码位 |
|---|---|---|---|---|---|
| Home | `E80F` | Settings | `E713` | Search | `E721` |
| Add | `E710` | Delete | `E74D` | Edit | `E70F` |
| Save | `E74E` | Refresh | `E72C` | Copy | `E8C8` |
| CheckMark | `E73E` | Cancel | `E711` | More | `E712` |
| ChevronDown | `E70D` | ChevronRight | `E76C` | ChevronLeft | `E76B` |
| Warning | `E7BA` | Info | `E946` | ErrorBadge | `E783` |
| Folder | `E8B7` | Document | `E8A5` | List | `E8FD` |
| Download | `E896` | Upload | `E898` | Share | `E72D` |
| View | `E8A9` | Filter | `E71C` | Sort | `E8CB` |
| FavoriteStar | `E734` | FavoriteStarFill | `E735` | Pin | `E718` |
| Calendar | `E787` | Clock | `E823` | People | `E716` |
| Mail | `E715` | Link | `E71B` | Code | `E943` |
| Play | `E768` | Pause | `E769` | Stop | `E71A` |
| ZoomIn | `E8A3` | ZoomOut | `E71F` | FullScreen | `E740` |
| GlobalNavButton | `E700` | ChevronUp | `E70E` | KeyboardClassic | `E765` |
| Light | `E793` | Page | `E7C3` | ViewAll | `E8A9` |
| Message | `E8BD` | ChromeMinimize | `E921` | ChromeMaximize | `E922` |
| ChromeClose | `E8BB` | Diagnostic | `E9D9` | ReportDocument | `E9F9` |

> **这张表只管图标字体的码位（U+E000–U+F8FF）。**
> 页面里还用 `▲`(U+25B2) `▼`(U+25BC) 做 KPI 涨跌指示 —— 那是正文字体里的
> 几何字符，不是图标码位，不要往这张表里塞。

完整列表见微软文档 [Segoe Fluent Icons](https://learn.microsoft.com/windows/apps/design/style/segoe-fluent-icons-font)。

---

# 八、主题

## 8.1 主题切换 【Fluent】

```html
<html data-theme="light">   <!-- 强制亮色 -->
<html data-theme="dark">    <!-- 强制暗色 -->
<html>                      <!-- 跟随系统 -->
```

`tokens.css` 已实现三种情况。

**关于「给 `html` 加 150ms 颜色过渡」—— 实测只对了一半。**

CSS 变量在**计算值阶段**就被替换了：变量一变，用到它的属性立刻是新值。
给 `html` 加 `transition` 只影响 `html` 自己的 `background-color` / `color`，
**影响不到组件**。

之所以看起来有一部分是平滑的，是因为按钮、标签、列表项**本来就有**
`transition: background-color`（悬停用的那条），主题切换顺带复用了它。

实测同一时刻切到暗色：

```
按钮   rgb(0,95,184) → 25ms 时 rgb(7,103,189) → 稳定 rgb(96,205,255)   淡变
卡片   rgba(255,255,255,.7) → 25ms 时 rgba(255,255,255,.05) → 稳定      瞬切
```

所以整页切换是**不均匀**的：有悬停过渡的元素淡变，没有的瞬切。

想让整页平滑，只有两条路：

| 做法 | 代价 |
|---|---|
| `@property` 把颜色 token 注册成 `<color>`，过渡这些变量 | 要逐个注册几十个 token；旧浏览器不支持 |
| 覆盖层：切换瞬间铺一层旧主题色，150ms 内淡出 | 只有一个元素在动画，成本恒定；要处理"切到一半又切回来" |

**本库不做主题过渡动画。** 瞬切是确定的，淡变是不均匀的 —— 后者看起来像 bug。

## 8.2 高对比度 【Cobalt】

`prefers-contrast: more` 表示用户希望增强对比度，不一定替换调色板。亮色、自动暗色和显式暗色下：
- 控件、强调色控件、卡片与分隔线的描边 token 转为 `currentColor`。
- `text-fill-secondary` / `text-fill-tertiary` 提升为 `text-fill-primary`。
- 移除 `--shadow-*` 层级阴影，用描边表达层级；常规键盘焦点环保留。

`forced-colors: active` 独立生效，不要求同时匹配 `prefers-contrast: more`。使用系统 `Highlight` / `HighlightText` 标记选择，保留标签下划线和导航指示条。焦点轮廓宽 2px，默认外移 2px，在可能裁切的行和标签内缩 2px。不要在整页关闭系统强制配色。

## 8.3 材质建议 【Cobalt】

| 场景 | 材质 |
|---|---|
| 桌面应用窗口 | Mica |
| Web 应用 | `solid-background-base` 平替 |
| 侧边导航 | Mica Alt / 亚克力 |
| 浮层 | 亚克力 |
| 对话框 | 实色（保证文字对比度） |

---

# 九、Token 命名

## 9.1 命名规则

```
--{域}-{语义}-{变体}
```

| 域 | 例子 |
|---|---|
| `accent-*` | `accent-fill-default` |
| `text-*` | `text-fill-secondary` |
| `control-*` | `control-stroke-secondary` |
| `card-*` | `card-background-default` |
| `solid-background-*` | `solid-background-base` |
| `layer-*` | `layer-fill-default` |
| `subtle-*` | `subtle-fill-secondary` |
| `system-*` | `system-critical` |
| `focus-*` | `focus-stroke-outer` |
| `shadow-*` | `shadow-flyout` |
| `space-*` / `corner-*` | `space-4` / `corner-overlay` |
| `duration-*` / `curve-*` | `duration-fast` / `curve-easy-ease` |
| `chart-*` | `chart-1` |
| `z-*` | `z-dialog` |

## 9.2 分层

```
primitive    #005FB8, 16px, cubic-bezier(...)        手写
   ↓
semantic     accent-fill-default, space-4            手写（映射）
   ↓
component    button-accent-bg                        组件内定义
   ↓
product      产品级覆盖                               允许，但需登记
```

**允许产品级覆盖 semantic 层，不允许覆盖 primitive 层。** 覆盖 primitive 等于另起一套语言。

---

# 十、跨端映射 【Cobalt】

同一套语义在不同端如何落地：

| 语义 | Web | Windows 原生 | 移动端 |
|---|---|---|---|
| 强调色 | `--accent-fill-default` | `AccentFillColorDefaultBrush` | 同 token |
| 海拔 e2 | `box-shadow: var(--shadow-card)` | `ThemeShadow` | 阴影减半 |
| 亚克力 | `backdrop-filter: blur(30px)` | `AcrylicBrush` | 实色（性能） |
| Mica | 平替实色 | `MicaBackdrop` | 无 |
| 焦点环 | `box-shadow` 双圈 | 系统焦点视觉 | 无（触摸） |
| 悬停 | `:hover` | `PointerOver` 视觉状态 | 无（用 pressed） |
| 触屏最小点击区 | 32×32 | 32×32 | **44×44** |
| 密度 | `data-density` | `ControlSize` | 固定 spacious |

**游戏内 UI（UE / Unity）**：取 token 的色值，但放弃阴影与亚克力（渲染管线不同）；焦点环改用 2px 实色描边；字号整体放大 1.2 倍（视距更远）。
