# 任务：用 Cobalt 设计语言做一个「服务监控面板」页面

## 背景

Cobalt 是一套设计语言，位于 `cobalt/` 目录。它的架构是：

```
tokens.json  →  core.json  →  adapt.py  →  各平台产物
（唯一事实来源）  （跨平台内核）   （适配器）    tokens.css / umg-tokens.json ...
```

**你不需要理解全部细节。** 只需要知道三条：

1. `tokens.css` 是**已生成的完整产物**，直接 `<link>` 就能用，不需要跑任何构建
2. 样式必须引用 `var(--token)`，禁止硬编码色值/尺寸
3. 写完必须跑 `python cobalt/cobalt.py lint <你的目录>`，0 error 才算完成

## 你要做什么

创建一个 `demo/monitor.html`，实现一个服务监控面板。

### 内容要求

- 顶部：页面标题「服务监控」+ 刷新按钮（更新图标 `&#xE72C;`）
- 一个 4 列的指标卡区：在线服务 / 请求速率 / 平均延迟 / 错误率
- 一个服务列表，每行显示：服务名、状态点、版本、请求数、错误率
- 至少 6 行数据，状态涵盖 运行中 / 降级 / 失败

### 硬性要求

- `<link rel="stylesheet" href="../cobalt/tokens.css">`
- `<html data-density="default">`，且**切到 compact 不能破版**
- **所有**颜色、间距、尺寸、圆角、阴影引用 `var(--token)`
- 字重只用 `var(--font-weight-regular)` / `var(--font-weight-semibold)`
- 按钮高度用 `var(--control-height)`，不要写死 px
- 数字列右对齐 + `font-variant-numeric: tabular-nums`
- 所有可交互元素有 `:focus-visible { outline: none; box-shadow: var(--focus-ring); }`
- 状态用 8px 方块色点 + 文字，**不要彩色胶囊标签**
- 图标按钮加 `aria-label`

### 完成标准

```bash
python cobalt/cobalt.py lint demo/
# 必须 0 error
```

## 动手前先读

按顺序读这三个文件的相关部分（**不要全读，按需**）：

1. `cobalt/AI-CONTRACT.md` —— 十条硬约束 + 视觉签名（约 11KB，全读）
2. `cobalt/RECIPES.md` —— **优先抄模板 A（CRUD 列表页）和组件 CSS**，别凭记忆写
3. `cobalt/COMPONENTS.md` §B11（Stat/KPI 卡片）—— 指标卡的规格

查 token 值用 `cobalt/tokens.css`（搜 `--` 开头的行）。

## 交付

- `demo/monitor.html`
- lint 结果截图或输出（0 error）

## 如果发现规范有缺口

不要静默绕过。按 `AI-CONTRACT.md` §9：
1. 先按规范实现
2. 在交付说明里指出冲突点
3. 需要忽略时用 `/* cobalt-ignore-next-line <rule> -- 理由 */`
