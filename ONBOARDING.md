# 接入 Cobalt：从零到第一个页面

这份文档假设：**你有一个项目，想让 AI（或你自己）照着 Cobalt 的规范做界面。**

---

## 第 0 步：把 cobalt 目录放进项目

Cobalt 是**纯文件**，没有安装步骤。

```
你的项目/
├── cobalt/              ← 整个目录拷进来（或做 git submodule）
│   ├── tokens.css       ← 已生成的产物，直接可用
│   ├── tokens.json      ← 唯一事实来源
│   ├── AI-CONTRACT.md   ← AI 的约束
│   ├── RECIPES.md       ← AI 抄代码用的模板
│   └── ...
├── src/
└── ...
```

```bash
# 方式一：直接拷
cp -r <cobalt仓库>/cobalt 你的项目/cobalt

# 方式二：git submodule（推荐，方便跟进更新）
git submodule add <cobalt仓库地址> 你的项目/cobalt
```

**不需要 `npm install`，不需要构建。** `tokens.css`（变量）和 `components.css`
（组件外观）都是已生成好的产物，直接可用。

> **也可以只放一个文件**：把 `dist/cobalt.css`（或更小的 `dist/cobalt.min.css`）拷进项目，
> 一个 `<link rel="stylesheet" href="cobalt.css">` 就够 —— 它是两者按顺序拼好的。
> 或者一条命令：`python cobalt.py init 你的项目目录`（放好 CSS + 起手页 + `cobalt-local/`
> 覆盖模板，见 README「快速开始」）。上面两种方式适合要跟着上游更新的场景。

---

## 第 1 步：让 AI 知道规范的存在

各 AI 工具读不同文件。**把下面几行粘到你项目对应的配置文件里**（不要粘整个规范）：

```markdown
## 界面开发约定

本项目界面使用 **Cobalt** 设计语言，规范位于 `cobalt/`。

- 动手前读 `cobalt/AI-CONTRACT.md`（十条硬约束 + 视觉签名）
- 写界面时**优先抄 `cobalt/RECIPES.md` 的模板**，不要凭记忆写样式
- 所有颜色/间距/尺寸/圆角/阴影必须引用 `var(--token)`，禁止硬编码
- 页面必须支持 `data-theme` 与 `data-density`
- **交付前必须跑**：
  ```
  python cobalt/cobalt.py lint <改动目录>        # 必须 0 error
  python cobalt/smoke.py <页面> --root <web根>   # 资源可达性
  ```
```

| 工具 | 粘到哪个文件 |
|---|---|
| Claude Code | `CLAUDE.md` |
| Cursor | `.cursorrules` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Windsurf | `.windsurfrules` |
| Cline / Roo | `.clinerules` |
| 通用 | `AGENTS.md` |

> **注意**：`cobalt/` 目录里**没有** `AGENTS.md`。那是项目级配置，属于你。
> 这么设计是为了避免设计系统霸占项目的 AI 配置文件。

---

## 参考实现：`examples/`

`cobalt/examples/` 里有两个可以直接用的东西：

| 文件 | 用途 |
|---|---|
| `monitor.html` | 一个完整的示例页面（服务监控面板）。**已通过 lint + smoke**，可以直接看它怎么组织结构、引用 token |
| `task-brief.md` | 我给 AI 写的任务简报。**照它改**，比从零写更不容易漏项 |

给 AI 写简报时，可以直接说：「照着 `cobalt/examples/task-brief.md` 的格式写，
参考 `cobalt/examples/monitor.html` 的结构。」

---

## 第 2 步：给 AI 写任务简报

**这一步决定成败。** 简报要包含四件事：

### 模板

```markdown
# 任务：用 Cobalt 做 <页面名>

## 你要做什么
创建 `<文件路径>`，实现 <功能描述>。

## 内容要求
- <具体到有哪些区块、哪些数据>
- <至少几行、涵盖哪些状态>

## 硬性要求
- `<link rel="stylesheet" href="/cobalt/tokens.css">`
- `<link rel="stylesheet" href="/cobalt/components.css">`
- `<html data-density="default">`，切 compact 不能破版
- 所有颜色/间距/尺寸/圆角/阴影引用 `var(--token)`
- 字重只用 `var(--font-weight-regular)` / `var(--font-weight-semibold)`
- 按钮高度用 `var(--control-height)`，不写死 px
- 数字列右对齐 + `font-variant-numeric: tabular-nums`
- 可交互元素有 `:focus-visible { outline: none; box-shadow: var(--focus-ring); }`
- 图标按钮加 `aria-label`

## 动手前先读
1. `cobalt/AI-CONTRACT.md`（全读，约 11KB）
2. `cobalt/RECIPES.md` —— **抄模板 A（CRUD 列表页）和组件 CSS**
3. `cobalt/COMPONENTS.md` §<相关组件>

## 完成标准
```bash
python cobalt/cobalt.py lint <目录>     # 0 error
python cobalt/smoke.py <页面> --root .  # 0 error
```
```

