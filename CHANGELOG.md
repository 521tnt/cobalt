# Changelog

本文件记录所有值得注意的变更。格式参考 [Keep a Changelog](https://keepachangelog.com/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

**版本规则**

| 类型 | 何时 | 例子 |
|---|---|---|
| **MAJOR** | 重命名/删除 `cb-*` 类、`--*` 变量，或改变必需的 HTML 结构 | `.cb-input` → `.cb-textbox` |
| **MINOR** | 新增组件、新增变体、新增 token、新增平台 | 新增 `cb-timeline` |
| **PATCH** | 修视觉 bug、调整值、改文档 | 修复危险按钮悬停不可见 |

---

## [1.0.0] — 2026-12-13

首个可用版本。

### 新增

**组件库（这是本版本的核心）**
- `components.css`：1371 行 / 277 条规则 / 153 个类
  - 按钮：`cb-btn` + accent / subtle / danger / icon 变体，五态齐全
  - 输入：`cb-textbox`、`cb-searchbox`、`cb-combobox`、`cb-numberbox`、`cb-checkbox`、`cb-radio`、`cb-toggle`
  - 容器：`cb-card`、`cb-chart-card`
  - 列表：`cb-listview`、`cb-list-item`、`cb-datagrid`、`cb-bulkbar`
  - 展示：`cb-badge`、`cb-chip`、`cb-tag`、`cb-avatar`、`cb-status`、`cb-stat`、`cb-empty`、`cb-skeleton`、`cb-progressbar`、`cb-ring`
  - 反馈：`cb-infobar`、`cb-toast`、`cb-tooltip`
  - 浮层：`cb-dialog`、`cb-drawer`、`cb-flyout`、`cb-menu-item`
  - 导航：`cb-navview`、`cb-nav-item`、`cb-tabs`、`cb-breadcrumb`、`cb-palette`
  - 布局原语：`cb-page`、`cb-page-head`、`cb-toolbar`、`cb-stack`、`cb-row`、`cb-grid`

**设计变量**
- `tokens.css`：170 个 CSS 变量
- 亮/暗双主题、三档密度（compact / default / spacious）
- 高对比度与减弱动效支持

**工具链**
- `cobalt.py`：零依赖 Python 工具（test / lint / build / check / api / rules）
- `smoke.py`：运行时体检（资源可达、类名存在、组件引用一致性）
- `api_snapshot.py`：公共 API 契约快照
- `lint.mjs` / `test.mjs`：Node 版独立实现（用于交叉验证）

**跨平台**
- `platform/web.json`、`platform/umg.json`（UE5）
- 声明式降级规则，每项都带理由

**AI 协作**
- `AI-CONTRACT.md`：给 AI 的硬约束（不占用下游项目的 `AGENTS.md`）
- `integrations/ai-snippet.md`：粘到项目 AI 配置里的几行
- `local-template/`：`cobalt-local/` 覆盖层模板 —— 项目级调整永不被上游覆盖

### 修复

开发过程中发现并修复的问题（记录在此以便不再重犯）：

- 危险按钮在暗色/亮色下悬停时背景被 `.cb-btn:hover` 覆盖，配浅色文字导致几乎不可见
  → 补齐 `--system-critical-hover` / `--system-critical-active`，并显式定义 hover/active
- `--system-solid-neutral` 被使用但从未定义（idle 状态点实际透明）
  → 补入 tokens（亮 `#8A8A8A` / 暗 `#9D9D9D`）
- `RECIPES.md` 中有 545 行重复的组件 CSS，且用了另一套命名（`cb-input` vs `cb-textbox`）
  → 全部删除，组件样式只保留在 `components.css`
- Node 与 Python 两套生成器各自维护命名映射，产物漂移
  → 删除 Node 生成器，`names.json` 成为唯一命名来源
- Windows 下 Python 写文件产生 CRLF，与 Node 产物不一致
  → 统一 LF
- **测试夹具用文件系统绝对路径当 `href`，只在 Linux 上炸**（CI 第一次跑红就是这个）
  - Windows 上 `D:/...` 开头被当作相对路径，local 测试全绿
  - Linux 上 `/home/runner/...` 开头被当作 URL 绝对路径，又拼了一次 web_root，路径变成双份
  → 改成相对路径 `../tokens.css`；并把 CI 扩成 ubuntu + windows + macos 三平台矩阵
- JSON 读取不支持 BOM，而 PowerShell 的 `Set-Content -Encoding UTF8` 默认写 BOM
  → 表现为 `cobalt-local/rules.json` 静默失效（只打印一行警告，规则不生效）
  → 全部 JSON 读取改 `utf-8-sig`（39 处）

### CI

- 三平台矩阵（ubuntu-latest / windows-latest / macos-latest），`fail-fast: false`
- 门禁：全套自检、产物同步、API 快照、lint、版本号一致性、LF 换行
- 汇总 job `全部通过`，可用于 main 分支的必需检查

> 教训：**跨平台的东西必须在每个平台上验证。** 上面那个路径 bug 在 Windows 上
> 永远测不出来，而 CI 第一次跑就抓到了。

### 已知限制

- **Mica 无法跨平台**：需要 Windows 桌面窗口合成器，Web/UE/Qt 都没有，已按声明式规则降级为实色
- **亚克力在 Web 是近似**：用 `backdrop-filter` 模拟，不是系统级材质
- **UMG 不支持阴影**：降级为 1px 描边保层级语义
- **组件库的视觉验证依赖人工**：`preview.html` 和 `examples/` 需要人眼确认
- **`preview.html` 里有一份内联的组件样式**（历史原因：`components.css` 最初从它提取而来）。
  这不是理想结构，但**已被强制约束住**：
  - 检查 14f：组件库新增的类必须能在 preview 里看到
  - 检查 14g：两边每个类的每条声明必须逐字一致（当前 82/82）
  任一条件不满足，CI 就红。所以它不会变成「两份互相漂移的实现」，
  只会是「同一份内容，两种写法」。
  彻底消除需要把 preview 改成引用 `components.css`，但那要人眼确认视觉没变，
  等有人能实际看一眼再做。
