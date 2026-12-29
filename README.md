# Cobalt · 组件库 + 设计语言

[![Validate](https://github.com/521tnt/cobalt/actions/workflows/validate.yml/badge.svg)](https://github.com/521tnt/cobalt/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![零依赖](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#)

**在线预览：<https://521tnt.github.io/cobalt/>**

WinUI 3 / Fluent 2 基线，蓝色强调色。

> **这是一套可以直接用的组件库，不是一份"怎么写样式"的说明书。**
>
> ```html
> <link rel="stylesheet" href="tokens.css">
> <link rel="stylesheet" href="components.css">
> ```
>
> ```html
> <button class="cb-btn cb-btn--accent">保存</button>
> ```
>
> 两个文件，一行类名。**不写任何样式** —— 颜色、圆角、阴影、悬停、焦点、禁用态
> 都已经在 `components.css` 里了。

**30 秒看懂**

| | |
|---|---|
| 是什么 | WinUI 3 / Fluent 2 风格（蓝色强调色）的 **CSS 组件库**，零依赖、零运行时 |
| 怎么用 | 引两个 CSS，写 `cb-*` 类名。页面里只写布局，不写组件外观 |
| 有什么 | 217 个类（153 基础 + 64 变体）· 498 条规则 · gzip 15.6 KB |
| 看效果 | [`preview.html`](preview.html) 组件全集 · [`examples/`](examples/) 三个真实页面 |
| 怎么改 | 编辑 `tokens.json` → `python cobalt.py build`；项目级覆盖放 `cobalt-local/` |
| 怎么验 | `python cobalt.py verify` —— 111 + 18 + 40 + 335 项，另测系统配色、放大阅读、窄屏键盘、原生输入、评分键鼠、日历键鼠和分隔条键鼠 |

## 为什么是组件库

目标不是"有规范"，是**做出来的东西真的统一**。

| 做法 | 结果 |
|---|---|
| 给 AI 一份规范，让它照着写 | 每个页面都手写一遍样式，每次都可能写错，只能事后靠 linter 抓 |
| 给 AI 一个组件库，让它只用类名 | **样式不在它的控制范围内，所以也不可能写错** |

实测（同一份「服务监控」页面）：

| | 手写样式 | 用组件库 |
|---|---|---|
| 自定义 CSS 规则 | 35 条 | 1 条（只有布局） |
| 样式声明 | 120 个 | 3 个 |
| 手写「组件外观」 | **40 处** | **0 处** |

`components.css`：**2197 行 / 498 个规则 / 217 个类**（153 基础 + 64 变体），常规配色使用 token，强制配色使用系统色。

> 这行数字由检查 53 校验：改了 CSS 却忘了改这里，提交会被拦下。

---

## 三层结构

```
components.css   ← 组件外观（按钮/输入/表格/对话框…）你只用类名
tokens.css       ← 色值/字号/间距/圆角/动效   换主题和密度靠它
tokens.json      ← 唯一事实来源（生成上面两个 + 各平台产物）
```

**加一个新平台 = 加一个 `platform/xxx.json` + 一个生成器函数。**
详见 [`PLATFORMS.md`](PLATFORMS.md)。

---

## 安装

### 方式一：git submodule（推荐）

能收到上游修复，而且你的本地改动不会被覆盖（放在 `cobalt-local/`）。

```bash
git submodule add <仓库地址> cobalt

# 拉取上游修复（几秒钟）
git submodule update --remote cobalt
```

### 方式二：直接复制

最简单，但之后收不到更新。

```bash
cp -r <仓库地址或本地路径> 你的项目/cobalt
```

### 方式三：只要 CSS 文件

不需要 git，不需要任何工具链。

**单文件版**（推荐给「不想管两个 `<link>`」的场景）：

```bash
curl -O <raw地址>/dist/cobalt.css
```

```html
<link rel="stylesheet" href="cobalt.css">
```

**分文件版**（想按需替换 tokens 时用）：

```bash
curl -O <raw地址>/tokens.css
curl -O <raw地址>/components.css
```

```html
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="components.css">
```

`dist/cobalt.css` 是两者按顺序拼起来的，由 `python cobalt.py build` 生成，
检查 33 会验证它没有过期。

`dist/cobalt.min.css` 是同一个文件去掉注释与空行后的版本（gzip 约 12 KB，
比未去注释的少 38%）—— 构建不做真正的压缩，只做纯词法层面的去注释。

> 所有方式都**不需要** npm、不需要构建。
> 单文件版约 95 KB，gzip 后约 19 KB —— 服务器开 gzip 就行，不需要预压缩。

---

## 用起来

```html
<link rel="stylesheet" href="cobalt/tokens.css">
<link rel="stylesheet" href="cobalt/components.css">
```

```html
<html lang="zh-CN" data-density="default">

<button class="cb-btn cb-btn--accent">保存</button>

<label class="cb-slider">部署比例（%）
  <input type="range" name="rollout" min="0" max="100" step="1" value="62">
</label>

<div class="cb-card">
  <div class="cb-card-head"><span class="cb-card-title">标题</span></div>
  <div class="cb-card-body">内容</div>
</div>

<div class="cb-datagrid"><table>…</table></div>
<span class="cb-status cb-status--ok">运行中</span>
```

**没有一行样式。** 原生控件无需脚本。以下交互按需加载，不打进 CSS，也不接管未标记的组件。每个配方可直接复制，或用 `defer` 引用对应脚本，二选一。

| 交互与完整示例 | 可选脚本 |
|---|---|
| [标签切换与分段导航](REFERENCE.md#分段控件的键盘导航) | [tabs.js](examples/tabs.js) |
| [表格勾选与批量操作](REFERENCE.md#列表页全貌) | [table-selection.js](examples/table-selection.js) |
| [拖放与键盘排序](REFERENCE.md#拖拽排序) | [sortable.js](examples/sortable.js) |
| [单层操作菜单](REFERENCE.md#单层操作菜单) | [flyout.js](examples/flyout.js) |
| [可关闭的提示条](REFERENCE.md#可关闭的提示条) | [infobar.js](examples/infobar.js) |
| [可交互评分](REFERENCE.md#可交互评分) | [rating.js](examples/rating.js) |
| [可交互日历](REFERENCE.md#可交互日历) | [calendar.js](examples/calendar.js) |
| [可调整窗格分隔条](REFERENCE.md#可调整窗格分隔条) | [splitter.js](examples/splitter.js) |

完整可跑的三个页面：

| 文件 | 演示什么 | 规模 |
|---|---|---|
| [`examples/dashboard.html`](examples/dashboard.html) | **完整应用外壳**：导航窗格 + 命令栏 + 标签栏 + 指标卡 + 表格 + 侧栏 | 12 项渲染审计 |
| [`examples/settings.html`](examples/settings.html) | 表单页：输入框五态 + 开关 + 单选 + 复选 + 数字框 + 标签输入 | 15 项渲染审计 |
| [`examples/monitor.html`](examples/monitor.html) | 单列页面：指标卡 + 提示条 + 表格 | 11 项渲染审计 |

三页都通过了渲染审计和行为审计，`<style>` 里只有排版，没有一行组件外观。

---

## 快速开始

### 一条命令装进现有项目

```bash
python cobalt.py init 你的项目目录
```

会放进去这些东西，**只创建不覆盖**（已存在的文件会跳过）：

```
你的项目/
├── cobalt.css              单文件包（tokens + components）
├── cobalt-local/           你的本地覆盖，不会被上游更新覆盖
│   ├── tokens.json         换强调色、圆角（需要工具链，见下）
│   ├── rules.json          项目专属 lint 规则
│   └── README.md           怎么用
└── index.html              起手页：卡片 + 表格排序 + 对话框 + Toast
```

打开 `index.html` 就能看到效果，所有交互都是能用的（不是截图）。

> **`cobalt-local/` 里的改动要重新生成才生效，而重新生成需要工具链**
> （`cobalt.py` / `extract_core.py` / `adapt.py`）。`init` 只放 `cobalt.css`，
> 所以纯 `init` 的项目里改 `cobalt-local/tokens.json` 不会影响页面。
> 换强调色用 `python cobalt.py build --accent '#0078D4'` 再 `init 你的项目 --update`；
> 要改更多 token，就把 `cobalt/` 以 submodule 或直接复制的方式放进项目，
> 再按 `cobalt-local/README.md` 重新生成。

**升级设计系统时**：

```bash
git pull && python cobalt.py build
python cobalt.py init 你的项目目录 --update
```

`--update` 只刷新 `cobalt.css`，**绝不碰 `cobalt-local/` 和 `index.html`** ——
那是你改过的东西。

### 浏览器 / Web

**单文件**：

```html
<link rel="stylesheet" href="cobalt.css">
```

**分文件**（想单独替换 tokens 时用）：

```html
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="components.css">
```

主题与密度：

```html
<html data-theme="dark" data-density="compact">
```

### Unreal Engine 5

```bash
python adapt.py umg      # → dist/umg-tokens.json
```

导入为 DataTable，Widget 读取。
**注意**：色值已从 sRGB 转为 Linear（UE 默认色彩空间）。直接填 sRGB 数值会整体偏暗。

### 其他技术栈

见 [`integrations/stacks.md`](integrations/stacks.md)——12+ 种栈的接入方式。
共同答案都是：**把 `tokens.css` + `components.css` 放进去**，或读 `core.json` 的数值。

---

## 目录

```
cobalt/
├── 核心产物
│   ├── components.css     ★ 组件库：217 个类，40+ 组件，直接用
│   ├── tokens.css         ★ 设计变量：色值/字号/间距/圆角/动效/阴影
│   ├── tokens.json        ★ 唯一事实来源（生成上面两个 + 各平台产物）
│   ├── core.json          跨平台内核（生成物）
│   └── VERSION            版本号（四处之一）
├── 文档
│   ├── README.md          本文件
│   ├── AI-CONTRACT.md     ★ AI 协作约束（不占用项目的 AGENTS.md）
│   ├── REFERENCE.md       ★ 组件用法参考（类名/变体/子元素 + 真实 HTML，自动生成）
│   ├── SPEC.md            基础规范：颜色/字体/尺寸密度/焦点/动效/层级/图标/主题
│   ├── COMPONENTS.md      约 217 个类的视觉规格参数
│   ├── PATTERNS.md        交互模式 / 键盘 / 文案术语 / 无障碍
│   ├── RECIPES.md         结构与交互模板（HTML + JS，无 CSS）
│   ├── PLATFORMS.md       多平台架构：内核/平台边界、降级阶梯、怎么加平台
│   ├── ONBOARDING.md      从零到这个仓库能跑的完整路径
│   ├── CONTRIBUTING.md    改动流程、三条铁律、什么 PR 会被拒
│   └── CHANGELOG.md       变更记录（带版本索引）
├── 数据
│   ├── components.json    机器可读的组件清单（给 AI 查，自动生成）
│   ├── recipes.json       组合配方清单（交互可内联 js 或通过 jsFile 引用示例脚本）
│   ├── rules.json         lint 规则（数据驱动，可被本地覆盖）
│   ├── names.json         命名映射（显式查表，不启发式推导）
│   ├── api.snapshot.json  公共 API 契约快照
│   └── repo-layout.json   根目录白名单（防止随手扔文件）
├── 工具链（Python，零依赖）
│   ├── cobalt.py          ★ build / test / lint / doctor / init / ref / api
│   ├── extract_core.py    提取内核
│   ├── adapt.py           平台适配器
│   ├── local_overlay.py   cobalt-local/ 的叠加逻辑
│   ├── gen_reference.py   生成 REFERENCE.md + components.json
│   ├── api_snapshot.py    公共 API 快照
│   ├── contrast.py        对比度计算
│   └── smoke.py           运行时体检（资源可达性，lint 管不到的部分）
├── 浏览器审计（零依赖，两套实现）
│   ├── audit_render.js    渲染审计（读 getComputedStyle）
│   ├── audit_behavior.js  行为审计（真的派发事件）
│   ├── audit_runner.js    页面里的一行接入
│   ├── browser_audit.mjs  ★ CI 用：headless Chrome + CDP 跑上面两份
│   └── lint.mjs / test.mjs  Node 版检查（与 Python 版结论一致）
├── 示例
│   ├── preview.html       组件预览（全部组件可视化）
│   ├── index.html         落地页
│   ├── verify.html        产物验证
│   └── examples/
│       ├── README.md      每个示例演示什么
│       ├── dashboard.html ★ 完整应用外壳：导航 + 命令栏 + 标签 + 卡片 + 表格 + 侧栏
│       ├── tabs.js        可选的横向标签与面板切换配方
│       ├── table-selection.js  可选的本页表格批量选择配方
│       ├── sortable.js    可选的列表排序配方：拖放、点按和键盘共用一套顺序
│       ├── flyout.js      单层操作菜单与键盘焦点管理
│       ├── infobar.js     提示条独立关闭和焦点回退
│       ├── rating.js      可交互评分：单选、键盘调整、清除和悬停预览
│       ├── calendar.js    可交互日历：月份切换、选日、键盘导航和事件
│       ├── splitter.js    可调整窗格分隔条：拖动、键盘微调和双击复位
│       ├── settings.html  表单页：输入框五态 + 开关 + 单选 + 复选 + 数字框 + 标签输入
│       ├── monitor.html   单列页面（表格 + 提示条 + 指标卡）
│       └── task-brief.md  给 AI 的任务简报，可当模板改
├── 接入
│   ├── integrations/
│   │   ├── stacks.md      各语言/框架接入方式
│   │   └── ai-snippet.md  粘到你项目 AI 配置里的几行
│   ├── local-template/    ★ 复制成 cobalt-local/ 来扩展，永不被上游覆盖
│   │   ├── README.md      为什么要它、怎么用
│   │   ├── tokens.json    token 覆盖模板
│   │   └── rules.json     规则追加模板
│   └── platform/
│       ├── web.json       Web 能力与降级
│       └── umg.json       UE5 能力与降级
└── dist/                  次生产物（由 build 生成）
    ├── cobalt.css         ★ 单文件包：tokens + components 拼合
    ├── cobalt.min.css     去注释/空行版（gzip 约 12 KB）
    ├── tokens.d.ts        TypeScript 类型
    ├── tailwind.config.js Tailwind 预设
    ├── figma-variables.json
    └── umg-tokens.json    UE5 用
```

★ = 核心。

> 根目录**没有** `AGENTS.md`。那属于你的项目，不属于设计系统。
> 需要让 AI 遵守规范时，把 `integrations/ai-snippet.md` 的几行粘进你自己的配置文件。

---

## 三份规范文档的分工

| 文档 | 回答什么问题 | 什么时候读 |
|---|---|---|
| **`REFERENCE.md`** | **每个组件有哪些类名、变体、子元素，配真实 HTML** | **动手写之前先看这个** |
| `SPEC.md` | 颜色/字号/间距/圆角/阴影/动效**是什么值** | 要查 token、定布局 |
| `COMPONENTS.md` | 每个组件**长什么样、有哪些状态** | 要知道视觉规格的来由 |
| `PATTERNS.md` | **怎么用**：表单校验时机、批量操作、文案、键盘、无障碍 | 定交互流程 |
| `RECIPES.md` | **直接能跑的代码** | 动手写的时候（优先抄） |

> `REFERENCE.md` 和 `components.json` 由 `python cobalt.py ref` 从
> `components.css` + `preview.html` 自动生成。HTML 示例是从预览页抓的真实标记，
> 不是手写的 —— 所以它永远和组件库一致。自检会检查它是否过期。

---

## 改 Token

`tokens.json` 是唯一事实来源。改完按顺序重新生成：

```bash
python extract_core.py    # 1. 重新提取内核
python adapt.py web umg   # 2. 重新生成各平台产物
```

### 方式一：Python（推荐，零依赖）

```bash
python cobalt.py --version  # 只打印版本号
python cobalt.py doctor     # 体检：接入有没有配错（出问题先跑这个）
python cobalt.py build      # 生成 tokens.css 与 dist/
python cobalt.py check      # 校验 + 检查产物是否同步
python cobalt.py lint src/  # 检查代码是否符合规范
python cobalt.py init <目录> # 把设计系统装进一个项目
python cobalt.py verify     # 一次跑完：自检 + Node 交叉验证 + 浏览器审计
python cobalt.py test       # 自检（111 项）
python cobalt.py test --timing   # 附上每个段落的耗时
python cobalt.py rules      # 列出全部 lint 规则
python cobalt.py api        # 检查公共 API 是否被改动
python cobalt.py ref        # 重新生成 REFERENCE.md / components.json
python cobalt.py contrast   # 只跑颜色对比度（亮色 + 暗色）
python cobalt.py render     # 浏览器审计入口（含线上直链）
python smoke.py <页面> --root .  # 运行时体检（资源可达 + 类名存在）；加 --verbose 看检查了什么
```

### 方式二：Node（仅用于 lint 交叉验证）

```bash
node lint.mjs src/
node test.mjs
```

> **注意**：Node 版 linter 的规则写死在代码里，**不会读取 `rules.json`
> 和 `cobalt-local/rules.json`**。它只用于对同一份文件做独立交叉验证
> （两个实现结论一致本身就是一种保证）。
>
> **要扩展规则、要用 `cobalt-local/`，请用 Python 版。**

### 方式三：不用任何工具

**如果你的项目不想引入任何工具链，这是完全正当的选择。**

改 token 时：改 `tokens.json` 里的值，再用任意语言的一个小脚本把它写进
`tokens.css`（变量格式就是 `--名字: 值;`）。工具链不是必需的，**只是省事**。

> ⚠️ `tokens.css` 是产物 —— 直接手改它的值，下次 `python cobalt.py build`
> 会被 `tokens.json` 覆盖。要长期生效就改源。

---

## 换强调色

```bash
python cobalt.py build --accent '#0078D4'
```

给一个种子色，其余 9 个值按规则派生：
悬停 90% alpha、按下 80%、subtle 8%、文字色亮度下压 14%、
暗色种子色相 −8° 且亮度归一到 69%。

预设：Fluent 默认 `#005FB8`、Windows 经典蓝 `#0078D4`、Steel `#106EBE`、
Deep `#004578`、紫、青、品红。见 `SPEC.md` §1.1。

`build --accent` 改的是仓库里的 `tokens.json`。已经用 `init` 装进项目的话，
再加一步刷新项目的 `cobalt.css`：

```bash
python cobalt.py build --accent '#0078D4'
python cobalt.py init 你的项目目录 --update
```

---

## 让 AI 遵守规范

**把规范全塞给 AI 通常失败**，原因有四个：

| 问题 | 表现 | 对策 |
|---|---|---|
| 体量 | 100KB 全塞进去，注意力被稀释，开始自由发挥 | 分层，按需读 |
| 散文 vs 可判定 | 「要精密克制」——AI 对形容词免疫 | 只写可检查的规则 |
| 训练分布反扑 | 默认吐出 `#3b82f6`、`font-semibold`、`transition: all` | 显式列错误对照 |
| 没有反馈闭环 | 没人告诉它违规，下轮继续犯 | **linter** |

所以是三层，缺一层都会退化：

### 第一层：约束 —— `AI-CONTRACT.md`

> **这个文件不占用你项目的 `AGENTS.md`。** 那是项目级配置，属于项目。
> 需要时把 [`integrations/ai-snippet.md`](integrations/ai-snippet.md) 里的**几行**粘进去。

AI-CONTRACT.md 只有 ~11KB，是**索引**而非展开：十条可检查的硬约束 + 视觉签名 + 按任务查文档的表格。

### 第二层：模板 —— `RECIPES.md`

> **AI 抄代码比读散文准得多。**

5 个完整可跑的模板：CRUD 列表页、表单页、破坏性操作对话框、数据表格、Toast。
每个都带齐了 AI 最常漏的：四态齐全、加载延迟 300ms、失焦校验、焦点环、`aria-*`。

### 第三层：反馈闭环 —— `lint`

前两层是"告诉它怎么做"，这层是"告诉它做错了"：

```
src/Button.css
  ✗ 8:3   字重只能是 400 或 600
     font-weight: 700;
     → Cobalt 没有 500 和 700。见硬约束 3
  ✗ 12:15 硬编码颜色，应改用 token
     background: #3b82f6;
     → 例如 var(--accent-fill-default)。见硬约束 1
```

**每条都带规则 id、位置、原文和指向规范的提示**，AI 拿到就能自己改。

16 条 lint 规则（12 条 CSS + 4 条 Tailwind 变体：`font-bold` / `rounded-xl` / `transition-all` 等）。

### 工作流

```
你：用 Cobalt 做一个部署记录页
      ↓
AI：1. 读 AI-CONTRACT.md
    2. 按表格读 SPEC.md §3.4 + RECIPES.md 模板 A
    3. 复制模板，改业务逻辑
    4. cobalt lint src/        ← 自查
    5. 有 error → 按提示改 → 重跑到 0 error
    6. 交付
      ↓
你：只看结果，不用逐行审样式
```

### 逃生舱

**禁止偏离 = 规范被绕过**，所以给了行内指令，且必须写明理由：

```css
/* cobalt-ignore-next-line no-hardcoded-color -- Mica 材质演示，渐变必须用实色 */
background: linear-gradient(135deg, #1b3a5c, #0e2233);
```

同一处反复忽略同一规则 → 说明规范有缺口 → 去改 `tokens.json`，而不是到处加 ignore。

---

## 设计语言要点

最容易做错的几处（完整见 `SPEC.md`）：

1. **输入框聚焦只改底边**（2px 强调色 + 背景变亮），其余三边不动
2. **控件底边描边比其余三边深**——Fluent 特有的下沉感
3. **按钮字重是 400**，不是 600
4. **字重只有 400 和 600**，没有 500/700
5. **文本色是带 alpha 的黑/白**，不是固定灰，否则 Mica 上叠加会错
6. **焦点环是双圈**：1px 内圈 + 2px 外圈，亮色「白内黑外」，暗色反过来
7. **阴影两段式**：大范围柔和 + 2px 贴边
8. **选中指示条是 3×16 胶囊**，圆角 1.5px
9. **动效进入用 decelerate，离开用 accelerate**，不是同一条曲线
10. **暗色下强调色变亮、其上的文字转黑**

---

## 自检

验证分三层，**每层能抓的东西不一样**。

### 第 1 层：源码（进 CI）

```bash
python cobalt.py test      # 111 项
node test.mjs              # 18 项（含浏览器启动失败后的临时目录回收）
```

三层一起跑（含浏览器审计）：

```bash
python cobalt.py verify
```

111 项跑完十几秒（数字随检查增多在涨，**别当承诺**）。
大头是起子进程（doctor / 两个 linter / node 语法检查）和逐文件扫描
（UTF-8 / 换行 / 目录树），纯逻辑检查本身不到 2 秒。
想知道具体哪段慢：

```bash
python cobalt.py test --timing
```

| 关注点 | 防的是什么 |
|---|---|
| token 断言（字重 / 间距网格 / 圆角 / 亮暗对称 / 密度单调） | 值写错 |
| `tokens.css` 与 `tokens.json` 同步 | 改了源忘了生成 |
| 组件样式只存在于 `components.css` | **两套真相漂移**（真发生过） |
| linter 能抓到故意写坏的代码 | 规则失效但没人知道 |
| **注释里的文字不触发规则** | 注释腐烂后压制检查 |
| `cobalt-ignore` 行为正确（含区间） | 逃生舱坏了 |
| 文档里每个 `var(--token)` / `cb-` 类名都真实存在 | 文档写了不存在的东西 |
| 公共 API 与快照一致 | **AI 改名毁掉所有下游** |
| **每处 `outline: none` 都有焦点兜底** | 键盘用户看不到焦点 |
| **控件高度必须跟随密度** | 切密度时尺寸不齐 |
| **组件内边距只能落在 4 或 2 的网格上** | 随手写的 5px / 7px |
| 组合配方合法（类名存在、JS 语法） | 抄了跑不起来的模板 |
| **能在 Python 3.11 上解析** | 本地 3.12 掩盖语法错误 |
| 版本号四处一致 / 根目录无散落产物 / 资源不 404 | 发版与整洁 |

### 第 2 层：渲染（需要真浏览器）

```
https://521tnt.github.io/cobalt/preview.html?audit
```

**40 项**。读 `getComputedStyle`，检查浏览器计算出的样式。对比度按文字与各层纯色背景的透明度合成，不采样图片或滤镜。

密度是否真的三档递增、对比度是否真的达标（用渲染色算）、
布局是否溢出、**聚焦时外观是否真的变化**（差分法：聚焦前后必须不同）。

### 第 3 层：行为（需要真浏览器）

同一个链接，一起跑。**335 项**。真的派发事件、真的断言结果。

**两个脚本都可以拿去测你自己的页面** —— 页面里没有的组件会自动跳过，
并明确告诉你跳过了多少项（而不是静默报假失败）。

给你的页面加自检，只要一行：

```html
<script src="audit_runner.js" defer></script>
```

然后访问 `你的页面.html?audit`。runner 会从**自己所在的目录**加载两份审计，
所以放在哪都行。示例见 `examples/monitor.html?audit`。

配方里的 JS 真的跑一遍：拖放高亮、确认框精确匹配、批量计数、
[拖拽排序](REFERENCE.md#拖拽排序)检查取消时顺序不变、放下后位次与事件一致、按钮移动后焦点跟随；
[可交互评分](REFERENCE.md#可交互评分)检查点击、键盘、清除和预览状态，
[可交互日历](REFERENCE.md#可交互日历)检查月份切换、选日、键盘和事件，
[可调整窗格分隔条](REFERENCE.md#可调整窗格分隔条)检查键盘步长、边界、拖动与复位；还会验证键盘导航与弹层关闭后的焦点恢复。

**第 2、3 层也在 CI 里跑** —— 而且没有引入 Playwright 这类重依赖：

```bash
node browser_audit.mjs
```

做法是直接驱动 Chrome 自带的 DevTools Protocol：Node 22+ 自带
WebSocket 和 fetch，`browser_audit.mjs` 内置一个极简静态服务器，
拉起 headless Chrome，把两份审计注入页面，读结果、定退出码。

**一行 npm 都不用装**，和库本身的零依赖哲学一致。
CI 的 Linux / Windows 任务都会跑；本机没装浏览器则跳过（不算失败）。

每次审计使用独立的临时浏览器配置和自动分配的调试端口。正常结束或出现错误时，先等待本次浏览器退出，再回收本次配置目录；清理失败会报告路径并返回非零退出码。`--keep` 仅保留页面断言失败时的截图，不保留浏览器配置。空间紧张时，可在当前终端把 `TEMP`、`TMP`（Windows）或 `TMPDIR`（macOS / Linux）指向有足够空间的可写目录。

默认会跑**四个页面**：`preview.html`（组件全集）和 `examples/` 下的三个示例页
（dashboard / settings / monitor —— 拿这个库搭出来的完整页面）。都要绿 —— 只测组件预览是不够的，
真正会出问题的是「组件都对，拼起来不对」。

自动化入口在仓库预览页额外检查强制配色（33 项）、增强对比度（3 项）、两倍文字与跨年日历（5 项），并通过浏览器输入通道检查原生滑块（14 项）、评分键鼠（12 项）、日历键鼠（9 项）、分隔条键鼠（9 项）、表格键盘选择（4 项）、键盘排序和手柄拖放（各 4 项）。设置页另测数字框放大（1 项）。这些固定样本不计入上面的通用审计；`?audit` 和 `--url` 不会替换使用者的系统配色或模拟指针操作。

预览页和部署控制台还会分别在 390px、640px 宽度检查窄屏标签导航与两倍文字（每页共 14 项）。除滚动、焦点往返、禁用和阅读方向外，检查可见键值的实际文字边界，预览还检查列表名和树节点。

菜单另测 8 项键鼠输入，覆盖 Tab / Shift+Tab 移出、点击触发器、Enter 与空格激活。提示条检查播报区、关闭后的实际可见性与焦点恢复：预览 7 项，部署控制台与监控各 4 项。

也可以指向你自己的页面（跨域也行，审计是内联注入的）：

```bash
node browser_audit.mjs --url http://你的页面
node browser_audit.mjs --reduced-motion      # 强制模拟"减少动效"再跑一遍
```

### 关于检查编号

`cobalt.py test` 输出的编号是**稳定 ID**，用于在 CHANGELOG 里追溯
（例如「检查 31」）。它们**不按执行顺序排列** —— 新检查插在语义相关的位置，
而不是文件末尾。以标题为准，不要以序号为准。

---

## 贡献

**这个仓库设计成 AI 也能改。** 但能改不等于随便改。

请读 [`CONTRIBUTING.md`](CONTRIBUTING.md)，它包含：

- 三条铁律（API 是契约 / 组件样式单一来源 / 必须过门禁）
- 四种改动场景的具体步骤
- 在下游项目发现问题时该走哪条路径
- 什么 PR 会被拒

一句话版本：

```bash
python cobalt.py test        # 改之前确认基线是绿的
# …改动…
python cobalt.py api --update   # 如果动了公共 API（并升版本 + 写 CHANGELOG）
python cobalt.py test        # 必须全绿
```

CI 会跑同一套检查，**红了不会合并**。

---

## CI

仓库自带 [`.github/workflows/validate.yml`](.github/workflows/validate.yml)：

```
python cobalt.py test                     全套自检
node test.mjs                             Node 版交叉验证
node browser_audit.mjs                    渲染 40 + 行为 335，另测配色、放大、日期、滑块、评分、日历、分隔条、选择、排序、菜单、提示条与窄屏标签
node browser_audit.mjs --reduced-motion   减少动效：行为 334（不测渐隐中间帧）
python extract_core.py && python adapt.py web
git diff --exit-code tokens.css core.json 产物必须与源同步
python cobalt.py api                      公共 API 必须是快照里的样子
python cobalt.py lint components.css examples/ preview.html index.html verify.html
版本号四处一致（VERSION / tokens.json / CHANGELOG / 快照）
全部文件 LF 换行
python cobalt.py ci-summary --run-id "$GITHUB_RUN_ID"   汇总判定（区分真失败 / 没排上队）
```

最后两条防止：发了新组件却没升版本、Windows 上编辑把文件改成 CRLF。

### 关于 macOS 任务

三个平台都跑（路径处理在三个平台上不一样，这是真的踩过的坑）。

但 **macOS runner 很少**，GitHub 自己写着 capacity constraints —— 排队超过约 15 分钟
会被平台直接取消，那种取消**一步都没执行**。

所以汇总任务分开判：

| 情况 | 判定 |
|---|---|
| `cancelled` 且 0 个步骤 | 基础设施问题 → **警告**，不算红 |
| 其他非 success | 真失败 → **红** |

不这么分，CI 会因为「没排上队」天天红 —— 而天天红的 CI 等于没有 CI。

> **分支保护要挂的是 `全部通过` 这个检查**，不是整个 run 的状态。
> macOS 被排队取消时，`全部通过` 仍然是绿的（带一条警告）——
> 而 run 页面上会显示红，那是 GitHub 把被取消的作业算进了 run 结论，
> 不代表代码有问题。