### 为什么每一条都必要

| 简报里的内容 | 不写会怎样 |
|---|---|
| 「优先抄 RECIPES.md」 | AI 凭记忆写样式 → 一堆 `#3b82f6` |
| 「必须跑 lint」 | AI 交付一堆违规，你逐行审 |
| 「切 compact 不能破版」 | 写死 `height: 32px`，密度切换失效 |
| 「先读 AI-CONTRACT.md」 | AI 不知道十条约束，第一轮全违规 |
| 具体的数据内容 | AI 编造或留空，你还得补 |

---

## 第 3 步：AI 的执行循环

AI 应该这样做（**把这段也放进简报里**）：

```
1. 读 AI-CONTRACT.md
2. 按需读 SPEC.md / COMPONENTS.md / RECIPES.md 的相关部分
3. 抄最接近的模板，改业务逻辑
4. python cobalt/cobalt.py lint <目录>     ← 自查
5. 有 error → 按提示改 → 重跑，直到 0 error
6. python cobalt/smoke.py <页面> --root .  ← 查资源可达性
7. 交付
```

**第 4 步是关键。** lint 的每条错误都带规则名、位置、原文、以及指向规范的提示，AI 拿到就能自己改。

---

## 第 4 步：你验收什么

AI 交付后，你只需要看四件事（**不用逐行审样式**）：

### 1. lint 与 smoke 输出

```bash
python cobalt/cobalt.py lint <目录>
python cobalt/smoke.py <页面> --root . --verbose
```

必须都是 `0 error`。

### 2. 视觉验证（Tab 走一遍）

```
[ ] 焦点环处处可见（不能有元素 Tab 到但看不到焦点）
[ ] 切 data-density="compact" 不破版
[ ] 切 data-theme="dark" 正常
[ ] 缩放到 200% 不破版
```

### 3. 空 / 加载 / 错误三态是否都实现

AI 最常只写"数据态"。检查页面有没有 empty / loading / error 的处理。

### 4. 文案

```
[ ] 按钮用动词（「保存」不是「确定」）
[ ] 错误信息含「原因 + 怎么办」
[ ] 术语符合 PATTERNS.md §3.1 的术语表
```

---

## 常见失败模式与对策

**先跑这一步**：`python cobalt/cobalt.py doctor`

它会告诉你文件齐不齐、产物同不同步、`cobalt-local/` 放对没有、页面引用对不对。
下面是不能自动发现的部分。

| 症状 | 原因 | 对策 |
|---|---|---|
| AI 交付一堆硬编码色值 | 简报里没让它跑 lint | 简报加上「必须 0 error」 |
| 页面样式全丢，但 lint 通过 | `href` 路径不对 | 跑 `smoke.py --root <web根>` |
| AI 自己发明 token 名 | 没读 tokens.css | 简报里说「查 token 搜 tokens.css」 |
| 密度切换破版 | 写死了 px 高度 | lint 的 `no-hardcoded-control-height` 会警告 |
| AI 说「已完成」但没跑检查 | 简报没写完成标准 | 完成标准里写死命令 |
| 加载时页面闪烁 | 没做 300ms 延迟 | 抄 RECIPES.md 模板 A 的 `load()` |
| 表单边打字边报错 | 没读 PATTERNS.md §1.1 | 简报里点名表单相关章节 |

---

## 完整的最小工作示例

假设你要做一个「订单列表页」，项目是 Django：

```bash
# 1. 放入 cobalt
cp -r ~/cobalt 你的项目/cobalt

# 2. 在你项目的 CLAUDE.md 里粘上面第 1 步的那几行

# 3. 写简报，交给 AI

# 4. AI 交付后验收
python cobalt/cobalt.py lint templates/
python cobalt/smoke.py templates/orders.html --root static/
```

模板里这样引用：

```django
{# templates/base.html #}
{% load static %}
<!doctype html>
<html lang="zh-CN" data-density="default">
<head>
  <link rel="stylesheet" href="{% static 'cobalt/tokens.css' %}">
  <link rel="stylesheet" href="{% static 'cobalt/components.css' %}">
</head>
```

把 `tokens.css` 和 `components.css` 拷到 `static/cobalt/` 下（Django 的静态文件机制需要）。

---

## 你不需要做的事

