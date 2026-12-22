# 把 Cobalt 接入你项目的 AI 配置

各 AI 编码工具读不同的文件。**这些文件属于你的项目**，Cobalt 不去占用它们。

把下面这段粘到你项目对应的文件里即可（**只有这几行，不是整个规范**）：

---

## 粘贴内容

````markdown
## 界面开发

本项目界面使用 **Cobalt 组件库**，位置 `<路径>/cobalt/`。

**引用（必须）**
```html
<link rel="stylesheet" href="<路径>/cobalt/tokens.css">
<link rel="stylesheet" href="<路径>/cobalt/components.css">
```

**规则**
- 界面元素**一律用 `components.css` 里现成的 `cb-` 类**，先查有哪些类再动手
- **不要自己写组件的样式**：颜色、圆角、阴影、间距、悬停/焦点/禁用态都已在组件库里
- 页面里只允许写**布局**（栅格、flex、间距），不允许写组件外观
- 组件库里真没有才自己写，且只能用 `var(--token)`；并在交付说明里指出缺什么
- 页面必须同时支持 `data-theme` 与 `data-density`

**交付前必须跑**
```bash
python <路径>/cobalt/cobalt.py lint <改动目录>      # 必须 0 error
python <路径>/cobalt/smoke.py <页面> --root <web根>  # 资源/类名必须可达
```
````

把 `<路径>` 换成实际位置，例如 `D:/AiWorkSpace/cobalt/`。

---

## 为什么这段的第一条是「查组件库」

这是整套东西唯一真正重要的约定。

如果 AI 只是「按规范写样式」，它每个页面都要重新手写一遍按钮/卡片/表格，
每次手写都可能写错，只能靠 linter 事后抓 —— 而 linter 抓不到「看起来不对」。

如果 AI 用的是组件库，**样式根本不在它的控制范围内，所以也不可能写错**。

实测对比（同一份「服务监控」页面）：

| | 手写样式 | 用组件库 |
|---|---|---|
| 自定义 CSS 规则 | 35 条 | 1 条（只有布局） |
| 样式声明 | 120 个 | 3 个 |
| 手写「组件外观」（颜色/圆角/阴影/字重） | **40 处** | **0 处** |

---

## 各工具对应的文件名

| 工具 | 文件 |
|---|---|
| 通用 / 多工具 | `AGENTS.md` |
| Claude Code | `CLAUDE.md` |
| Cursor | `.cursorrules` 或 `.cursor/rules/*.mdc` |
| GitHub Copilot | `.github/copilot-instructions.md` |
| Windsurf | `.windsurfrules` |
| Cline / Roo | `.clinerules` |
| Zed | `.rules` |
| Gemini CLI | `GEMINI.md` |

---

## 为什么只粘几行

规范本体（`SPEC.md` / `COMPONENTS.md` / `PATTERNS.md`）加起来约 82KB。
全塞进项目配置会：

1. **挤占上下文**——每轮都加载，注意力被稀释，AI 开始自由发挥
2. **无法维护**——规范更新后，散落在各项目的副本全部过期

所以配置里只放**指针 + 最关键的几条**，让 AI 按需去读。`AI-CONTRACT.md` 就是为此设计的：
它本身也只有 ~10KB，是**索引**而非展开。

---

## 如果项目里已经有一份 AGENTS.md

直接在合适的位置追加「粘贴内容」那一节即可，不要覆盖原有内容。
项目级约定（构建命令、代码风格、测试要求）优先级更高，不冲突。