- ❌ 不需要 `npm install`
- ❌ 不需要构建步骤
- ❌ 不需要让项目绑定任何语言/框架
- ❌ 不需要读完 100KB 规范（AI 按需读）
- ❌ 不需要手写 `tokens.css`（已生成）

## 你可能需要做的事

- ✅ 改 `tokens.json` 换强调色 → `python cobalt/extract_core.py && python cobalt/adapt.py web`
- ✅ 加新平台 → 写 `platform/xxx.json` + 生成器（见 `PLATFORMS.md` §3）
- ✅ 规范有缺口 → 改 `tokens.json`，不要在页面里加 `cobalt-ignore`

---

## 第 5 步：让这套东西自己进化（重要）

到这里你会发现一个循环：

```
你发现问题 → 告诉 AI → AI 修好 → 过一会儿 AI 又犯同样的错
```

或者：

```
你发现问题 → 报告上游 → 等修复发布 → 拷回项目 → 本地改动要重做
```

**两个问题，两种解法。**

### 解法一：不拷贝，用 submodule

拷贝 = **在那一刻分叉**。之后上游的修复到不了你这边，你的改动也回不去。

```bash
# 首次
git submodule add <cobalt 仓库地址> cobalt

# 更新（拉取上游修复，几秒钟）
git submodule update --remote cobalt
```

因为你所有本地改动都在 `cobalt-local/`（见下），而它不属于 submodule，
**所以更新永远不冲突**。

### 解法二：每个 bug 变成一条规则

**这是解决「AI 反复犯同一个错」的唯一可靠办法。**

AI 修完就忘。但如果把那个 bug 变成一条 lint 规则，它想重犯时 linter 立刻拦住。

建立你自己的覆盖层：

```bash
cp -r cobalt/local-template  cobalt-local      # 注意：放项目根，不要放进 cobalt/ 里
```

> ⚠️ **submodule 场景必须放子模块外面**（上面这个命令就是）。放进 `cobalt/` 里的话，
> `git submodule update --remote` 或重新 clone 时会被一起覆盖掉 ——
> 详见 `local-template/README.md`。

`cobalt-local/` **永远不会被上游更新覆盖**。里面两个文件：

| 文件 | 作用 |
|---|---|
| `tokens.json` | 只写要改的键，深合并到基线之上（如换强调色） |
| `rules.json` | 追加 / 覆盖 / 禁用 lint 规则 |

#### 实际怎么用

假设 AI 又把间距写死了：

```css
padding: 16px;     /* 应该是 var(--space-4) */
```

不要只是让它改。**加一条规则**到 `cobalt/cobalt-local/rules.json`：

```json
{
  "rules": [
    {
      "id": "no-raw-px-in-spacing",
      "severity": "warning",
      "message": "本项目不允许写死间距，必须用 var(--space-N)",
      "hint": "例如 var(--space-4)",
      "pattern": "\\b(?:margin|padding)\\s*:\\s*\\d+px"
    }
  ]
}
```

从此 AI 每次跑 lint 都会被这条规则拦住，**不需要等我发布新版本**。

#### 三种操作

| 想做什么 | 怎么写 |
|---|---|
| 追加新规则 | `rules` 数组里加一条，用新的 `id` |
| 覆盖内置规则 | `rules` 里用相同的 `id` |
| 禁用内置规则 | `disable: ["rule-id"]` |

#### 验证你的规则

不用猜正则写对没有：

```bash
python cobalt/cobalt.py rules              # 列出全部规则（本地规则会标 (本地)）
python cobalt/cobalt.py rules 某个文件      # 试跑：这个文件会命中哪些
```

#### 规则能表达什么

绝大多数「某处不该出现什么」都能表达：

```json
{
  "pattern": "要匹配的正则",

  "unlessMatch": ["本行也命中这些就跳过"],
  "unlessFile": ["文件名命中则整个文件跳过"],
  "unlessSelector": ["所在 CSS 选择器命中则跳过"],

  "capture": 1,
  "compare": { "op": "gt", "value": 8 },

  "contextLines": 4,
  "contextRequire": "box-shadow"
}
```

完整字段说明在 `cobalt/rules.json` 的 `$ruleFormat` 里。

### 这个循环长什么样

```
AI 犯了个错
    ↓
你发现
    ↓
加一条规则到 cobalt-local/rules.json
    ↓
AI 再犯 → lint 报错 → AI 自己改掉
    ↓
这个问题从此不会再出现，也不需要我在回路里
```

**规则是可积累的资产。** 用久了你的 `cobalt-local/rules.json` 就是你项目
「踩过的坑」的完整清单，而且是对 AI 强制生效的。

