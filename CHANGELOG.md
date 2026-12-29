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

**版本索引**

| 版本 | 日期 | 一句话 |
|---|---|---|
| 2.132.1 | 2026-12-29 | 示例脚本纳入语法检查，强制配色覆盖分隔条焦点 |
| 2.132.0 | 2026-12-29 | 分隔条可拖动、键盘微调并派发 resize |
| 2.131.0 | 2026-12-29 | 日历可选交互：月份切换、选日、键盘导航与事件 |
| 2.130.0 | 2026-12-29 | 评分控件支持单选键盘操作、清除与事件 |
| 2.129.1 | 2026-12-26 | 浏览器审计先等进程退出再回收临时配置 |
| 2.129.0 | 2026-12-26 | 菜单移焦自动收起，提示条可独立关闭并恢复焦点 |
| 2.128.0 | 2026-12-25 | 列表排序支持键盘与点按，取消拖动保留原顺序 |
| 2.127.0 | 2026-12-25 | 表格选择跟随复选框，列表和树区分当前项，长标识符可换行 |
| 2.126.0 | 2026-12-25 | 标签切换真实面板，窄屏导航与焦点保持可见 |
| 2.125.0 | 2026-12-25 | 原生滑块可直接复制，支持拖动、触摸与表单重置 |
| 2.124.0 | 2026-12-25 | 强制配色下保留键盘焦点和选中态，改善小字与放大阅读 |
| 2.123.0 | 2026-12-25 | a11y 低危：`.cb-slider` 从「纯 div」变成真的可操作滑块 |
| 2.122.0 | 2026-12-25 | a11y 审计里剩下的「可疑」项，修了 2 条 |
| 2.121.0 | 2026-12-25 | 第八轮 a11y 审计剩下的中危 4 条（#5 #6 #9 #10） |
| 2.120.0 | 2026-12-25 | 第八轮子代理审计：AX 无障碍树完整走查（12 条，本轮修 7） |
| 2.119.0 | 2026-12-25 | `doctor` 里还写着「行为 149 项」 |
| 2.118.0 | 2026-12-25 | `cobalt.min.css` 的第一次行为烟测 |
| 2.117.0 | 2026-12-25 | 新用户审计的最后一条：REFERENCE 的「子元素」有假后代 |
| 2.116.0 | 2026-12-25 | 第七轮子代理审计：只读文档从零建页面（12 条，修 11） |
| 2.115.0 | 2026-12-24 | 第六轮子代理审计：窄视口 / 主题 / 密度走查（9 条，修 9） |
| 2.114.0 | 2026-12-24 | 给最近四轮修的交互补上行为回归断言 |
| 2.113.0 | 2026-12-24 | 第五轮子代理审计：CSS 性能与冗余（12 条，动手 4） |
| 2.112.0 | 2026-12-24 | 第四轮审计剩下的 3 条 |
| 2.111.0 | 2026-12-24 | 第四轮子代理审计：文档 JS 片段与示例逻辑（15 条，修 12） |
| 2.110.0 | 2026-12-24 | 命令面板分组标题「sticky」只写在规格里 |
| 2.109.0 | 2026-12-24 | `init` 项目的 `cobalt-local/` 是个装饰 |
| 2.108.0 | 2026-12-23 | `init` 生成的项目，`smoke.py` 说它「没用 components.css」 |
| 2.107.0 | 2026-12-23 | 检查 57 的判定收紧到 `class=` 属性 |
| 2.106.0 | 2026-12-23 | `.cb-chart-card` 名叫 card 却不是 card |
| 2.105.0 | 2026-12-23 | 第三轮子代理审计（未使用的 token / 变体）：先修 7 条 |
| 2.104.0 | 2026-12-23 | 表单控件的「假标签」 |
| 2.103.0 | 2026-12-22 | 键盘与语义：审计剩的最后三条 |
| 2.102.0 | 2026-12-22 | components.css 的缩进：一半顶格一半缩进 |
| 2.101.0 | 2026-12-22 | 第二轮子代理审计（示例页 / 集成片段）：先修 8 条 |
| 2.100.0 | 2026-12-21 | `python cobalt.py --version` 之前是「未知命令」 |
| 2.99.0 | 2026-12-21 | 剩下的 4 条「过时」，全是数字 |
| 2.98.0 | 2026-12-17 | 子代理审计的四条「矛盾」，全是「文档互相打脸」 |
| 2.97.0 | 2026-12-17 | 子代理审计剩下的「错」，一次修五条 |
| 2.96.0 | 2026-12-17 | `build --accent` 是一句空话 |
| 2.95.1 | 2026-12-17 | 搬进 cobalt.py 之后，汇总任务找不到 cobalt.py |
| 2.95.0 | 2026-12-17 | 把 CI 的判定逻辑从 YAML 里搬出来 |
| 2.94.1 | 2026-12-17 | 2.94.0 的判定，实测有效 |
| 2.94.0 | 2026-12-17 | 15m01s 不是 timeout 干的 |
| 2.93.0 | 2026-12-17 | 按平台给超时的写法，没生效 |
| 2.92.0 | 2026-12-17 | README 让你「直接手改 tokens.css」，CONTRIBUTING 说「不要手改」 |
| 2.91.0 | 2026-12-17 | 我自己加的 15 分钟上限，把 macOS 掐死了 |
| 2.90.0 | 2026-12-17 | AI-CONTRACT 说「全库有 202 个类」 |
| 2.89.0 | 2026-12-17 | 同一类错，PATTERNS.md 里还有一处 |
| 2.88.0 | 2026-12-16 | README 命令表里 doctor 写了两遍 |
| 2.87.0 | 2026-12-16 | 上一轮那次扫描，变成永久检查 |
| 2.86.0 | 2026-12-16 | ONBOARDING 让你跑 `smoke.py --verbose` —— 它没有这个选项 |
| 2.85.0 | 2026-12-16 | `--help` 没提两个开关 |
| 2.84.0 | 2026-12-16 | 5 个函数没人调用 |
| 2.83.0 | 2026-12-16 | verify 的输出：35 行里 30 行是尾巴 |
| 2.82.0 | 2026-12-16 | index.html 的「组件库规模」卡片停在 192 个类 |
| 2.81.0 | 2026-12-16 | 两处「多大」说错了 |
| 2.80.0 | 2026-12-16 | README 的 CI 摘要和真的 CI 不是一回事 |
| 2.79.0 | 2026-12-16 | 「见 SPEC.md §3.4」—— 那个小节还在吗 |
| 2.78.0 | 2026-12-16 | 文档里说「由检查 46 强制」—— 谁去查 46 还在不在？ |
| 2.77.0 | 2026-12-16 | 三个示例页的间距，量出来不一样 |
| 2.76.0 | 2026-12-15 | 起手页还在自己写 .page / .head / .row |
| 2.75.0 | 2026-12-15 | 组件库的性能现状 |
| 2.74.0 | 2026-12-15 | README 说自检「约 5 秒、70% 是子进程」 |
| 2.73.0 | 2026-12-15 | 检查 59 看得到 python/node，看不到 shell |
| 2.72.0 | 2026-12-15 | CI 的换行检查，本地从来不跑 |
| 2.71.0 | 2026-12-15 | 两个示例页没有 h1 |
| 2.70.0 | 2026-12-15 | verify 又漏了一步（这次是减少动效） |
| 2.69.0 | 2026-12-15 | verify 少了 lint 这一步 |
| 2.68.0 | 2026-12-15 | macOS 任务跑了 15 分钟然后被取消 |
| 2.67.0 | 2026-12-15 | 两个子命令只在 `--help` 里存在 |
| 2.66.0 | 2026-12-15 | 13 个布局原语，没有任何页面用过 |
| 2.65.0 | 2026-12-15 | 验证要敲四条命令，加一条 `verify` |
| 2.64.0 | 2026-12-15 | PLATFORMS.md 上下两截在说反话 |
| 2.63.0 | 2026-12-15 | 整篇接入指南教人只引一个文件，而那个文件里没有组件 |
| 2.62.0 | 2026-12-15 | dashboard 里那个搜索框，我应该用库自带的 |
| 2.61.0 | 2026-12-15 | dashboard 加了主题切换 |
| 2.60.0 | 2026-12-15 | 示例页没有说明书 |
| 2.59.0 | 2026-12-15 | 示例页只有单列，看不出这个库能干什么 |
| 2.58.0 | 2026-12-15 | 目录树漏了 15 个文件 |
| 2.57.0 | 2026-12-15 | README 第一屏的规模数字，停在几个月前 |
| 2.56.0 | 2026-12-15 | 130 KB、60 节的变更记录，却没有目录 |
| 2.55.0 | 2026-12-15 | 「给 html 加 150ms 颜色过渡即可」——这句话只对一半 |
| 2.54.0 | 2026-12-15 | CI 红了，而且只有一台机器红 |
| 2.53.0 | 2026-12-15 | 高对比度下，对话框还在投影 |
| 2.52.0 | 2026-12-15 | 亚克力用在哪，文档说三个地方，实际五个 |
| 2.51.0 | 2026-12-15 | 网格视图的图标是错的 |
| 2.50.0 | 2026-12-15 | 用户的第一条命令是坏的 |
| 2.49.0 | 2026-12-15 | 只测组件预览是不够的 |
| 2.48.0 | 2026-12-15 | 「每个可交互控件必须实现完整五态，缺一不可」 |
| 2.47.0 | 2026-12-15 | §5.2 动效库：19 条声明，逐条对了一遍 |
| 2.46.0 | 2026-12-15 | CI 第一次跑浏览器审计，红了 3 项 |
| 2.45.0 | 2026-12-15 | 「第 2、3 层跑不进 CI」——这句话我信了很久 |
| 2.44.0 | 2026-12-15 | 先补上欠的账：行为审计五轮没重跑 |
| 2.43.0 | 2026-12-15 | 用户唯一的定制入口，从来没有端到端测过 |
| 2.42.0 | 2026-12-14 | 上轮把自检从 7.3s 压到 5.9s，这轮让它「可观测」 |
| 2.41.0 | 2026-12-14 | 自检从 3 秒涨到 7.3 秒，查了一下 |
| 2.40.0 | 2026-12-14 | 把「文档吹牛」变成一条机器检查 |
| 2.39.0 | 2026-12-14 | 四个组件，文档写了，代码里一个字节都没有 |
| 2.38.0 | 2026-12-14 | TreeView 从来就没法展开 |
| 2.37.0 | 2026-12-14 | 出厂的 components.css 里有一段乱码 |
| 2.36.0 | 2026-12-14 | 12 段文档示例是断掉的 HTML |
| 2.35.0 | 2026-12-14 | 又接上两张表：字号阶梯、时长曲线 |
| 2.34.0 | 2026-12-14 | 80 个颜色值，一个都没被校验过 |
| 2.33.0 | 2026-12-14 | lint 警告清零（15 → 0） |
| 2.32.0 | 2026-12-14 | 12 个组件的高度其实不跟密度 |
| 2.31.0 | 2026-12-14 | CI 里漏了一整个测试套件 |
| 2.30.0 | 2026-12-14 | REFERENCE.md 有 2130 行，没有目录 |
| 2.29.0 | 2026-12-14 | `cobalt.py test --only <关键词>` |
| 2.28.0 | 2026-12-14 | `?audit` 之前只属于 preview.html |
| 2.27.0 | 2026-12-14 | `audit_render.js` 也做了可移植化 |
| 2.26.0 | 2026-12-14 | 审计只能在 preview.html 上跑 |
| 2.25.0 | 2026-12-14 | `init` 有个死胡同：装完就没法升级 |
| 2.24.0 | 2026-12-14 | 一条命令装进一个项目 |
| 2.23.0 | 2026-12-14 | 预览页有 27 个章节，却没有目录 |
| 2.22.0 | 2026-12-14 | 新增单文件包 `dist/cobalt.css` |
| 2.21.0 | 2026-12-14 | 上一版只抽查了 5 个数值，这版覆盖 12 个 |
| 2.20.1 | 2026-12-14 | CI 红了之后发现：检查项数不是常量 |
| 2.20.0 | 2026-12-14 | 这一轮只做一件事：把文档和实现对齐 |
| 2.19.0 | 2026-12-14 | 命令面板的页脚在说谎 |
| 2.18.0 | 2026-12-14 | 表格之前「看起来能排序」 |
| 2.17.1 | 2026-12-14 | 一键审计在线上跑出了两个假失败 |
| 2.17.0 | 2026-12-13 | Tooltip 和 Flyout 之前只是「一个盒子」 |
| 2.16.0 | 2026-12-13 | Toast 的文档代码抄下来是坏的 |
| 2.15.0 | 2026-12-13 | 验证从「我知道怎么跑」变成「一个链接就能跑」 |
| 2.14.0 | 2026-12-13 | 对话框和抽屉之前是「画」出来的，不是「用」出来的 |
| 2.13.0 | 2026-12-13 | 三个输入框键盘聚焦时毫无反馈 |
| 2.12.0 | 2026-12-13 | 修一个无障碍硬伤：分段控件没有键盘焦点 |
| 2.11.0 | 2026-12-13 | 配方里的 JS 从「语法检查」升级到「行为验证」 |
| 2.10.0 | 2026-12-13 | 分段控件补齐变体 |
| 2.9.0 | 2026-12-13 | 第一次用真实浏览器验证 |
| 2.8.0 | 2026-12-13 | 新增：密度系统与尺寸阶梯的校验 |
| 2.7.0 | 2026-12-13 | 新增：颜色对比度检查 |
| 2.6.0 | 2026-12-13 | 组合配方补上交互代码 |
| 2.5.0 | 2026-12-13 | 新增组件：评分 Rating |
| 2.4.0 | 2026-12-13 | 新增组件 |
| 2.3.0 | 2026-12-13 | 新增组件 |
| 2.2.0 | 2026-12-13 | 改动 |
| 2.1.0 | 2026-12-13 | 改动 |
| 2.0.0 | 2026-12-13 | 迁移表 |
| 1.0.0 | 2026-12-13 | 新增 |

---

## [2.132.1] — 2026-12-29

### 质量门禁：示例脚本语法与分隔条强制配色焦点

- `cobalt.py test` 的 JS 语法检查现在覆盖 `examples/*.js` 的 8 个可选脚本，不再只检查根目录脚本和 Tailwind 配置；坏脚本不会等到浏览器审计才暴露。
- 强制配色审计新增分隔条 `::before` 的焦点轮廓检查（32 → 33 项）。分隔条在 `forced-colors: active` 下仍有 2px 系统色轮廓。
- 组件样式、公共 API、行为计数与运行期依赖不变；`README` 的固定样本计数同步为 33 项。

---

## [2.132.0] — 2026-12-29

### 分隔条可选拖动、键盘调整与复位

- 新增可选 `examples/splitter.js`，只增强 `.cb-splitter[data-cb-splitter]` 的严格两栏结构：同一 flex 容器只允许一个分隔条，后窗格必须已可伸缩（`flex-grow` / `flex-shrink` > 0、`min-width:0`、`max-width:none`）；不满足时保持静态，不修改任何窗格。脚本补 `role="separator"`、`aria-orientation="vertical"`、`aria-valuenow/min/max` 与 Tab 入口，并只接管前窗格的 `flex` / `min-width` / `max-width` / `box-sizing`。
- 支持指针拖动、双击回到默认宽度，以及左右方向键按阅读方向 8px / Shift + 方向键 32px 的键盘调整；拖动期间加 `.cb-splitter--active`，取消或失焦恢复原宽，松开有变化才派发冒泡的 `cobalt:resize`（含 `width`、`previousWidth`、`min`、`max`）。省略或非法 `data-cb-splitter` 时保留当前宽度并扩展范围，不主动改布局；像素宽度不随容器自动重排。
- `.cb-splitter` 增加 `touch-action: none` 和 `:focus-visible::before` 焦点轮廓，命中区按实际 9px 记录。预览、参考配方、COMPONENTS、PATTERNS、SPEC、RECIPES 与 AI-CONTRACT 同步；行为审计 308 → 335 项，Chrome 输入通道新增 9 项分隔条键鼠检查（减少动效时 334 项）。未新增公共类或运行时依赖。

---

## [2.131.0] — 2026-12-29

### 日历可选交互：月份切换、选日、键盘导航与事件

- 新增可选 `examples/calendar.js`，只增强带 `data-cb-calendar` 的 `.cb-calendar`。按选中日期生成月视图，支持前后月按钮、点击相邻月日期跳转、`data-cb-calendar-today` 今天标记和 `data-cb-calendar-disabled` 禁用日期；非法或落在禁用日期的初始选中值按未选择处理，仍正常初始化。
- 日期按钮使用 roving tabindex：Tab 停靠点随方向键焦点移动，Home / End 遇到禁用边界时转到本周内可用日；方向键按天或周，PageUp / PageDown 换月，Shift+PageUp / Shift+PageDown 换年，跳过禁用日期。方向键只移动焦点，Enter 或空格选择；选中、今天、跨月与禁用状态同步到类、`aria-pressed` 和 `aria-current`。
- 日期变化派发冒泡的 `cobalt:datechange`，视图变化派发 `cobalt:monthchange`；预览新增可交互样例，参考文档新增「可交互日历」配方。行为审计 276 → 308 项，Chrome 输入通道新增 9 项日历键鼠检查（减少动效时行为 307 项）。DatePicker 触发器的弹出与焦点返回由应用管理；未新增 CSS 类、变量或运行时依赖。

---

## [2.130.0] — 2026-12-29

### 评分控件支持单选键盘操作、清除与事件

- 新增可选 `examples/rating.js`，只增强带 `data-cb-rating` 的非只读评分组。补齐名称、`radiogroup` / `radio` 语义与 roving tabindex：方向键按阅读方向循环并立即选分，Home / End 到首尾，不拦截组合键或输入法。
- 指针悬停只预览星形，离开后恢复实际状态；`.cb-rating-value` 同步一位小数。带 `data-cb-rating-clear` 时，再次激活已选星或按 Delete / Backspace 清零，清零后第一颗星成为唯一 Tab 入口。键盘改分先更新焦点，再冒泡派发 `cobalt:rating`（`detail` 为 `{ value, previousValue, max }`），应用可在监听器中接管焦点并保存。
- 预览新增交互样例，参考文档新增「可交互评分」配方。行为审计 254 → 276 项，Chrome 输入通道新增 12 项评分键鼠检查（减少动效时行为 275 项），覆盖真实 Enter、空格、Delete、Backspace。未加载脚本时仍显示静态星形，未新增 CSS 类、变量或运行时依赖。

---

## [2.129.1] — 2026-12-26

### 浏览器审计先等进程退出再回收临时配置

- 修复 Windows 上结束审计时临时目录仍被浏览器占用、清理失败却没有提示的问题。启动、正常结束和失败共用收尾逻辑；仅回收本次创建的目录，保留 `--keep` 要求的失败截图。
- 调试端口由浏览器分配并与本次配置核对，避免并行冲突。浏览器提前退出立即报告，验证命令也会显示失败时的标准错误。
- Node 自检从 17 项增加到 18 项，覆盖异常启动和相邻目录保护；测试临时文件不再复用仓库内的固定目录。组件样式、公共 API 和可选交互不变。

---

## [2.129.0] — 2026-12-26

### 菜单移焦自动收起，提示条可独立关闭并恢复焦点

- 两组 Flyout 使用原生按钮。方向键跳过隐藏与禁用项，Tab / Shift+Tab 保留原生顺序，Esc 和命令激活后回到触发器。移除原先的全局按键监听与延迟注册逻辑。
- 预览、控制台与监控页的六条提示把关闭和操作移出消息播报区。关闭后优先聚焦相邻提示，再回到指定目标。控制台“查看详情”链接定位到异常服务行。
- 新增单层菜单和可关闭提示条两份可选配方，分别复用 `examples/flyout.js` 和 `examples/infobar.js`。未新增公共类或核心运行时依赖。
- 预览行为 254 项（减少动效 253）。Chrome 输入通道另测菜单 8 项，三页提示条共 15 项，覆盖实际移焦、可见性与重新显示。

---

## [2.128.0] — 2026-12-25

### 列表排序支持键盘与点按，取消拖动保留原顺序

- 预览和参考配方共用 `examples/sortable.js`。未启用脚本时保留有序列表，启用后提供带项目名的上移和下移按钮，支持 Enter 和空格。移动后保留按钮焦点，更新位次和状态提示。
- 拖动时只在目标行上沿或下沿绘制 2px 虚线，放下时才改动顺序。只有实际移动才派发 `cobalt:reorder`，由应用决定如何保存。未增加公共类名或必需的运行时依赖。
- 行为审计改为逐项比较实际顺序，覆盖取消、首尾、焦点、提示与事件。预览行为 244 项（减少动效 243），另通过 Chrome 输入通道验证 4 项键盘排序和 4 项手柄拖放。

---

## [2.127.0] — 2026-12-25

### 表格选择跟随复选框，列表和树区分当前项，长标识符可换行

- 预览与列表页配方共用可选的 `examples/table-selection.js`。全选、半选和计数由本页可用行的复选框决定，排序保留勾选。取消按钮隐藏后焦点返回表头，行内按 Esc 则保留行焦点。没有勾选时批量条真正退出布局。
- 计数时同步视觉标记，不增加父选择器。检查 24 不再把 `data-cb-*` 属性错当作类名，其他检查失败时也不再误报文档的项数过时。
- 服务清单改用 `ul` / `li`，当前服务和原生折叠树的当前叶子使用 `aria-current`。只读表格里的失败状态不再标记成选中；旧 `aria-selected` 样式保留给有选择语义的控件。
- 列表和树改用最小行高，名称、键和值允许换行。检查 78 覆盖示例和配方的选择语义，检查 82 新增当前项、勾选和半选状态提取回归。
- 预览渲染 40 项、行为 227 项（减少动效 226），另测强制配色 32 项、表格键盘选择 4 项。两页分别验证 390px 与 640px 下的标签导航和两倍文字边界。

---

## [2.126.0] — 2026-12-25

### 标签切换真实面板，窄屏导航与焦点保持可见

- 新增 `.cb-tabpanel`，预览分段控件、TabView 和部署控制台共用 `examples/tabs.js`。每个标签都有相应的面板，方向键和点击同步可见内容、选中状态与唯一键盘入口。脚本只绑定显式标记的组，纯 CSS 使用者无需引入。
- 新增 `.cb-navview--responsive`。在 959px 及以下的示例外壳中，导航改为顶部横向滚动，不再固定占用 320px。标签用 2px 下划线标记选中，切换后让末项完整滚入可见区域。
- 参考生成器收录媒体查询内的变体，组合配方可直接引用示例脚本。没有内容面板的筛选示例使用 `aria-pressed`，不再冒充标签栏。
- 浏览器按节点身份检查焦点，分别验证快捷键和按钮打开命令面板后的焦点恢复。预览行为 212 项、部署控制台 22 项，两页各增加 12 项窄屏浏览器检查。

---

## [2.125.0] — 2026-12-25

### 原生滑块可直接复制，支持拖动、触摸与表单重置

- `.cb-slider` 可用于包住原生范围输入的 `label`，也可直接用于 `input[type="range"]`。强调色和输入区高度沿用主题与密度，滑块、轨道、键盘和指针交给浏览器。原有自绘部件保留，不改变已有类名。
- 预览和参考文档改用原生示例。移除预览的自定义按键处理、坐标换算和全局实例；只有预览读数需要脚本。示例包含百分比、负值范围、自定义步长、禁用和重置。
- 通用渲染审计增加密度与焦点检查（37 → 39）。行为审计替换原先的合成按键测试，检查表单值、两个实例独立更新及重置。浏览器自动化另测 14 项原生输入和原生控件的强制配色。

---

## [2.124.0] — 2026-12-25

### 强制配色下保留键盘焦点和选中态，改善小字与放大阅读

- `forced-colors: active` 会移除焦点阴影，基础层改用 2px 系统色轮廓。复选框和单选框恢复原生绘制，开关圆点、滑块、进度、选中标签及导航指示条不再只靠主题背景区分。
- `prefers-contrast: more` 补齐卡片和强调色控件描边，修正跟随系统暗色时的优先级。减少动效时过渡时长与延迟归零，避免首帧焦点轮廓宽度为零。
- 亮色三级文字不透明度从 44.58% 调至 56%，页面与卡片上分别为 4.81:1、4.90:1。静态检查新增卡片组合，浏览器审计按透明度合成背景并检查跨月日期、分页省略号、面包屑分隔符。
- 按钮、日历、数字框和标签允许随文字增高。预览日历修正 12 月 1 日归属，跨月日期改用完整年月日。
- 预览页通用渲染检查 31 → 37，行为仍为 183（减少动效 182）。自动化入口另测强制配色 27 项、增强对比度 3 项、两倍文字与日期共 6 项；`--url` 不依赖这些固定样本。关闭不再需要的超时计时器，修复 `--keep` 结束时引用已离开作用域的变量。
- 参考文档按并列选择器分别提取状态，区分 `aria-pressed` 与 `aria-selected`，不把 `:not(:disabled)` 当作禁用样式。检查 82 覆盖该回归，检查 83 同时核对 `doctor` 和两份 README 的渲染与行为计数。未新增运行时依赖或公共类名。

---

## [2.123.0] — 2026-12-25

### a11y 低危：`.cb-slider` 从「纯 div」变成真的可操作滑块

audit 之前指出：preview 的 `.cb-slider` 只是三个 div —— AX 树里不存在、键盘到不了、没有值语义。

→ preview 的滑块改成 `role="slider" tabindex="0" aria-label="部署比例"
aria-valuemin="0" aria-valuemax="100" aria-valuenow="62" aria-valuetext="62%"`；
`.cb-fill` / `.cb-thumb` 用内联 width/left 反映值。新增 preview JS：

- 方向键 / ↑↓ ±1，PageUp / PageDown ±10，Home / End 到两端
- 点轨道任意位置跳到该处（按 bounding rect 算百分比）
- 每次变化同步 `aria-valuenow` / `aria-valuetext` / fill / thumb

CSS：`.cb-slider:focus-visible { outline:none }` + `.cb-slider:focus-visible .cb-thumb
{ box-shadow: var(--focus-ring) }`。

行为测试 **+11 条**：可聚焦、ArrowRight +1、fill width、thumb left、End 到 100、
到顶不越界、Home 到 0、PageUp +10、点击中点 → 50。
COMPONENTS A7 补交互规格；PATTERNS 4.3 补滑块一行。

### 行为审计 172 → 183；检查项 111 不变

---

## [2.122.0] — 2026-12-25

### a11y 审计里剩下的「可疑」项，修了 2 条

1. **日历日期按钮的 AX 名只有 "1" .. "31"**（没有月份上下文，选中/今天也没状态）
   → preview 35 个 `.cb-calendar-day` 加完整日期名（`2026年12月13日`，越界日 `相邻月份 N 日`）；
   `--today` 加 `aria-current="date"`；`--selected` 加 `aria-pressed="true"`，
   本月其余日期 `aria-pressed="false"`。
2. **Flyout 的 `role="menu"` 没有名字、4 个 menuitem 全是 `tabindex="0"`（不是 roving）**
   → 两个菜单加 `aria-label`（更多操作 / 右对齐菜单）；`.cb-menu-sep` 加 `role="separator"`；
   menuitem 只有第一个 `tabindex="0"`，其余 `-1`；方向键 / Home / End 移动时同步 tabindex
   （`list.forEach((el, j) => el.tabIndex = j === next ? 0 : -1)`），打开时聚焦 tabindex=0 的那项。
   行为测试加 3 条（打开时只有一个 tabindex=0；ArrowDown 后跟到第二项；第一项变 -1）。

PATTERNS 4.3 加一行：菜单 `role=menu` + `aria-label` + roving tabindex。

### 行为审计 169 → 172；检查项 111 不变

---

## [2.121.0] — 2026-12-25

### 第八轮 a11y 审计剩下的中危 4 条（#5 #6 #9 #10）

1. **`.cb-palette-group` 是 listbox 的 generic 子节点** → 两个分组改
   `role="group" aria-label="命令 / 文件"`（recipes 的 command-palette 同步）。
   AX 复查：listbox children 变成 `group:…, option:…`。
2. **`aria-selected` 用在 button 上** → 分段控件里不带 `role=tab` 的 14 个按钮改
   `aria-pressed`（4 组：普通 / sm / icons / block）；CSS 的选中态 / 悬停同时接
   `[aria-pressed="true"]`；`#segKbd` 那组 `role=tablist/tab` 的真 tab 保留 `aria-selected`。
3. **错误 / 帮助文本没和输入框关联** → preview 的 `#tbError` 加 `aria-invalid` + `aria-describedby`
   指向带 id 的 `.cb-err`；`#tbHelp` 同样；settings 的 `wsName` / `slug` / `region`
   三处补上（combobox 用 `aria-describedby`）。
4. **进度条 / 图表没有语义** → `.cb-progressbar` 确定态加
   `role="progressbar" aria-valuemin/max/now`（64），不确定态只给 role + aria-label；
   `.cb-ring` SVG、柱状图 `.bars`、折线图 SVG 加 `role="img" aria-label`。

**顺手**：PATTERNS 4.3 屏幕阅读器表补 4 行（装饰性图标 / 分段控件 / 表单说明 / 命令面板）。

### AX 复查

| | 修前 | 修后 |
|---|---|---|
| preview 无名交互节点 | 1（combobox） | 0 |
| preview AX 节点数 | 2116 | 1845（271 个字形节点不再进 AX 树） |
| listbox 子节点 | generic / option | group / option |
| preview nav 名 | "" | 主导航 |
| live region | 只有 toast | + `#paletteEmpty role=status` |

**还没动**：`tr[aria-selected]`（plain table 的 row 不支持，要 role=grid 或去掉）、
`.cb-list-item` / `.cb-tree-item` 的 aria-selected、`.cb-tab` 无 role=tab 的 TabView、
tablist 无 tabpanel、slider 语义、calendar 日期上下文。

### 检查项 111 / 行为 169（不变）

---

## [2.120.0] — 2026-12-25

### 第八轮子代理审计：AX 无障碍树完整走查（12 条，本轮修 7）

用 headless Chrome 的 `Accessibility.getFullAXTree` 对 6 个页面做真实无障碍树走查
（preview 2116 个 AX 节点 / dashboard 322 / settings 201 / monitor 218 / index 168 / verify 125）。

**阴性（已核过没问题）**：重复 id = 0；aria-labelledby / describedby / controls /
activedescendant / for / headers 无悬空；每页恰好一个 h1 且不跳级；基线 aria-hidden
里没有可聚焦元素；模态打开后 221 个 focusable 全 inert 且 Tab 25 步没跑出去。

**高危 4 条，全修：**

1. **过滤掉的命令面板项还留在画面和 AX 树里**。`.cb-palette-item[hidden]` 的 UA `display:none`
   被 `.cb-palette .cb-palette-item { display: flex }` 盖掉 → 输入 `zzzz` 后 6 条还在，
   和「没有匹配的命令」同屏；AX listbox 里还有 6 个 option。
   原始测试只看 `.hidden` 属性所以一直绿。→ CSS 加
   `.cb-palette .cb-palette-item[hidden], .cb-palette .cb-palette-group[hidden] { display:none }`；
   行为测试加 2 条：过滤后 `offsetParent !== null` 的项 = 4，无结果时 = 0。
2. **图标字体私用区字符进入 AX 可访问名**。34 个 AX 节点名字含 U+E000–U+F8FF
   （link「\ue80f 概览」、button「\ue710 新建」、columnheader「服务 \ue70d」…）。
   → preview / settings 的 115 个字形元素（`.fluent-icon`、`.cb-sort`、`.cb-tree-chevron`、
   `.cb-expander-chevron`、`.cb-dot`、span `.cb-close`）加 `aria-hidden="true"`。
   纯图标按钮本来就有 aria-label 或 title。
3. **preview 的 `.cb-combobox` 在 AX 里没名字**（全 6 页唯一 unnamed 交互节点）。
   → 加 `aria-label="环境"`。
4. **模态打开时 toast 的 live region 被 inert + aria-hidden** → AX 树里 status/alert 归零。
   → `inertOutside` 跳过 `.cb-toast-host`（preview + 3 个 recipes 里的副本）；
   行为测试加 2 条：对话框 / 抽屉打开时 toast 宿主 inert=false 且无 aria-hidden。

**中 / 低危 3 条顺手修：**

- 命令面板无结果时没有任何 live region → `#paletteEmpty` 加 `role="status"`，
  并移出 listbox（listbox 只允许 option / group）。
- 抽屉 dialog 的 `aria-labelledby="drawerTitle"` 指在含关闭按钮的 `.cb-head` 上 →
  AX 名字是「环境变量 关闭」→ id 挪到包着标题文字的 `<span>`。
- landmark：verify.html 没 `<main>` → 包上；preview 主 `<nav class="cb-navview">` 加
  `aria-label="主导航"`；verify 的读数 `#out` 加 `aria-live="polite"`。

**还没修的中危 4 条（下一轮）**：`.cb-palette-group` 是 listbox 的 generic 子节点；
`aria-selected` 用在 button / div / tr 等不支持它的角色上；有 tablist/tab 但没有 tabpanel / aria-controls；
错误 / 帮助文本没有 aria-describedby；进度条 / 图表没有 progressbar 语义。

### 行为审计 165 → 169；检查项 111 不变

---

## [2.119.0] — 2026-12-25

### `doctor` 里还写着「行为 149 项」

`cobalt.py doctor` 第 [8] 节的文案是硬编码的：

```
渲染 31 项 + 行为 149 项可以跑：node browser_audit.mjs
```

行为审计早已从 149 涨到 165（2.114 加 13 条、2.115 加 3 条）—— 文档由检查 53 守着，
**这句在 cobalt.py 里，没被任何检查覆盖**。

→ 改成 165，并新增检查 83 把 doctor 文案里的数字与 README verify 那一行绑在一起：
「doctor 写行为 N 项，README 写 M 项 → 红」。负向验证：把 165 改回 149 → 立红。

### 检查项 110 → 111

---

## [2.118.0] — 2026-12-25

### `cobalt.min.css` 的第一次行为烟测

`dist/cobalt.min.css` 是去注释/空行的版本（2.113.0 引入）。它和 `cobalt.css`
除了注释与空行外完全一致（检查 33 验证），但**还没人拿它真跑过一遍**。

做法：把 `preview.html` 的两条 `<link>` 换成一条 `dist/cobalt.min.css`，
起本地静态服务，跑 `browser_audit.mjs --url`：

```
渲染：✓ 31/31      行为：✓ 165/165
```

和原版一模一样。临时文件用完即删。

### 检查项 110（不变）

---

## [2.117.0] — 2026-12-25

### 新用户审计的最后一条：REFERENCE 的「子元素」有假后代

`.cb-searchbox` 的 REFERENCE 写着「子元素：`.cb-taginput`」—— 八竿子打不着。
根因在 `gen_reference.py` 的 `parse_classes`：**不按逗号拆选择器组**。

```css
.cb-searchbox:focus-within,
.cb-taginput:focus-within { … }
```

`names = [cb-searchbox, cb-taginput]` → `head = names[0]` → 把 `.cb-taginput`
记成 `.cb-searchbox` 的后代。凡是用逗号合写的规则都会中招（这次一次修掉 9 处假后代，
比如 `.cb-slider` 把自己也算成自己的子元素）。

修法：先 `sel.split(",")` 再解析每个选择器。

### 新增检查 82

```
✓ components.json 的子元素都有真实的后代选择器
```

判据：对每个 `descendants` 条目，必须存在一个（按逗号拆过的）选择器片段，
`.base` 出现在 `.child` 之前。负向：把 `cb-taginput` 塞回 `cb-searchbox` 的 descendants → 立红。

### 另一条：`.cb-search` 只在命令面板里生效

COMPONENTS.md D4 补注：`.cb-search` 的聚焦/选中样式都带 `.cb-palette` 祖先；
普通搜索框用 `.cb-searchbox`。

### 检查项 109 → 110

---

## [2.116.0] — 2026-12-25

### 第七轮子代理审计：只读文档从零建页面（12 条，修 11）

模拟一个第一次用 Cobalt 的人：只读 8 份文档 + `dist/cobalt.css`，在临时目录
从零写一个「服务列表」页（工具栏 + 卡片 + 表格 + 删除确认 + toast）。
结果：视觉层几乎无痛（0 自定义 CSS、smoke 0 error、Chrome 无 JS 错误、无横向溢出）；
**交互层最卡** —— 12 个障碍里有 7 个是文档互相打架或少了半边。

**1. 「输入确认删除」没有一份能直接抄的完整模板（最高）**

RECIPES 模板 C 的 HTML 没有 JS；REFERENCE 的「危险操作确认」只有
`danger.disabled = input.value !== WANT`；「模态对话框」的 makeModal 只接一个触发按钮，
也没有确认输入框。三段得自己拼。

→ `recipes.json` 新增 **`confirm-delete`（输入确认删除·完整闭环）** 配方：
触发 → 打开清空并禁用 → 输入精确匹配才启用 → 删除 → 焦点处理 → toast，
Esc / 遮罩 / 取消都关闭并还焦点。RECIPES 模板 C 加了指针。

**2. `makeModal` 的 `inertOutside` 只定义没调用（上一轮补丁的漏）**

2.112 给 modal 配方加 `inertOutside(scrim, on)` 时，字符串替换因缩进变了没匹配上 ——
函数在、调用不在（command-palette 那两处是好的）。照抄不生效。

→ 重写 modal 配方 JS：`open()` 里 `inertOutside(scrim, true)`，
`close()` 里 `inertOutside(scrim, false)`；顺带整理缩进，
close 里改成 `lastFocus && lastFocus.isConnected` 才 focus。

**3. 破坏性对话框初始焦点 · 两份规范互相矛盾**

PATTERNS 2.4 说破坏性落「取消」；COMPONENTS C3 说确认输入框优先；makeModal 是
`items[0].focus()`。→ 统一：**要求输入资源名时落确认输入框；没有输入框时落「取消」（不落主按钮）**。
PATTERNS 2.4 顺手补：「触发元素已被移除时交给稳定控件（页面标题 tabindex=-1），别落到 body」。

**4. 图标：SPEC 说 Web 用 SVG，模板全是 Windows 字体码位，库也不带字体**

→ SPEC 7.1 加引用块：`fluent-icon` 字体方式依赖 `Segoe Fluent Icons`（只有 Windows 自带），
跨平台请换 SVG；模板里的 `&#xE…;` 都是字体方式。

**5. REFERENCE 的 `cb-page-head` 示例少一层 wrapper，照抄会横排**

`gen_reference.py` 的 LAYOUT_EXAMPLES 里一个 `<div class="cb-page-head">` 直挂
h1 + p + actions → space-between flex 把三个孩子排成一行。
→ 模板补 `<div>` 包住标题块（cb-page 与 cb-page-head 两处）。
**6. `cb-toast-host` 示例** → 补 `.cb-body`、`role="status" aria-live="polite"`、关闭按钮 `aria-label`。

**7. `cb-lbl` 没有独立样式** → 列表页配方里的 `<span class="cb-lbl">` 换成 `.cb-caption`
（`cb-lbl` 只在 stat / tree / step 的上下文里有样式）。

**8. ONBOARDING 第 0 步只提两个 `<link>`** → 补：单文件 `dist/cobalt.css`
（或 `cobalt.min.css`）+ `python cobalt.py init`。

**9. 四态「硬要求」但模板依赖 `/api/deployments`** → 限定为「数据来自异步请求」；
写死在 HTML 的静态页只要空态。

**10. DataGrid 空态：COMPONENTS 说保留表头、RECIPES 是整块 `.cb-empty`** →
RECIPES 四态表下补注：DataGrid 把 `.cb-empty` 放进 `<tbody>` 的 `<td colspan="N">`，保留表头。

**11. RECIPES 模板 C 加了指向完整闭环配方的指针**（同 1）。

**剩下 1 条（下一轮）**：`.cb-searchbox` 的「子元素：.cb-taginput」是生成错误；
`.cb-search` 只在命令面板里生效，没标注。

### 检查项 109 不变

---

## [2.115.0] — 2026-12-24

### 第六轮子代理审计：窄视口 / 主题 / 密度走查（9 条，修 9）

**1. DataGrid 列被裁掉，没有横向滚动（高）**

`.cb-datagrid { overflow: hidden }` + `table { width: 100% }` ——
容器窄到 255px 时 8 列只剩 4 列，计算出的 `overflow-x` 是 `hidden`，连滚动条都没有。
改成 `overflow-x: auto; overflow-y: hidden`。dashboard 640 宽的五列表现在也能横滚。

**2. dashboard 的 `.cb-navview` 硬编码 48px 标题栏 → 顶部空洞 + 根页面可滚（高）**

dashboard 没有 48px 标题栏，但 `.cb-navview` 自带 `top: 48px; height: calc(100vh - 48px)`，
sticky 把导航往下推 48px，页面能整体上滚出空白。
新增 `.cb-navview--flush { top: 0; height: 100vh; }`，dashboard 用它；
preview 加了「导航」展示节（不然检查 57 会说 preview 没展示它）。

**3. preview 640 横向溢出：日历 296px + `.spec-row` 固定 190px 列（高）**

- `.cb-calendar` 加 `max-width: 100%`
- preview 的 `.spec-row` 改 `minmax(0, 190px) minmax(0, 1fr)`，≤760px 塌成一列

**4. 目录跳转后标题落在 sticky 标题栏后面（中）**

`scrollIntoView` 顶到 0，标题栏盖住 48px。preview 加 `html { scroll-padding-top: 48px }`。
**还顺手挖出一个真 bug**：修完后测试仍报「目标章节不在标题栏下方」——
`btn.focus()` 恢复焦点时（按钮在 sticky 标题栏里）**把页面反滚了 402px**。
改成 `btn.focus({ preventScroll: true })`。

**5. 叠层时关掉上层会清掉下层的 inert（中）**

`inertOutside` 之前是「谁关谁清空」。改成 `openLayers` 集合 + `data-inert-mark` 重算：
多个弹层同时开着时只关它们之外的区域；跳过包含打开中弹层的祖先。
现在「对话框开着 → 打开命令面板 → 关面板」之后对话框的背景仍保持 inert（实测 38 个）。

**6. Tab 标签窄屏折行压进下方内容（中）**

`.cb-tab` 加 `white-space: nowrap`，`.cb-tabs` 加 `overflow-x: auto`。

**7. 隐藏的 tooltip 撑出「幽灵」横向滚动条（低）**

`visibility: hidden` 仍占布局。隐藏态加 `display: none`，hover/focus-within 时 `display: block`。

**8. preview 640 的静态抽屉示例被左裁（低）**

`.cb-drawer` 的 `width: 400px` 改成 `min(400px, 100%)` —— 视口小于 400px 时实时抽屉也不会溢出。

**9. spacious + 640 下树节点标签溢出（低）**

`.cb-tree-item .cb-lbl { flex: 1; min-width: 0; }`。

### 回归断言（162 → 165）

- `目标章节在标题栏下方` + `目标章节没有被标题栏遮住`（elementFromPoint 命中标题栏 → 失败）
- `关掉上层后下层的 inert 仍在` + `两层都关后 inert 归零`

实测：6 个页面 × 4 个宽度**零横向溢出**；表格 overflowX=auto；
叠层 inert 从 6 → 38。

### 数字

`components.css`：2073 行 / 449 规则 / 215 个类（152 基础 + 63 变体）/ gzip 13.9 KB。
README / index.html / AI-CONTRACT 同步。检查项 109 不变。

---

## [2.114.0] — 2026-12-24

### 给最近四轮修的交互补上行为回归断言

`audit_behavior.js` 以前只测了 Enter 执行命令面板、Esc 关弹层 ——
这两轮修的十几个行为（inert、Tab 陷阱、点击执行、Enter 激活菜单项、TOC 焦点恢复）
全都没有断言，下次谁改回去也没人知道。

新增（行为审计 149 → 162）：

| 断言 | 守住什么 |
|---|---|
| 打开对话框/抽屉后背景 `inert` + `aria-hidden="true"` | 2.112.0 的 `inertOutside()` |
| 关闭后 `[inert]` 归零 | 关闭时恢复背景 |
| 命令面板 Tab 后焦点仍在面板内 | 2.111.0 的 Tab 陷阱 |
| 点击命令面板条目 → 关闭 + 一条 toast | 2.111.0 的点击执行（以前只 select） |
| Flyout 菜单项按 Enter 关闭 | 2.103.0 的 Enter 激活（div 没有原生激活） |
| TOC 点击条目后焦点回到按钮 | 2.103.0 的焦点恢复 |

文档同步：README / examples/README 的行为数 149 → 162。

### 检查项 109（不变）

---

## [2.113.0] — 2026-12-24

### 第五轮子代理审计：CSS 性能与冗余（12 条，动手 4）

**骨架屏微光是库里唯一的连续非合成动画**

```css
@keyframes cb-shimmer {
  0%   { background-position: 100% 0; }
  100% { background-position: -100% 0; }
}
```

`background-position` 每帧都要把渐变重新栅格化 —— preview 一屏 9 个骨架块
就是 9 个逐帧重绘任务。改成在 `::after` 上做 `transform: translateX()`，
底色退成纯色 `--subtle-fill-secondary`。其余 6 个 keyframes 本来只动 opacity / transform。

**dist 的体积三分之一是注释** —— 新增 `dist/cobalt.min.css`

只做「去注释 + 去空行」，**刻意不写压缩器**（`gen_bundle` 注释里说清了原因：
处理字符串里的空格、选择器后代组合符，弄错就是「本地好的、线上坏」）。
保留 `/*!` 许可证头。实测：

```
cobalt.css       87.2 KB / gzip 17.1 KB
cobalt.min.css   72.7 KB / gzip 10.7 KB   (−38%)
```

检查 33 同时验证 min 文件与 `strip_css_comments(bundle)` 一致。

**两处确实被覆盖的规则**：

- `.cb-list-item:focus-visible` 出现两次（599 / 730），删掉前面那条
- `.cb-card, .cb-chart-card` 共享块里的 `padding` 对 chart-card 无效（后面改成 `--space-4`）→
  拆成 `.cb-card { padding: … }`
- `.cb-tab:focus-visible` 的 `box-shadow: var(--focus-ring)` 被后面的 inset 环覆盖 →
  只保留 `position: relative; z-index: 1`

**检查扩展**：

- 63：`@keyframes` 里禁止动 `background-position` / 宽高 / top / left / margin / padding（固定 shimmer 的修复）
- 46：选择器扫描支持跨行（`.cb-list-item:focus-visible,
  .cb-nav-item:focus-visible {` 的第一个选择器以前会被漏掉）

**文档**：README 的 gzip 数字更新（13.7 / 17），加了 `cobalt.min.css` 说明。
检查项 108 → 109。

### 没动的（审计说不值）

- `backdrop-filter` 5 处（SPEC 记录的 Mica 近似；nav 的常驻模糊在 preview 里没有移动背景）
- 40 组重复声明块（gzip 已压得很平，改逗号选择器有级联风险）
- 深色主题的 83 条在两处重复（纯 CSS 必须写两遍）
- 选择器深度最高 4、`:has()` 0、`!important` 0 —— 不需要动

---

## [2.112.0] — 2026-12-24

### 第四轮审计剩下的 3 条

**#13 弹层打开时背景没有 `aria-hidden` / `inert`**（PATTERNS 4.4 有要求，实现里没有）

`inertOutside(scrim, on)`：从 scrim 往上走，把每一层的兄弟节点标 `inert` + `aria-hidden`。

- preview 的对话框、抽屉、命令面板（共用一个 helper）
- 配方里的做同样的事 —— 复制走就能用

**#8 `confirm-destroy` 用 `.cb-dialog` 通用选择器** → 改成具体 `#confirmDialog`

**#11 命令面板输入框**：`role="combobox"` + `aria-controls` + `aria-expanded` + `aria-autocomplete="list"`

### 第四轮审计 15/15 全部处理

```
确定错误 6：1 2 3 4 5 6
不一致   6：9 10 11 12 14 15
这次 3：  13 8 11残余
```

### 检查项 108（不变）

---

## [2.111.0] — 2026-12-24

### 第四轮子代理审计：文档 JS 片段与示例逻辑（15 条，修 12）

| # | 问题 | 修法 |
|---|---|---|
| 1 | RECIPES 表单校验对 port / env 必然 `TypeError`：模板只有 name 字段有 `p.cb-err`，JS 却对每个 `.cb-textbox` 找它 | port/env 补错误容器；JS 加 `errEl && …` 判空 |
| 2 | 模态配方调用 `#openDrawer`，HTML 里没有这个按钮 | 补 `<button id="openDrawer">打开抽屉</button>` |
| 3 | 拖拽排序的 `dragover` 不检查 `dragging` —— 从页面外拖入会 `insertBefore(null)` | `if (!dragging) return;`（配方 + preview） |
| 4 | 多个配方共用顶层作用域：`const grid` / `const input` / `function select` 重名 → 同页共用时 `SyntaxError` | 8 段配方 JS 统一包 `(() => { … })()` |
| 5 | preview 命令面板点击条目只 `select(el)`，不执行不关闭 | 点击 = Enter：执行 + 关闭 + toast |
| 6 | 列表页配方的表格没有复选框，`syncBulk()` 永远数到 0、bulkbar 永远隐藏 | 补表头/行复选框（`cb-checkbox--sm`）+ 全选逻辑 |
| 9 | 命令面板没有 Tab 焦点陷阱（`aria-modal` 不拦 Tab） | 配方 + preview 都在 `onKey` 里加 Tab 循环 |
| 10 | preview 的 toast 只设 `role`，没设 `aria-live`（PATTERNS 要求显式） | 加 `aria-live`（error → assertive） |
| 11 | 命令面板输入框在文档里没有可访问名、没有 `aria-activedescendant` | 加 `aria-label` + `select()` 同步 `aria-activedescendant`（配方 + preview） |
| 12 | PATTERNS 说「对话框焦点默认落主按钮」，破坏性确认理应落「取消」 | 规则改成：普通对话框落主按钮，破坏性确认落「取消」 |
| 14 | PATTERNS 的 Tailwind 配置块是过期的手抄精简版（缺 control 色组等） | 改成生成物指针（`dist/tailwind.config.js`）+ 形状节选 |
| 15 | RECIPES `const STATES` 声明后没用 | 删掉 |

### 顺手修的两处

- 配方里 `document.querySelector('.cb-listview')` → 具体 id（`#sortableList`）；RECIPES 表单改 `#deployForm`
- RECIPES 的 `<form>` 配上了 id，确认输入框补了 `label[for]`

### 未修（留待下轮）

**#13** 弹层打开时不设背景 `aria-hidden` / `inert`（PATTERNS 4.4 有要求）；
**#8** 仍有 `confirm-destroy` 用 `.cb-dialog` 通用选择器；
**#11** 没加 `role="combobox"`。

### 验证

- 20 段 JS（配方 8 + 文档 12）全部 `node --check` 通过
- `verify` 5/5（含浏览器行为审计）

### 检查项 108（不变）

---

## [2.110.0] — 2026-12-24

### 命令面板分组标题「sticky」只写在规格里

`COMPONENTS.md` D4 写着「分组标题 Caption 12 text-fill-secondary · **sticky**」——
但 `.cb-palette-group` 没有任何 sticky 声明。规格与实现不一致。

```css
.cb-palette .cb-palette-group {
  position: sticky; top: 0; z-index: 1;
  background: var(--acrylic-background-default);
  box-shadow: var(--shadow-sticky);
}
```

顺带把 `--shadow-sticky` 从零引用变成有消费者（6 个 shadow 里唯一没人用的那个）。

### 换色流程实测

按 README 的两步走了一遍：

```
python cobalt.py build --accent '#0078D4'   → 亮 #0078D4 / 暗 #61E4FF
python cobalt.py init <dir> --update        → cobalt.css 刷新
再 build --accent '#005FB8' + init --update → 回到 #005FB8 / #61DDFF
```

两条命令都能用、产物跟着变。仓库已还原。

### 检查项 108（不变）

---

## [2.109.0] — 2026-12-24

### `init` 项目的 `cobalt-local/` 是个装饰

`init` 生成的目录里没有工具链（`cobalt.py` / `extract_core.py` / `adapt.py`），
只有 `cobalt.css` —— 但 `init` 的下一步写着「改 cobalt-local/tokens.json 换强调色」，
`cobalt-local/README.md` 也写着「改完跑 extract_core.py」。**都跑不了**：

- `find_local_dir` 查找的 `cobalt-local/` 要被工具链读才有意义
- 纯 `init` 项目里没有工具链 → 改了 `tokens.json` 不会影响页面

没有偷偷加一条「临时改仓库 tokens.json 再改回来」的路径 —— 中途失败会把仓库弄脏。
改成如实说明：

| 位置 | 补的话 |
|---|---|
| `init` 打印的下一步 | 第 2 条补「需要工具链；只有 cobalt.css 时用 build --accent 再 init --update」 |
| README 快速开始 | 文件树标「需要工具链」，补引用块说明两条路径 |
| README 换强调色 | 补「已经 init 进项目的话再加一步 init --update」 |
| `cobalt-local/README.md` | 重新生成那段补「需要工具链在项目里」的前置说明 |

真正的用法：换强调色 `python cobalt.py build --accent '#0078D4'` →
`python cobalt.py init 你的项目 --update`；要改更多 token，把 `cobalt/` 以
submodule / 直接复制放进来，再用本地覆盖。

### 检查项 108（不变）

---

## [2.108.0] — 2026-12-23

### `init` 生成的项目，`smoke.py` 说它「没用 components.css」

走了一遍新用户流程：`python cobalt.py init <dir>` 生成 index.html，引的是**单文件包
`cobalt.css`**（tokens + components 合在一起）。然后跑 smoke：

```
✗ 用了 cb- 组件类但没有引用 components.css —— 组件会完全没样式
```

它只看 href 里有没有 `components.css` 这个名字 —— 打包文件当然没有。
`cobalt.py doctor` 的 `[7] 项目引用` 有同样的假设。

修法：`cobalt.css` 视为同时提供 tokens + components（按文件名判断，不是子串）。

### 检查 12 加了一个用例

```
✓ smoke.py 认得单文件包 cobalt.css
```

用临时页面引 `../dist/cobalt.css` + `cb-btn` 类，断言 smoke 通过 ——
以后谁再改坏这条判定，`test` 会先红。

### 检查项 107 → 108

---

## [2.107.0] — 2026-12-23

### 检查 57 的判定收紧到 `class=` 属性

以前判据是「类名出现在页面**全文**里」—— 注释里提一嘴、JS 字符串里写一次都算。
现在只认两种：

- `class="…"` 属性里的（按空格切分）
- `className = '…'` 赋值（`cb-toast-host` 是动态挂的）

实测：214 个类里 213 个进过 `class=`，唯一那个 `cb-toast-host` 靠 className 命中 ——
**刚好卡在边界上**。收紧后它仍然过；把 className 赋值注释掉 → 报 `cb-toast-host`。

### tokens.json 里的 `quality` 组是零消费的死数据

- 没有任何脚本读它（`cobalt.py`/`adapt.py` 里出现 0 次）
- 内容与 `PATTERNS.md` 5.7 表 + `rules.json` 重复 —— 同一件事三份描述
- 里面还留着**已废除**的「五态齐全：Rest / Hover / Pressed / Focus / Disabled」
  （2.98 已经按 SPEC §4.2 改成按控件类型分类）

删掉。门禁规则的真身在 `rules.json`（机器可读）与 PATTERNS 5.7（人读）。

### 检查项 107（不变）

---

## [2.106.0] — 2026-12-23

### `.cb-chart-card` 名叫 card 却不是 card

```
.cb-card       { background / border / radius / shadow / padding }
.cb-chart-card { padding: var(--space-4); }     ← 只有这一条
```

preview 里两处都是 `class="cb-card cb-chart-card"`，所以看不出问题 ——
但单独写 `<div class="cb-chart-card">` 就**只剩一条 padding**，没有背景、没有边框。

现在 `.cb-chart-card` 共享卡片外观：

```css
.cb-card,
.cb-chart-card { … 同一套背景/边框/圆角/阴影/padding … }
```

### SPEC 里补了「组件不消费」的说明

- `--chart-*` / `--chart-sequential-*`：组件只给壳，画布是应用层的事
- `--grid-columns` / `--grid-gutter` / `--grid-margin`：同断点表，组件 CSS 里没有栅格类

以前 `--pane-min/--pane-max` 有这句说明，图表和栅格没有 —— 读到的人会以为有现成实现。

### 第三轮审计的进度

```
已修 9 条：#1 #5 #6 #7 #9 #10 #11 #14 #15
待处理 4 条：#2 quality 组零消费、#8 shadow-sticky、#12 检查 57 的判定太松、#13 变体覆盖
```

### 检查项 107（不变）

---

## [2.105.0] — 2026-12-23

### 第三轮子代理审计（未使用的 token / 变体）：先修 7 条

| # | 问题 | 修法 |
|---|---|---|
| 1 | `:root` 里 **10 个变量各声明两遍**（控件高度、chip 高度、描边粗细）—— adapt.py 的 `size` 组和 `density` 组都写了它们；值相同所以看不出来 | adapt.py 的 size 输出去掉重复的键（按「谁来写」显式列 10 个） |
| 11 | `.cb-btn--icon.cb-btn--sm` 只补了 width，`--sm` 的 `padding: 0 12px` 仍在 → 24px 宽 − 24px padding = **内容区 0 宽**（16px 图标溢出） | `--icon.--sm` / `--icon.--lg` 补 `padding: 0` |
| 7 | `.cb-chip` 写死 `height: 28px` + `cobalt-ignore`，而 density 块为它输出的 24/32 **永远没人用** | 改 `height: var(--chip-height)` |
| 5 | `--z-palette` 零引用 → 命令面板的 z-index 仍是 dialog(300)，而 toast 是 400 —— **toast 会盖在面板上** | `.cb-scrim--palette` 加 `z-index: var(--z-palette)` |
| 6 | `--z-dropdown` 零引用，flyout 用的是 `--z-overlay`(200) | flyout 改 `var(--z-dropdown)` |
| 12 | 检查 57 的判定是「类名出现在页面**全文**中」—— 145/214 个类只在 preview 里出现过 | （下一轮处理） |
| 14 | `.cb-chart-card` 名叫 card 却不是 card，必须与 `.cb-card` 同用且无人告知 | （下一轮处理） |

### 新增检查 81

```
✓ tokens.css 的 11 个块里没有重复声明
```

先按 `:root` 扫描发现 10 个重复，第一版 filter 只挡住一半 ——
`core["density"]["default"]` 是嵌套结构（`controlHeight: {sm,md,lg}`），
用顶层键去过滤只能拦住 `chipHeight` 这类。

验证：往 `:root` 重复插一行 `--space-1` → `--space-1 × 2`。

### 检查项 106 → 107

---

## [2.104.0] — 2026-12-23

### 表单控件的「假标签」

`.cb-field` 里 5 个输入框配了 `<label>默认</label>`，但**没有 `for`、也没包住
input** —— 看着有标签，读屏软件读到的却是「编辑框，空白」。

preview 里一共 12 个这样的控件（含搜索框、标签输入、命令面板、对话框确认框、
焦点演示、多行输入）。全部补上名字：

- 有可见 label 的：加 `id` + `label[for]`
- 没有可见 label 的：`aria-label`

### 新增检查 80

```
✓ 6 个页面的表单控件都有可访问名
```

认四种来源：`label[for]`、被 `<label>` 包住、`aria-label(-ledby)`、`title`。

负向验证：去掉 `tbHelp` 的 id → `preview.html:320` 被抓到。

### 检查项 105 → 106

---

## [2.103.0] — 2026-12-22

### 键盘与语义：审计剩的最后三条

| # | 问题 | 修法 |
|---|---|---|
| 10 | Flyout 菜单项是 `div[role=menuitem]`，**没有原生 Enter/Space 激活** —— 方向键能移进去但按 Enter 没反应 | `onKey` 里加 Enter/Space → `el.click()` |
| 10 | TOC 面板里点章节后 `close()`，焦点跟着被隐藏的 `<a>` 消失 | `close()` 之后 `btn.focus()`（Esc 分支本来就有，点击分支漏了） |
| 11 | `<a class="cb-nav-item">` **没有 href** → 不在 Tab 顺序里；而且 `<a>` 上写 `aria-selected` 不合法 | 加 `href="#"`，选中态改 `aria-current="page"`；CSS 加 `[aria-current="page"]` 选择器 |
| 11 | `.cb-combobox` 是 `<div>` 却写了 `:focus-visible` —— 没 tabindex，永远命不中 | 加 `role="combobox" tabindex="0" aria-expanded="false" aria-haspopup="listbox"` |
| 12 | `<a class="cb-btn cb-btn--accent">` 带下划线（`.cb-btn` 没重置 text-decoration） | `.cb-btn` 加 `text-decoration: none` |
| 12 | index.html 只写 `localStorage.setItem`，**没有任何读取方** —— 刷新就丢，写的是死数据 | `<script>` 开头读回 `cobalt-theme` / `cobalt-density` |

第 11 条里那个 `<a>` 没有 `href` 是典型的「看起来能点」：有 hover 背景、有选中态条，
偏偏 Tab 走不进去。

### 新增检查 78 / 79

```
78  导航链接要能 Tab 到、选中态用 aria-current   （<a> 无 href / 用 aria-selected → 报错）
79  可聚焦的 div 必须带 tabindex                （cb-combobox 没 tabindex → 报错）
```

负向验证：去掉一个 `href` → `preview.html:157`；去掉一个 `tabindex` → `settings.html:57`。

### 检查项 103 → 105

---

## [2.102.0] — 2026-12-22

### components.css 的缩进：一半顶格一半缩进

381 行块内声明是顶格的（`background: …;` 从第 0 列开始），其余缩进两格 ——
同一个文件两种写法。一次脚本写文件时丢了缩进，之后没人发现。

规范化：块内一律两格、声明续行四格。**纯空白改动**（`git diff -w` 只有一处：
`}.cb-segmented {` 这行粘在一起的被拆开）。

### 那次格式化差点出事

第一版格式化器把 `}.cb-segmented {` 里的**选择器吃掉了**：

```diff
-}.cb-segmented {
+}
+display: inline-flex; …
```

`components.css 括号不平衡` 当场失败，从备份恢复、改成先拆行再缩进。
教训：**纯空白改动也要跑检查**，因为它可能不是纯空白。

### a11y：14 个纯图标按钮没有可访问名

```
<button class="cb-close">&#xE711;</button>        ← 读屏软件只会念「按钮」
```

preview.html 里有 14 个这样的按钮（关闭、字幕、全屏、副本数加减、新建标签、
三个 tooltip 触发器）。全加了 `aria-label`。

### 表格复选框：从行内 style 改成组件

DataGrid 里的 5 个复选框是裸 `<input>` + 行内 `appearance:none;width:16px;…`：
- 不在 `.cb-checkbox` 里 → **选中了也没有对勾**（`::after` 不生效）
- 行内 style 重写了组件外观，违反「只写布局」的约定

新增 `.cb-checkbox--sm`（16px 紧凑档），5 个复选框改用
`<label class="cb-checkbox cb-checkbox--sm"><input aria-label="选择 api-gateway"></label>`。

### 新增检查 77

```
✓ 6 个页面的按钮都有可访问名
```

判据：`<button>` 里去掉标签和实体后没有文字，且没有 `aria-label` / `title` /
`aria-labelledby` → 报错。验证：去掉一个 `aria-label` → 抓到 `preview.html:692`。

### 数字又变了

214 类（+`cb-checkbox--sm`）/ 446 规则 / 2042 行 / 69 KB。
README 三处 + index.html 卡片 + AI-CONTRACT 同步。检查项 102 → 103。

### 还没修的

- **#10** Flyout 菜单项 `div[role=menuitem]` 无法用 Enter 激活；TOC 关闭后焦点丢失
- **#11** 导航 `<a>` 没有 `href`（键盘不可达）；combobox 是 `<div>` 无法聚焦
- **#12** index 的 `<a class="cb-btn">` 有下划线；写 localStorage 却没有读取方

---

## [2.101.0] — 2026-12-22

### 第二轮子代理审计（示例页 / 集成片段）：先修 8 条

| # | 位置 | 问题 | 修法 |
|---|---|---|---|
| 1 | `RECIPES.md` 表单错误处理 | 必填星号也用了 `.cb-err`，JS `querySelector('.cb-err')` 拿到的是**星号**（还带 `aria-hidden`）—— 错误消息写进 label，真正的错误段落永远 hidden | 星号去掉类；内层用 `data-err-text`；JS 改成 `p.cb-err` → `[data-err-text]` |
| 2 | `RECIPES.md` 模板 C 对话框 | 只有 `.cb-dialog`，没有 `.cb-scrim` —— 照抄得到的是页面流里的一个框，不是弹层（`aria-modal` 是假的） | 套上 `.cb-scrim`，标题改 `h3`（和 preview / REFERENCE 一致） |
| 3 | `RECIPES.md` | `cobalt-skeleton` / `cobalt-mono` **全库不存在**（只剩旧的 `cobalt-` 前缀） | 改 `cb-skeleton` / `cb-code` |
| 4 | `stacks.md` Tailwind 片段 | `text-on-accent` 不会被生成（`on-accent` 是 `accent` 下的键 → 应为 `text-accent-on-accent`） | 改类名 |
| 5 | `ai-snippet.md` | 外层 ```markdown 里嵌 ```html / ```bash —— 按 CommonMark，**第 20 行的裸围栏就把外层关掉了**，后面的规则变成散文本、文件末尾开着一个没关的块 | 外层改四个反引号 |
| 6 | `examples/settings.html` | `h2.cb-title` / `span.cb-caption` **没有基础规则**（只在容器里才有）→ 浏览器默认 21px/700 | components.css 补 `.cb-title` / `.cb-caption` 基础规则 |
| 8 | `preview.html` | `--chart-axis` / `--chart-label` / `--chart-grid` **三个变量不存在** → 底轴线、网格线不可见，标签颜色退回继承 | 换 `--divider-stroke-default` / `--text-fill-secondary` |
| 13 | 多处 | `.cb-mono` 只定义在 `.cb-datagrid td.cb-mono` → 其它地方用不成等宽 | components.css 补 `.cb-mono` 基础规则 |
| 14 | `preview.html` | `.palette-demo`、重复的 `.grid3` 是死规则，还有一行 `te-columns: …` 是截断残片 | 删掉 |
| 15 | `README.md` 卡片片段 | `<div class="cb-card-head">标题</div>` 没有 `.cb-card-title` → 标题是 400 正文 | 补 `<span class="cb-card-title">` |

**第 6 条最值得说**：`.cb-title` 在 CSS 里出现 7 次、全是在容器里
（`.cb-empty .cb-title`、`.cb-toast .cb-title`…）。单独用就一点样式都没有 ——
而检查 24 只确认「这个类存在」，检查 57 只确认「这个类被用过」。

### 数字跟着变

components.css 加了 3 条基础规则 → **2033 行 / 444 规则 / 213 类**（gzip 13.2 KB）。
README 两处 + index.html 卡片同步（检查 53 会拦）。

### 还没修的（下一轮）

- **#7** preview.html 的 DataGrid 复选框用行内 style 重写了组件外观（没有对勾）
- **#9** 14 个纯图标按钮没有 `aria-label`；5 个文本框的 `<label>` 没 `for`
- **#10** Flyout 菜单项 `div[role=menuitem]` 无法用 Enter 激活；TOC 关闭后焦点丢失
- **#11** 导航 `<a>` 没有 `href`（键盘不可达）；combobox 是 `<div>` 无法聚焦
- **#12** index 的 `<a class="cb-btn">` 有下划线；写 localStorage 却没有读取方

---

## [2.100.0] — 2026-12-21

### `python cobalt.py --version` 之前是「未知命令」

```
$ python cobalt.py --version
未知命令: --version
<然后打印整篇帮助>
```

这是个所有人都会先敲的命令，报「未知命令」很怪。现在：

```
$ python cobalt.py --version
Cobalt 2.100.0
$ python cobalt.py -V
Cobalt 2.100.0
```

版本号仍然只有一个来源（`tokens.json` 的 `$version`）。`--help` 里加了这一行，
README 的命令块也补了（检查 58 / 66 会盯着）。

### 检查 17 多了一个来源

版本号一致性原来查四处（VERSION / tokens.json / CHANGELOG / 快照）。
现在再查 `--version` 的输出 —— **别让它某次重构后变成硬编码**。

### 一次没成的性能尝试（已撤回）

想给检查 42 / 61 共用一个「文件字节缓存」：两条检查各把全仓库读一遍。
加完量了三次，**总耗时从 11s 变成 12.7s —— 但在同一台机器上交替量基线，
基线也是 16–21s**。

当时有个子代理在并发跑，机器负载把测量搅乱了；而单独 profile 时
两条检查的实际开销只有 0.2–0.46s（大头不是读文件，是逐行乱码判定）。
**没有证据说缓存有收益，就不留这段代码** —— 撤回了。

---

## [2.99.0] — 2026-12-21

### 剩下的 4 条「过时」，全是数字

| # | 位置 | 写的 | 实际 |
|---|---|---|---|
| 13 | README / ai-snippet 对比表 | 组件库版「**4 条**规则 / **16 个**声明」 | `monitor.html` 的 `<style>` 只有 **1 条规则 / 3 个声明** |
| 13 | AI-CONTRACT | 「组件库版只有 **16 个**声明」 | 3 个 |
| 14 | README | 「**13 类**规则」 | `cobalt.py rules` 输出 **16 条**（12 CSS + 4 Tailwind） |
| 15 | AI-CONTRACT 的 grep | `\.cb-[a-z-]*` | 漏 4 个带数字的类（`cb-skel-l1` / `cb-tree-indent-1`…）→ 改成 `[a-z0-9-]*` |
| 12 | PATTERNS §4.1 对比度矩阵 | 13.6 / 15.3 / 5.7 / 9.2 … | 用 `contrast.py` 现算：7 行里 **6 行不符**（见下） |

对比度矩阵（亮色 / 暗色）：

```
                旧          新
text-fill-primary    13.6/15.3  →  15.8/16.3
text-fill-secondary   5.7/9.2   →   5.7/10.5
text-fill-tertiary    3.5/5.6   →   3.3/5.7
text-on-accent        5.9/12.6  →   6.3/11.7
accent-text-primary   8.9/10.4  →   9.0/12.2
system-critical       5.1/6.8   →   4.8/6.6
system-success        4.8/7.2   →   4.8/5.6
```

**定性结论仍然成立**（都 ≥AA、tertiary 仍只适合大字）—— 错的只是数字。

### 新增检查 76

```
✓ PATTERNS §4.1 的 7 行对比度数字与实算一致
```

用 `contrast.py` 现算，容差 ±0.15（表格一位小数）。

**第一版把检查 53 弄红了**：README 里新写的「16 条规则」被当成 CSS 规则数。
检查 53 现在跳过讲 lint 规则的行；文案也改成「16 条 **lint** 规则」。

验证：把 `system-success` 暗色改回 7.2 → `[dark] … 写 7.2 实算 5.57`

### 检查项数 101 → 102（五处）

---

## [2.98.0] — 2026-12-17

### 子代理审计的四条「矛盾」，全是「文档互相打脸」

| # | 矛盾 | 修法 |
|---|---|---|
| 8 | `AI-CONTRACT` 第 10 条「**五个状态缺一不可**」/ `CONTRIBUTING` PR 要求「五态齐全」 —— 而 `SPEC` §4.2 明确写着「旧版这里写的是『必须完整五态，缺一不可』…有些状态本来就不该有」 | 两处都改成按控件类型分类（按钮类五态 / 输入类无 Pressed / 只读展示只有 Rest+Focus） |
| 9 | `PATTERNS` 5.7 表：「视觉回归 \| **Playwright** 截图对比」 —— README 明说「没有引入 Playwright 这类重依赖」 | 改成 `browser_audit.mjs` 的渲染断言（读 `getComputedStyle`，不截图） |
| 10 | `ONBOARDING` 先说「`cobalt-local/` 不属于 submodule，所以更新永远不冲突」，下一节的命令却是 `cp -r … cobalt/cobalt-local`（**放进子模块里**） | 改成 `cp -r cobalt/local-template cobalt-local` + ⚠️ 说明，并指向 `local-template/README.md` |
| 11 | `PATTERNS` 树：「`tokens.json` 唯一事实来源（**唯一手写的文件**）」，两段后又写「只有 `tokens.json` **与 `names.json`** 是手写的」 | 树里补上 `names.json`（SPEC 的树同样处理） |

第 10 条最危险：照它做，`git submodule update --remote` 一跑，
本地覆盖层就没了 —— 而 `local-template/README.md` 里恰恰用 ⚠️ 写着这件事。

### 新增检查 75

```
✓ 文档没有声称仓库里没有的东西（五态一刀切 / Playwright）
```

两条规则：
1. 契约类文档里不许出现「五态齐全 / 缺一不可」的一刀切说法（SPEC 除外 —— 它在讲「旧版怎么说」）
2. 提到 Playwright 的行必须是否定语境（没有 / 不用 / 不引入…）

**第一版报了 3 处误报**：我自己刚写的「按钮类五态齐全」、SPEC 的「核了一遍只有 cb-btn 五态齐全」、
PATTERNS 的交付清单。收紧成「只在契约文档 + 允许按钮类/分类表等限定词」才干净。

验证：往 AI-CONTRACT 末尾加「五态齐全，缺一不可」和「靠 Playwright 截图」→
两处都被抓到（`:295` / `:297`）。

### 检查项数 100 → 101（五处）

---

## [2.97.0] — 2026-12-17

### 子代理审计剩下的「错」，一次修五条

| # | 位置 | 问题 | 修法 |
|---|---|---|---|
| 3 | `RECIPES.md` | 「组件 CSS（一次写好，全局复用）」小节**只有一个标题和一句「集中在这里：」**，下面直接 `---`，全文件 0 个 CSS 块 | 改成「不用抄，直接引」+ 两行 `<link>` |
| 4 | `SPEC.md:19`、`PATTERNS.md:363` | 目录树里 `dist/` 下面写着 `tokens.css` —— 它其实在**仓库根**，`dist/` 里没有 | 换成真实内容（`cobalt.css` / `umg-tokens.json`） |
| 5 | `CONTRIBUTING.md:157` | `cp -r cobalt/local-template cobalt/cobalt-local` —— `local-template` 在**仓库根**，`cobalt/` 下没有 | `cp -r local-template cobalt-local` |
| 6 | `integrations/stacks.md:97` | Streamlit 片段不是合法 Python（两个 `with` 并列，第一个没 body） | 改成 for 循环累积 |
| 7 | `examples/README.md:3` | 「**两个**可以直接打开的页面」，下面列了三个 | 改成「三个」 |

第 3 条尤其讽刺：`CONTRIBUTING.md` 说那 545 行重复 CSS「已删除」，删完之后
**标题留了下来**，而检查 3 的断言是「RECIPES 里没有组件 CSS」—— 空小节照样通过。

### 新增检查 74

```
✓ 文档里 4 个 python 代码块全部能编译
```

检查 36 查 `.js` 语法，检查 74 查 `.md` 里的 `python` 块 —— 照抄文档的代码不该报错。

**第一版漏了那个 Streamlit 错误**：我把「含 `<`」当成占位符跳过，而坏块里有
`<style>`。收紧成「只把 `<中文>` 当占位符」之后才抓到。

验证：改回坏写法 → `✗ stacks.md:97 expected an indented block after 'with' statement`

### 检查项数 99 → 100（五处）

---

## [2.96.0] — 2026-12-17

### `build --accent` 是一句空话

子代理审计报的第一条，我自己验了：

```
$ python cobalt.py build --accent '#0078D4'
  自定义种子色: #0078D4
✓ Token 校验通过
  → tokens.css (17.5 KB) ...
$ grep 'accent-fill-default' tokens.css
  --accent-fill-default: #005FB8;      ← 一点没变
```

`custom_accent` 在整个 `cobalt.py` 里只出现 **1 次**（函数签名），`cmd_build`
从来没读过它。README / PATTERNS / SPEC 都把 `build --accent` 当作换强调色的方法 ——
**那是文档承诺、实际不生效的功能。**

### 现在真的会改

`apply_accent_seed()` + `cmd_build` 的第一步：把种子按 `derive_accent()` 派生出亮暗
两套 accent token，**写回 `tokens.json`**，再走同一条流水线（extract_core → adapt.py）。

```
$ python cobalt.py build --accent '#0078D4'
  ✓ 种子色已写入 tokens.json：亮色 #005FB8 → #0078D4，暗色 #60CDFF → #61E4FF
  → tokens.css (17.5 KB)
$ grep 'accent-fill-default' tokens.css
  --accent-fill-default: #0078D4;      ← 变了
```

写回源文件而不是只改产物 —— 否则 `tokens.css` 来自 A 数据、`tokens.json` 写的是 B，
下一次 `check` 就报不同步。

### 顺手发现：SPEC 的派生规则和实现不一样

- SPEC 说「暗色 seed：H-8°，**S 保持**，L 归一到 69%」
- 实现是 `S = max(S, 60)`（低饱和的种子会被抬高）

实测差异：

```
Fluent 默认 #005FB8 → SPEC 规则给 #60CDFF，实现给 #61C8FF
紫        #6B2FA0 → S=54.6 被抬到 60
```

规则改成实现的样子，并说明为什么要有 60 这个下限。
预设表也改了表头：「暗色 seed（按规则派生）」→「（写死）」——
那些值用的是各配色官方值，本来就不是派生的。

### 新增检查 73

```
✓ SPEC §1.1 的派生规则与 derive_accent() 一致
```

两条：①SPEC 必须写明 `max(S, 60)`；②拿 `#005FB8` 按 SPEC 的规则算一遍，
必须等于 `derive_accent()` 的结果。

验证：把 SPEC 那句改回「S 保持」→ `✗ SPEC §1.1 与 derive_accent 不一致`

### 检查项数 98 → 99（五处）

---

## [2.95.1] — 2026-12-17

### 搬进 cobalt.py 之后，汇总任务找不到 cobalt.py

v2.95.0 的 CI：五个平台全绿（macOS 这次排到了，18 秒），**汇总任务却挂了**：

```
python: can't open file '/home/runner/work/cobalt/cobalt/cobalt.py':
        [Errno 2] No such file or directory
```

原因：`result` 这个 job 从来没有 `actions/checkout` —— 之前它的步骤是纯 shell
（判 `needs` 的结果、拼字符串），不需要仓库文件。现在要跑 `cobalt.py`，就得先 checkout。

顺手显式声明权限：

```yaml
    permissions:
      actions: read      # 读 jobs 明细
      contents: read
```

### 教训

**把逻辑搬进仓库，就把「拉仓库」这件事变成了前置条件。**

这类错误本地测不出来 —— 本地永远有文件。`ci-summary` 的判定逻辑有检查 72 盯着，
但「CI 里到底能不能跑起来」只有 CI 能回答。

---

## [2.95.0] — 2026-12-17

### 把 CI 的判定逻辑从 YAML 里搬出来

v2.94 的判定写得对，但它只存在于 `validate.yml` 的 30 行内联 Python 里 ——
**本地跑不了，也就没法测**。而这段逻辑恰恰决定「CI 红不红」。

现在：

```bash
python cobalt.py ci-summary --run-id "$GITHUB_RUN_ID"   # CI 里
python cobalt.py ci-summary --jobs jobs.json            # 本地/测试用
```

workflow 里那 30 行缩成一行。

### 新增检查 72

用四组假数据当场验分类：

```
✓ 4 种 CI 情况判定正确（全绿 / 排队取消 / 真失败 / 中途取消）
```

CLI 端到端也验了（临时 JSON → 真实退出码）：

```
✓ 全绿             rc=0   三个平台全部通过
✓ macOS 排队取消    rc=0   除排队取消外全部通过
✓ macOS 真失败      rc=1   有平台真的失败了
✓ 跑到一半取消      rc=1   有平台真的失败了
```

### 顺带

- `--help` 里补了 `ci-summary`
- 检查 59 里登记「这条只能在 CI 跑（需要 token），判定逻辑由检查 72 覆盖」
- README 的 CI 代码块补了这一行（检查 66 会盯着）

### 检查项数 97 → 98（五处）

---

## [2.94.1] — 2026-12-17

### 2.94.0 的判定，实测有效

v2.94.0 推上去之后 macOS 照例排队 15 分 01 秒被平台取消：

```
✓ ubuntu-latest / Python 3.12
✓ ubuntu-latest / Python 3.11
✓ windows-latest / Python 3.12
✓ windows-latest / Python 3.11
✗ macos-latest / Python 3.11        cancelled（0 步骤）
✓ 全部通过                            ← 绿了，并输出：
   ! macos-latest / Python 3.11 没排到 runner（平台取消，不是代码问题）
```

**汇总检查「全部通过」是绿的**，带一条明确的警告。

### 一个容易误会的点：run 页面仍然是红的

同一份 run 在列表里显示 `failure` —— 因为 GitHub 把「被取消的作业」算进了
**run 级别**的结论。门禁要看的是 `全部通过` 这个**检查**，不是 run 状态。

README 里把这点写清了：**分支保护挂 `全部通过`，别挂整个 run。**

---

## [2.94.0] — 2026-12-17

### 15m01s 不是 timeout 干的

v2.93 把 `timeout-minutes` 统一成 60，v2.93 的 CI 仍然：

```
macos-latest / Python 3.11   ✗  15m01s cancelled   0 个步骤执行
```

**同一个 15 分 01 秒，改了上限也没变。** 所以这不是 `timeout-minutes` 干的 ——
是 GitHub 对**长时间排不到 runner 的 macOS 任务**直接取消（页面上的
capacity constraints 那句话就是指这个）。

我前面两版（2.68 加 15 分钟、2.91 按平台给 60）**都改错了地方**。

### 该改的是「怎么判定」

把「失败」和「没排上队」分开。汇总任务现在查一次 API，按作业明细判：

| 情况 | 判定 | 退出码 |
|---|---|---|
| `cancelled` 且 **0 个步骤** | 没排到 runner → `::warning::` | 0 |
| `failure` / 带步骤的 `cancelled` | 真失败 → `::error::` | 1 |
| `success` | 通过 | 0 |

四种场景都验过（用假数据跑同一段判定逻辑）：

```
全部绿                  → 通过
macOS 排队被取消（0 步）  → 警告
macOS 真失败（有步骤）    → 失败
macOS 跑到一半被取消      → 失败
```

**「跑到一半被取消」仍然算失败** —— 那可能是真的卡住（超时、手动取消），
不能一概当基础设施。

### 为什么不干脆去掉 macOS

跨平台的坑是真的踩过（`D:/` 开头在 Windows 被当相对路径），
不能因为排队问题就不测。**要改的是判定，不是覆盖面。**

`timeout-minutes` 保留 60 —— 它现在的作用是「真卡死时 60 分钟内一定失败」，
而不是每天取消一次 macOS。

---

## [2.93.0] — 2026-12-17

### 按平台给超时的写法，没生效

v2.91 改成：

```yaml
timeout-minutes: ${{ matrix.os == 'macos-latest' && 60 || 15 }}
```

v2.92 的 CI：

```
macos-latest / Python 3.11   ✗  15m01s cancelled   0 个步骤执行
```

**还是 15 分钟。** 表达式在这个键上没起作用（同一个数字、同一种「一步都没跑」的形态）。

不再猜 —— 改成固定值：

```yaml
timeout-minutes: 60
```

- 正常任务 1.5 分钟，**卡死才会跑到 60** —— 抓卡死的目的仍然达到
- macOS 排队 15–20 分钟也能等到 runner（它真正执行 10–15 秒）
- 代价：真卡死时要等 60 分钟才失败。可以接受 —— 卡死是罕见事件，
  而 macOS 排队是每天的事

### 三次尝试的账

| 版本 | 做法 | 结果 |
|---|---|---|
| 2.68 | 加 `timeout-minutes: 15` | macOS 排队超时被取消 |
| 2.91 | 按平台给 15 / 60 | 表达式没生效，仍 15 |
| 2.93 | 统一 60 | —— 待验证 |

**「看起来更聪明的写法」没有验证就等于没写。**

---

## [2.92.0] — 2026-12-17

### README 让你「直接手改 tokens.css」，CONTRIBUTING 说「不要手改」

```
README.md「方式三：不用任何工具」
  直接手改 `tokens.css`。`check` 会提示它与 JSON 的差异，但不影响使用。

CONTRIBUTING.md
  只改 `tokens.json`，然后重新生成。**不要手改 `tokens.css`**（它是产物）。
```

**两处互斥。** 而且 README 那句还不准确：`check` 只查 5 个关键，
手改过的值它看不出来 —— 下次 `build` 一覆盖就没了。

统一成一种说法：

- README「方式三」：改 `tokens.json`，用任意语言的小脚本写进 `tokens.css`
  （工具链不是必需的，只是省事）；加一句 ⚠️ 手改会被覆盖
- AI-CONTRACT §5：删掉「或手改」

### 新增检查 71

```
✓ 文档里没有「不要手改」与「手改」并存的矛盾说法
```

判据：同一文档中既有「不要手改 X」又有别处「手改 X」（X = 产物文件）。
**例外**：「不要做的事」那张 `| ❌ |` 表格里的行本来就列的是禁令 ——
它会误报（第一次就跑出 CONTRIBUTING:103）。

验证：在 README 末尾加「不要手改 tokens.css」→ 抓到。

### 检查项数 96 → 97（五处）

---

## [2.91.0] — 2026-12-17

### 我自己加的 15 分钟上限，把 macOS 掐死了

v2.68 给 job 加了 `timeout-minutes: 15`，理由是「卡死要变成失败，不要变成含糊的取消」。

这一版的 CI：

```
macos-latest / Python 3.11   ✗  15m01s cancelled
                              ↑ 一步都没执行
```

**`timeout-minutes` 是从「任务开始」算的，排队等 runner 的时间也算在内。**
macOS runner 很少（GitHub 自己在页面上写着 capacity constraints），
经常排 10 分钟以上 —— 我这条上限把它掐在「还没轮到你」的位置。

而它真正跑起来只要 10–15 秒。

### 改成按平台给上限

```yaml
timeout-minutes: ${{ matrix.os == 'macos-latest' && 60 || 15 }}
```

- macOS：60 分钟（排队留足，执行 10 秒）
- 其他：15 分钟（本来 1.5 分钟）

**教训：给「执行」设的上限，可能实际在给「排队」设上限。**
两件事在 `timeout-minutes` 里是同一个数字。

### 顺带：这次检查 53 的扩展是对的

同一版里把类数扫描推到全文档，抓到 `AI-CONTRACT.md` 的「202 个类」（实际 213）。

---

## [2.90.0] — 2026-12-17

### AI-CONTRACT 说「全库有 202 个类」

实际 213。

这个数字本来有人管 —— 检查 53。但它**只扫 README**
（后来加了 index.html，也就那两个文件）。

`AI-CONTRACT.md` 是一份被 AI 全读的文档，它写「全库有 202 个类」，
读它的模型就会以 202 为准。

改 202 → 213，并把检查 53 的类数扫描推到**所有文档**：

```
✓ README 规模数字一致：2014 行 / 441 规则 / 213 类（152 + 61），全文档类数无过时
```

验证：把 AI-CONTRACT 的 213 改回 202 →

```
✗ AI-CONTRACT.md: 202 个类 —— 实际 213 个类 / 441 条规则
```

### 顺带查了版本与 tag

```
CHANGELOG 版本数 93   git tag 数 92
有版本没 tag：1.0.0
```

`1.0.0` 是最早的版本，tag 从 `v2.0.0` 才开始 —— 历史事实，不是错误。

**没有加检查**：CI 的 `actions/checkout` 默认 `fetch-depth: 1`，
拉不到 tag，加这条检查在 CI 上只会误报。

---

## [2.89.0] — 2026-12-17

### 同一类错，PATTERNS.md 里还有一处

上一轮修了 README 的重复 doctor，同时把检查 70 从「只看 README」推开到所有文档 ——
立刻在 PATTERNS.md 抓到一个更像 bug 的：

```bash
python cobalt.py build                     # 全部生成（推荐，零依赖）
python cobalt.py build --accent '#0078D4'  # 换强调色种子
python cobalt.py check                     # 校验 + 检查产物同步

# Node 等价实现（产物字节级一致）      ← 这句是过时的
python cobalt.py check                   ← 而且是重复的
```

**那句「Node 等价实现」是过时的** —— 仓库里没有 Node 版构建
（`test.mjs` 只是调用 `adapt.py`）。下面那条命令只是复制粘贴的重复行。

两行都删掉。

### 检查 70 的两类例外

推开到全文档时立刻发现两类「看起来重复、其实合理」的块，都得放过：

| 例外 | 例子 | 判据 |
|---|---|---|
| 步骤序列 | 「改前 test / …改动… / 改后 test」 | 块里有 `…` |
| 编号流程 | CONTRIBUTING 的 1.…8. 提交流程 | 块里 ≥2 个 `# 1.` 形式的步骤注释 |

不加这两条例外，检查会误报两处 —— 而**误报的检查等于没有检查**
（人会开始忽略它）。

验证：把「Node 等价实现 + 重复 check」插回 PATTERNS →

```
✗ 1 条命令在同一个 bash 块里重复：PATTERNS.md: python cobalt.py check
```

### 检查项数 96（不变）

这一轮改的是检查 70 的覆盖范围，没有新增段落。

---

## [2.88.0] — 2026-12-16

### README 命令表里 doctor 写了两遍

「方式一：Python」那个 bash 块：

```
python cobalt.py doctor     # 体检：接入有没有配错（出问题先跑这个）
python cobalt.py build      …
…
python cobalt.py render     # 浏览器审计入口（含线上直链）
python cobalt.py doctor     # 体检：接入有没有配错      ← 重复
```

删掉第二处。顺带**补上 smoke.py 的用法**（之前只在目录树里提了文件名）：

```
python smoke.py <页面> --root .  # 运行时体检（资源可达 + 类名存在）；加 --verbose 看检查了什么
```

### 新增检查 70

```
✓ README 的 bash 块里没有重复命令
```

只查不含省略号（`…`）的块 —— 含省略号的块是**步骤序列**：

```
python cobalt.py test        # 改之前确认基线是绿的
# …改动…
python cobalt.py test        # 必须全绿
```

同一条命令跑两次是流程的一部分（第一次修掉了，第二次是回归验证）。

验证：再插一行 doctor → `✗ 1 条命令在 README 的同一个 bash 块里重复：python cobalt.py doctor`

### 顺带核了「文档里提到的脚本」

`python xxx.py` 一共 4 个脚本：`adapt.py` / `cobalt.py` / `extract_core.py` / `smoke.py`，
都存在。反向（每个 .py 都要在文档出现）：9 个脚本全被提到。

### 检查项数 95 → 96（五处）

---

## [2.87.0] — 2026-12-16

### 上一轮那次扫描，变成永久检查

上一轮发现「ONBOARDING 写了 `smoke.py --verbose`，但 smoke.py 没有」的时候，
是临时扫了一遍文档：

```
python <脚本>.py … --xxx   →  这个 --xxx 该脚本认不认
```

这一轮把它固化成检查 69。覆盖所有 `python xxx.py …` 形式的文档行：

```
✓ 文档里写的脚本选项都真实存在
```

判据是「选项名出现在那个脚本的源码里」（`--root`、`--verbose`、`--only`…）。
够简单，也够用 —— 脚本的选项解析都是字面量字符串。

验证：把 ONBOARDING 的 `--verbose` 改成 `--nope` →

```
✗ 1 处文档写了脚本不支持的选项：ONBOARDING.md:161 smoke.py --nope —— 会被静默忽略
```

### 和检查 68 的分工

```
68  --help 必须列出代码真正解析的选项      （代码 → 文档）
69  文档里写的脚本选项必须真的存在          （文档 → 代码）
```

一个方向各一条。这类「两边必须一致」的事，两个方向都要有，不能只做一个。

### 检查项数 94 → 95（五处）

---

## [2.86.0] — 2026-12-16

### ONBOARDING 让你跑 `smoke.py --verbose` —— 它没有这个选项

ONBOARDING.md 第 4 步「你验收什么」：

```bash
python cobalt/smoke.py <页面> --root . --verbose
```

而 smoke.py **只认 `--root`**。`--verbose` 被静默忽略 ——
用户照着敲，出来的是和没加一样的结果，还以为「verbose 没东西可看」。

改成真的支持：

```
  ✓ examples/monitor.html
      · 样式表引用 2 个：../tokens.css, ../components.css

检查 1 个文件
  0 error   0 warning   0 info

✓ 通过
```

`--verbose` 额外的就是那一行 `·` 说明（每文件「检查了什么」）。
不加就还是原来的输出。

实现上 `check()` 加了个可选 `notes` 出参 —— 传了才收集，
默认 `None` 一个字不影响现有调用（cobalt.py 里通过子进程调它）。

### 顺带扫了「文档里写的选项」

`python <脚本>.py … --xxx` 一共 14 处（cobalt.py 9、smoke.py 5），
选项都是现在真实支持的：`--update` `--only` `--timing` `--accent` `--root`。

---

## [2.85.0] — 2026-12-16

### `--help` 没提两个开关

`cobalt.py` 真正解析的选项有 5 个：

```
--accent   build 换种子强调色
--json     lint 输出 JSON
--port     render 换端口
--strict   lint 把 warning 也算失败
--update   api / init 更新
```

`--help` 里只写了 `--json` / `--strict` / `--update` ——
**`--accent` 和 `--port` 不读源码就不知道有**。

补上：

```
python cobalt.py build --accent '#0078D4' # 换个种子强调色再生成
python cobalt.py render --port 9000       # 换个本地端口
```

### 新增检查 68

```
✓ --help 列出了全部 5 个选项（--accent --json --port --strict --update）
```

只认「代码真的会解析的」那种写法：`"--x" in args` 和 `args.index("--x")` ——
不然 CSS 变量名（`--accent-fill-default` 之类）会被误抓。
（第一次扫就抓出一堆 `--accent-fill-` 之类的，得收窄。）

验证：删掉 help 里的 `--accent` 行 → `✗ --accent`

### 顺带查了重复定义

跨脚本同名函数：

```
check       api_snapshot.py / contrast.py / smoke.py    （各写各的，签名不同）
hex_to_rgb  cobalt.py / extract_core.py                 （一个是 tuple 一个是 list）
main        adapt.py / cobalt.py / gen_reference.py / smoke.py
```

`hex_to_rgb` 的重复是有意的（两个脚本各自独立可跑，零依赖）。
没动。

### 检查项数 93 → 94（五处）

---

## [2.84.0] — 2026-12-16

### 5 个函数没人调用

用 ast 扫了所有 .py 的顶层函数，函数名在整个文件里只出现一次（就是定义）的：

```
cobalt.py:262  def kebab_safe
cobalt.py:306  def theme_block
cobalt.py:316  def density_block
cobalt.py:898  def parse_css_rules
adapt.py:37    def css_var
```

（`local_overlay.load_tokens_with_local` 也命中了，但它是被 import 的 ——
扫单个文件看不出来，得看跨文件。）

这些是 `adapt.py` 还住在 `cobalt.py` 里时的遗留：`adapt.py` 自己有
`theme_block` / `density_block`（不同签名），`kebab_safe` 的 docstring 写着
「仅供诊断用」，`parse_css_rules` 是「比较两个文件实质内容」的旧工具 ——
现在没有任何地方用它。

删了：**65 行**（cobalt.py 60，adapt.py 5）。`cobalt.py test` 93 项仍全过。

### 怎么找的

```python
for node in ast.parse(src).body:
    if isinstance(node, ast.FunctionDef) and src.count(node.name) <= 1:
        print(node.name)
```

「定义处之外一次都没出现」≈ 没人调用 —— 粗糙但对本仓库够用
（没有 getattr / eval 动态调用，已确认）。

---

## [2.83.0] — 2026-12-16

### verify 的输出：35 行里 30 行是尾巴

每步打最后 6 行：

```
── 源码自检 ──────
  （空行）
  35. REFERENCE.md 索引里的每个链接都必须有对应标题
    ✓ 索引 152 个链接全部指向真实标题
  （空行）
  ──────────────────────────────
  ✓ 全部通过  (93 项)
```

五步下来 35 行 —— **结论被尾巴淹了**。

现在成功只留最后一行摘要：

```
── 源码自检 ──────────────────────────────
  ✓ 全部通过  (93 项)

── 规范检查 ──────────────────────────────
  ✓ 通过

── Node 交叉验证 ──────────────────────────────
  ✓ 全部通过  (17 项)

── 浏览器审计 ──────────────────────────────
  ✓ 浏览器审计全部通过（4 个页面）

── 浏览器审计 · 减少动效 ──────────────────────────────
  ✓ 浏览器审计全部通过（4 个页面）

────────────────────────────────────────────────────────
  5 通过 / 0 失败 / 0 跳过
```

**12 行**（原来 35 行）。

失败时才展开 —— 仍是 8 行尾巴 + `✗ 失败`：

```
  ✗ 文档里写的项数和实际不符
      README.md:345  写 92 项，实际 93 项 …
  ✗ 失败
```

（用把 README 的 93 改成 92 的方式试过，看到的是上面那个。）

### 顺带确认：preview / verify 里没有别的规模数字

只有 preview 里一个假文件列表的「1.2 KB」—— 那是演示数据。

---

## [2.82.0] — 2026-12-16

### index.html 的「组件库规模」卡片停在 192 个类

站点首页（index.html）有一张 stat 卡片：

```html
<div class="cb-lbl">组件库规模</div>
<div class="cb-val">192<span class="cb-unit">个类</span></div>
<div class="cb-delta cb-delta--flat">354 条规则 / 51 KB</div>
```

实际 **213 个类 / 441 条规则 / 67 KB**。检查 53 一直只扫 README ——
index.html 上的这三个数字没人管，一直没改。

改成 213 / 441 / 67，并把检查 53 扩展到 index.html
（`cb-val">N<span class="cb-unit">个类`、`N 条规则`、`N KB` 三个模式）。

验证：把 213 个类改回 192 → `✗ index.html 的规模数字和实际不符：192 个类`
（原本 53 只有一条 ok，现在两条 → 项数 92 → 93）

### 清掉两个残留的临时脚本

`_rew59.py`、`_secref.py` —— 之前几轮 write 出来忘了删的（被 .gitignore 忽略，
所以 git 看不见）。删掉。

---

## [2.81.0] — 2026-12-16

### 两处「多大」说错了

```
README.md:408      AI-CONTRACT「~8KB」      → 实际 10.6KB
ai-snippet.md:76   三个规范「约 70KB」      → 实际 82.3KB
```

都是一边加内容一边忘了改的说法。

### 新增检查 67

```
✓ 文档里点了文件名的「约 NKB」都与实际相符（±33%）
```

规则：同一行里点了文件名（`.md/.css/.json/.html`）的「约 NKB」，
拿文件真实大小比，±33% 以内算对。没点文件名的（「单文件版约 85 KB」）不管。

验证：ONBOARDING 的「AI-CONTRACT 约 11KB」改成 50KB →
`✗ ONBOARDING.md:112 写 50KB 实际 10.6KB`

（顺带把 README 那句「它只有 ~11KB」改成「`AI-CONTRACT.md` 只有 ~11KB」——
「它」指谁读者能懂，但检查认不出来。）

### 一个算术失误

第一次把 82.3 算成了 92 —— 30374+34174+19772=84320 而不是 94320。
改完先看了眼打印出来的「实际合计 82.3 KB」才发现。

### 检查项数 91 → 92（五处）

---

## [2.80.0] — 2026-12-16

### README 的 CI 摘要和真的 CI 不是一回事

README 里「## CI」下面那个代码块是给人看的 CI 摘要。拿 validate.yml 逐条对：

```
缺：node browser_audit.mjs --reduced-motion   （CI 一直在跑，README 没写）
错：python cobalt.py lint components.css examples/
    → 实际是 … examples/ preview.html index.html verify.html
错：行为 148 → 应该是 149（148 是 reduced-motion 那一遍的数）
```

**谁照着它复现 CI 就复现不全。**

已修：加 reduced-motion 行、lint 目标补全、行为数改 149（reduced 那行写 148）。

### 新增检查 66

```
✓ README 的 CI 块列出了 workflow 的 8 条命令
```

读 README 的 `## CI` 代码块，把 validate.yml 里每条 python/node 命令
（去掉 --version 和 python -c）拿来查 —— 必须出现在块里。

验证：删掉 README 里 --reduced-motion 那行 →
`✗ 1 条 …：node browser_audit.mjs --reduced-motion —— 照它复现 CI 会不全`

### 检查项数 90 → 91（五处）

---

## [2.79.0] — 2026-12-16

### 「见 SPEC.md §3.4」—— 那个小节还在吗

和上一轮的检查 64 同一类：文档互相引用**小节**。

```
AI-CONTRACT.md:85   SPEC.md §3.4 布局栅格、§6 层级与材质
README.md:386       见 `SPEC.md` §1.1。
README.md:441       按表格读 SPEC.md §3.4 + RECIPES.md 模板 A
CONTRIBUTING.md:91  见 `PLATFORMS.md` §3
ONBOARDING.md:184   术语符合 PATTERNS.md §3.1 的术语表
…
```

一共几十处。章节编号改过之后，这些引用会**静默地指到别处** ——
不像 404 链接，它什么也不报，只是让你读错一节。

### 新增检查 65

```
✓ 文档里引用的 § 小节都存在
```

- 扫所有 `.md`（除 CHANGELOG）
- 目标文件按同一行里最近的 `XXX.md` 判断；没写文件名 = 自引用
- 支持两种编号：`3.4` 这种数字的，和 `三、` 这种中文的
- `§6` 可以匹配 `6.1` / `6.2`（父节存在即可）

验证：把 README 的 `SPEC.md` §1.1 改成 §9.9 →

```
✗ 1 处 § 引用指向不存在的小节：README.md:386 §9.9 → SPEC.md
```

### 结果：全部有效

扫描出来 0 条无效引用 —— 这一项本来就没有坏，加个检查让它以后也不坏。

### 检查项数 89 → 90（五处）

---

## [2.78.0] — 2026-12-16

### 文档里说「由检查 46 强制」—— 谁去查 46 还在不在？

SPEC、README、CONTRIBUTING 里一共 7 处引用检查编号：

```
SPEC.md:353        由检查 46 强制 —— 每一个可聚焦控件都必须有 :focus-visible 规则
SPEC.md:417        检查 45 会验证
SPEC.md:515        检查 49 强制这份清单和 CSS 一致
README.md:55       这行数字由检查 53 校验
README.md:120      检查 33 会验证它没有过期
CONTRIBUTING:109   性能守则，检查 63 禁止
README.md:580      （例如「检查 31」）
```

检查编号是**稳定 ID**，这些引用就是给人（和 AI）按图索骥的 ——
写错一个数字，读者就找不到。

### 新增检查 64

```
✓ 文档里引用的检查编号都存在
```

扫 README / CONTRIBUTING / ONBOARDING / SPEC / COMPONENTS / PATTERNS /
AI-CONTRACT + examples/*.md 里的 `检查 N`，跟 `_section("N. ...")` 的实际集合对。

验证：把 SPEC 的「检查 46」改成「检查 999」 →

```
✗ 1 处引用了不存在的检查：SPEC.md:353 检查 999
```

### 顺带抽查了几个数字断言

- 强调色「其余 9 个值按规则派生」→ accent 系 token 10 个，减去种子正好 9 ✓
- 「5 个完整可跑的模板」→ RECIPES 的模板 A–E，5 个 ✓
- 「23 个交互控件」→ 检查 46 报的 23 个可聚焦控件 ✓

### 检查项数 88 → 89（五处）

---

## [2.77.0] — 2026-12-16

### 三个示例页的间距，量出来不一样

用 getComputedStyle 量了三页的同一批元素：

```
              dashboard  settings  monitor
h1            28px/600   28px/600  28px/600    ✓
desc          14px       14px      14px        ✓
headGap       16px       16px      16px        ✓
cardPad       12px       12px      12px        ✓
mainPad       24px       24px      24px        ✓
mainGap       20px  ←    24px      24px        ✗
```

**dashboard 的 `.content` 用的是 `--space-5`（20px），另外两页 `cb-page` 是
`--space-6`（24px）。** 肉眼几乎看不出来，只有量才有。

改成 `--space-6`。修正后三页 mainPad 24 / mainGap 24 完全一致。

### 把测量变成检查（audit_render.js 加 2 项）

```
页头容器 gap 与 --space-6 一致
页头 h1 用 cb-page-title
```

只对 `.cb-page-head` 存在的页面跑（preview 没有 → 跳过）。

```
preview      31/31      （不变）
dashboard    10→12/12
settings     13→15/15
monitor       9→11/11
```

验证：把 dashboard 的 gap 改回 --space-5 →

```
渲染：✗ 11/12
· 页头容器 gap 与 --space-6 一致: 实际 20，期望 24±0.5
```

### 又发现一个没人管的数字

README 第 34 行：

> | 怎么验 | `python cobalt.py verify` —— **82** + 17 + 31 + 149 项，全在 CI |

**82 早就该是 88 了。** 原因是「文档项数」检查的 regex 只认
`cobalt.py test … N 项` 和 `N 项检查` 两种写法，这一行都不匹配。

- 改成 88
- regex 加了第三种：`cobalt.py verify … N +` —— 验证：改回 82 → 抓到了

### 顺便清掉「两个页面」

settings 加进来后一直是 3 个示例页，但 README 里还写着「完整可跑的两个页面」
「两页都通过了」「默认会跑两个页面：preview.html 和 examples/monitor.html」。
改成三个 / 四个（四个 = preview + dashboard + settings + monitor）。

---

## [2.76.0] — 2026-12-15

### 起手页还在自己写 .page / .head / .row

第 67 轮清掉了三个示例页里手写的 `.page` / `.stack` / `.row`。
**`STARTER_HTML` 里还留着一份** —— 那是用户 `cobalt.py init` 之后照抄的模板。

```html
<style>
  .page { padding: …; max-width: …; margin: 0 auto; display: flex; … }
  .head { display: flex; align-items: center; gap: …; }
  .row  { display: flex; gap: …; flex-wrap: wrap; }
</style>
<body>
<div class="page">
  <div class="head">
```

改成库里的布局原语：

```html
<style>
  /* 页面容器/页头/横排用库里的布局原语（cb-page / cb-page-head / cb-row），
     连这几个 flex 都不用自己写。 */
</style>
<body>
<main class="cb-page">
  <header class="cb-page-head">
```

**起手页是用户照抄的模板 —— 它手写，用户也会手写。**

### 验证生成出来的页面

```
init → index.html
  h1: 1   手写类: []
  lint index.html: 0 error 0 warning
  浏览器审计: 渲染 7/7 + 行为 1/1
```

（`cobalt.py lint <目录>` 会顺带 lint `cobalt.css` 这个构建产物 ——
152 个 error 全来自 bundle 里的字面值，本来就不该 lint。`index.html` 本身 0 error。）

### 新增检查 34b

```
✓ 起手页用的是 cb-page / cb-page-head / cb-row，没有自写布局类
```

验证：把 `cb-page` 改回 `.page` 并加一条 `.page {` 规则 →

```
✗ 起手页在 <style> 里自己定义了 1 个布局类
```

### 检查项数 87 → 88（五处）

---

## [2.75.0] — 2026-12-15

### 组件库的性能现状

数了一遍 `components.css`（430 条规则）：

```
规则数                 430
含 * 的选择器            1      只有 .cb-toast-host > *（直接子元素，无代价）
含 :has()               0
含 ~ / +                0
含 :nth-                0
深度 >= 3 的选择器       43    最深的 4 层（details.cb-tree-item[open] > .cb-tree-summary .cb-tree-chevron）
transition: all         0
filter:                 0      （那 5 个是 backdrop-filter，检查 49 管）
will-change             0
```

没有一条是昂贵的写法。

### 加检查 63：性能守则

```
✓ 组件库没有 transition: all / :has() / 通配符 / filter / will-change
```

五条禁令：

| 禁止 | 为什么 |
|---|---|
| `transition: all` | 会过渡所有属性（包括布局属性） |
| `:has()` | 父选择器，样式计算里最贵的伪类 |
| 裸通配 `*` | 匹配每个元素 |
| `filter:` | 逐帧合成，库用 `backdrop-filter` 代替 |
| `will-change` | 常驻合成层，内存换速度 |

**允许 `> *`**（只匹配直接子元素）。第一版正则把 `.cb-toast-host > *` 误报了 ——
改成先去掉 `> *` 再看有没有剩下的 `*`。

验证：往 components.css 塞一条 `transition: all .2s` →
`✗ 1 处性能守则被破坏：transition: all（会过渡所有属性）`

CONTRIBUTING 的「不要做的事」表也加了这一行。

### 检查项数 86 → 87（五处）

---

## [2.74.0] — 2026-12-15

### README 说自检「约 5 秒、70% 是子进程」

实测：

```
分段耗时（秒，取前 12）
    2.11  44. cobalt-local/ 覆盖必须真的进入产物
    1.82  54. README 的目录树必须和仓库实际对得上
    1.18  37. 两个 linter 必须得出一致结论
    1.14  36. 所有 JS 文件必须能通过语法检查
    1.10  61. 所有文本文件必须是 LF 换行
    1.00  42. 所有文本文件必须是合法 UTF-8
   12.45  合计
```

**12.45 秒** —— 比 README 写的 5 秒多了一倍多。检查从 78 涨到 86，每次加一条都会涨一点。

改成不会很快又错的写法：

> 86 项跑完十几秒（数字随检查增多在涨，**别当承诺**）。大头是起子进程
> （doctor / 两个 linter / node 语法检查）和逐文件扫描（UTF-8 / 换行 / 目录树）。

**死数字要么有检查盯着，要么别写具体值** —— 这条我选了后者。

### settings.html 里有一条死 CSS

第 67 轮把 `.stack` / `.row` / `.page` 换成布局原语之后，留了 `.pair` 规则
没人用（3 个 `class="pair"` 都改成了 `cb-row cb-row--between`）。

删掉，并加检查 62：

```
✓ 示例页的手写 CSS 都在用（没有死规则）
```

验证：往 monitor.html 塞一条 `.ghost-class` →
`✗ 1 处手写 CSS 没人用：monitor.html: .ghost-class`

### SPEC 的「未实现」清单核了一遍

```
表格列分隔 | col-resize | 未实现 —— 列宽拖拽需要 JS     ✓
展开/收起不做高度过渡                                     ✓（没有 transition: height）
本库不做主题过渡动画                                      ✓（只有 hover 过渡）
```

三处都还准确，不用改。

### 检查项数 85 → 86（五处）

---

## [2.73.0] — 2026-12-15

### 检查 59 看得到 python/node，看不到 shell

上一轮说的跟因：CI 的验证逻辑有一部分写在 shell 里。

```
- name: 版本号必须与 CHANGELOG 一致    run: |  V=$(tr -d ...); if [ ... ]
- name: 文件必须是 LF 换行              run: |  git ls-files --eol | grep ...
- name: 产物必须与源同步                run: |  python extract_core.py && …
```

检查 59 只扫 `python …` / `node …` 开头的行，所以这三步在它眼里不存在。
现在重写：

```
按步骤切分 → 每个步骤名必须二选一：
  ① verify 直接跑（命令级对照）
  ② 在 _shell59 里登记「由哪几条检查覆盖」
  都不算 = 报错
```

```python
_shell59 = {
    "产物必须与源同步": "2 / 23 / 33",
    "版本号必须与 CHANGELOG 一致": "17",
    "文件必须是 LF 换行": "61",
}
```

而且会校验登记的检查编号**真的存在**（`_section("N.` 里找得到）。

```
✓ CI 的 11 个步骤都有覆盖（verify 直接跑 / test 内部检查）
```

验证：往 workflow 里塞一个未登记的 shell 步骤 →

```
✗ 1 个 CI 步骤没写清谁覆盖：假装的新步骤
```

### 那三条 shell 检查已经在 Python 里了

```
版本号  → 检查 17
LF 换行 → 检查 61（上一轮加的）
产物同步 → 检查 2 / 23 / 33
```

所以 CI 的 shell 步骤现在是**冗余的**，但保留（它们失败快、看得清）。
关键是**它们是登记过的**，而不是「只有 CI 知道」。

---

## [2.72.0] — 2026-12-15

### CI 的换行检查，本地从来不跑

CI 里有个 shell 步骤：

```bash
git ls-files --eol | grep -E '\.(css|py|json|md|mjs)$' | grep -v 'w/lf'
```

而 `cobalt.py test` 里**一个字都没有** —— 没有 CRLF、没有换行检查。
也就是说：**本地 verify 全过，CI 可能因为换行红。**

新增检查 61，直接扫文件字节：

```
✓ 全部文本文件都是 LF 换行
```

验证：写一个 CRLF 的临时文件 → `✗ 1 个文件是 CRLF 换行：_crlf_probe.md`

### doctor 加了 [9] 规范检查

```
[9] 规范检查
  ✓ 1 个文件没有 error
```

第一次跑它把父目录里**别的项目**（`oxalphafree_admin.html`）也 lint 了 ——
28 个 error 全是误报。改成只 lint 真正引了 Cobalt 的页面
（含 `components.css` / `tokens.css` / `cb-`）。

顺带修了 doctor [8] 里一句过时的话：「两个示例页都会测：preview.html、examples/monitor.html」
—— 现在是 4 个页面。

### 检查项数 84 → 85（四处）

---

## [2.71.0] — 2026-12-15

### 两个示例页没有 h1

```
preview.html          h1=1  h2=28
index.html            h1=1  h2=3
verify.html           h1=1  h2=4
examples/dashboard    h1=0  h2=0     ← 没有标题
examples/settings     h1=1  h2=3
examples/monitor      h1=0  h2=0     ← 没有标题，还用了假的
```

monitor 更糟：它用 `div.cb-card-title` 加**行内 font-size** 假装标题：

```html
<div class="cb-card-title" style="font-size: var(--font-size-title); line-height: var(--line-height-title)">服务监控</div>
```

**屏幕阅读器靠 h1 判断「这是什么页面」** —— 一个都没有等于没告诉你。

### 修

- monitor：假标题 → `<h1 class="cb-page-title">服务监控</h1>` + `<p class="cb-page-desc">…</p>`
- dashboard：内容区顶部补 `cb-page-head` + h1「概览」+ desc

实测两页：h1 字号 28px / 字重 600，desc 用次级文字色，无溢出。

### 连锁反应：检查 57 抓到了我

改完 monitor 的页头后，`cb-stack--tight` 从所有页面消失了（它原来只在那页头里用过）。
检查 57「每个类都必须至少在一个页面出现过」立刻报：

```
✗ 1 个类在没有任何页面里出现过：cb-stack--tight
```

把它用到 settings 的「标签 + 说明」组上（那组本来就是 `flex column; gap: 2px`，
正好是 `cb-stack--tight` 的定义），并删掉被它替代的 `.pair-copy` 样式。

> **改一个页面，会把另一个类的"唯一一次出现"也改掉。** 这条检查防的是这个。

### 新增检查 60

```
✓ 6 个页面每页恰好一个 h1
```

### 检查项数 83 → 84（四处）

---

## [2.70.0] — 2026-12-15

### verify 又漏了一步（这次是减少动效）

上一轮刚说「verify 少了 lint」，这轮拿 CI 的步骤列表逐条对，又发现：

```
CI:  python cobalt.py test
CI:  node test.mjs
CI:  node browser_audit.mjs
CI:  node browser_audit.mjs --reduced-motion   ← verify 没跑
CI:  python cobalt.py lint …
```

**`--reduced-motion` 那一遍 verify 没跑。** 也就是说，减少动效路径上的回归
本地 `verify` 是看不见的。

### 把 verify 的步骤改成数据

```python
VERIFY_STEPS = [
    ("源码自检", "py", ["cobalt.py", "test"]),
    ("规范检查", "py", ["cobalt.py", "lint", "components.css", …]),
    ("Node 交叉验证", "node", ["test.mjs"]),
    ("浏览器审计", "node", ["browser_audit.mjs"]),
    ("浏览器审计 · 减少动效", "node", ["browser_audit.mjs", "--reduced-motion"]),
]
```

写成数据而不是代码，是为了让检查能拿它和 CI 对照。

### 新增检查 59

```
✓ CI 的 8 条命令都被 verify 覆盖（5 步 + 3 条由 test 内部检查）
```

那 3 条（`extract_core.py` / `adapt.py web` / `cobalt.py api`）由 `test` 内部的
检查覆盖，不必重复跑 —— 列在一个显式的 `_covered59` 集合里，带注释说明是哪条检查。

验证：把 `--reduced-motion` 那步删掉 →

```
✗ 1 条 CI 命令没在 verify 里跑：browser_audit.mjs --reduced-motion
```

### 这一步的意义

**CI 的步骤列表才是「什么是必须跑的」的权威定义。**

以后加 CI 步骤时，这条检查会提醒：verify 也得跟上。

### 检查项数 82 → 83（四处）

---

## [2.69.0] — 2026-12-15

### verify 少了 lint 这一步

上一版加 `verify` 时只串了 `test` + `node test.mjs` + `browser_audit`。
**它的结论是「全过」，但 CI 还会额外跑 `lint components.css examples/ preview.html index.html verify.html`。**

于是出现了一个尴尬情况：`python cobalt.py verify` 说全过，CI 却因为 lint 红。
补上这一步，现在 4 步：

```
── 源码自检 ──     82 项
── 规范检查 ──     components.css + 3 示例页 + 3 根页面
── Node 交叉验证 ── 17 项
── 浏览器审计 ──   4 个页面
4 通过 / 0 失败 / 0 跳过
```

### README 加了「30 秒看懂」

六行表格：是什么 / 怎么用 / 有什么 / 看效果 / 怎么改 / 怎么验。

### 又一处数字漂移的隐患

那张新表里写了 `441 条规则` —— 而检查 53 只校验 `N 个类`，不校验规则数。

于是扩展检查 53：

```
✓ README 规模数字一致：2014 行 / 441 规则 / 213 类（152 + 61），全文类数无过时
```

验证：把一处「441 条规则」改成 400 → 抓到。
（第一版的失败提示写的是「实际 213 个」——它把类数当成了规则数显示。
修成「实际 213 个类 / 441 条规则」。）

### CONTRIBUTING 更新

- 「不要做的事」加一行：裸写 `subprocess.run()` 不加超时 → 用 `run_cmd()`
- §9 加一句 `python cobalt.py verify` 是省事版
- 顺手修了一个笔误「`--timing`。：」

---

## [2.68.0] — 2026-12-15

### macOS 任务跑了 15 分钟然后被取消

上一版 v2.67.0 的 CI：Windows 两个、Ubuntu 两个都在 1 分 45 秒内绿了，
**macOS 那个跑了整整 15 分钟，然后被取消**。

重跑一次 —— 8 秒通过。所以是 runner 掉了，不是代码。

但这件事暴露出两个真问题：

### 1. 18 个 `subprocess.run` 没有超时

数了一下：`cobalt.py` 里 19 个子进程调用，只有 1 个设了 timeout。
剩下的任何一个卡住，都会永远等下去 —— 在 CI 上的表现就是
「跑很久然后被取消」，什么也说明不了。

现在统一走一个包装：

```python
def run_cmd(cmd, **kw):
    kw.setdefault("timeout", 120)     # 默认 120 秒
    ...
    except subprocess.TimeoutExpired:
        return _TimeoutResult(cmd, kw["timeout"])   # returncode 124
```

实测：让子进程睡 5 秒、只给 1 秒超时 →

```
退出码=124  耗时=1.0s
stderr=子进程超时（1s）：python.exe -c import time; time.sleep(5)
```

**卡死比失败更难查** —— 所以卡死必须变成失败。

### 2. job 没有总时长上限

`validate.yml` 里没写 `timeout-minutes`，所以一个 job 卡住会等默认的几小时。
加 15 分钟：**卡死就是失败，不是「取消」。**

---

## [2.67.0] — 2026-12-15

### 两个子命令只在 `--help` 里存在

README 的命令块列了 8 个，而 `cobalt.py` 分发了 12 个：

```
build  check  lint  init  verify  test  rules  api  ref  contrast  render  doctor
                                                       └─ 原先没写进 README ─┘
```

`contrast` 和 `render` 只在 `--help` 里有 —— **有命令但没人知道 = 没有这个命令。**

README 的命令块补全 12 个。

### 新增检查 58

```
✓ 12 个子命令全部在 README 里有说明
```

验证：从 README 删掉 contrast 一行 →
`✗ 1 个子命令没写进 README：contrast`

### 关于 doctor

上一轮列过但没做：`doctor` 的输出对不上 82 条检查。看了一下 —— **doctor 本来就不是
检查清单**，它是"接入体检"（环境、文件完整性、产物同步、API 快照、覆盖层、项目引用）。

82 条检查是 CI 的职责，不是 doctor 的。跑 `python cobalt.py test` 看那些。

**让它保持现在的边界是对的。**

### 检查项数 81 → 82（四处）

---

## [2.66.0] — 2026-12-15

### 13 个布局原语，没有任何页面用过

检查里有一份白名单，理由是：

```
# 布局原语是结构性的，不适合做视觉陈列；它们由 index.html / examples 演示
LAYOUT_PRIMITIVES = { cb-page, cb-page-head, cb-row, cb-stack, cb-grid, cb-toolbar, … }
```

数了一下：`preview.html` 用了 200/213 个类，剩下的 13 个**全部**是布局原语。
再数 index.html + 三个示例页 —— **一个都没用**。

**那句话是假的：它们哪里都没被演示。**

更糟的是，三个示例页各自手写了 `.page { max-width; margin: 0 auto; gap }`、
`.stack { flex column }`、`.row { flex }` —— 和库里的原语一模一样。

### 全部改用库里的原语

| 示例页原来写的 | 改用 |
|---|---|
| `.page` | `cb-page` |
| `.page-head` / `.head` | `cb-page-head` |
| `.stat-grid` | `cb-grid`（dashboard 用 `cb-grid--wide`，settings 用 `cb-grid--narrow`） |
| `.stack` / `.fields` / `.pairs` | `cb-stack`（dashboard 用 `--loose`） |
| `.row` / `.inline` | `cb-row` |
| `.row-end` / `.foot` | `cb-row--end` |
| `.pair`（space-between） | `cb-row--between` |
| `style="margin-left: auto"` | `cb-toolbar-spacer` |

示例页的 `<style>` 因此更短了 —— **这才是"只用类名搭页面"的样子**。

### 顺带修了一条 lint 误报

改完之后 monitor.html 开始报警告：

```
! 页面未使用密度 token
```

因为它删掉手写的 `.page` 之后，页面文本里不再出现 `--density-` ——
**而 `cb-page` 内部本来就在用 `--density-page-padding`。**

规则放宽成：用了 `cb-page` / `cb-row` / `cb-stack` / `cb-grid` / `cb-toolbar`
也算密度合规（和 `table-numeric-alignment` 接受 `cb-num` 是同一个道理）。
rules.json 与 lint.mjs 两处同步改。

> 这条误报本身说明一件事：**用了组件库反而被规则判违规，规则就该改。**

### 新增检查 57

```
✓ 213 个类全部在页面里出现过（preview + 3 个示例页）
```

验证：把 dashboard 里的 `cb-toolbar-spacer` 换成不存在的类 →

```
✗ 1 个类在没有任何页面里出现过：cb-toolbar-spacer
```

### 检查项数 80 → 81（四处）

---

## [2.65.0] — 2026-12-15

### 验证要敲四条命令，加一条 `verify`

现在完整验证是这样的：

```bash
python cobalt.py test      # 80 项
node test.mjs              # 17 项
node browser_audit.mjs     # 31 + 149 项
python cobalt.py lint <路径>
```

前三条其实可以合成一条：

```bash
python cobalt.py verify
```

```
── 源码自检 ──────────────────────────────
  ✓ 全部通过  (80 项)
── Node 交叉验证 ──────────────────────────────
  ✓ 全部通过  (17 项)
── 浏览器审计 ──────────────────────────────
  ✓ 浏览器审计全部通过（4 个页面）
────────────────────────────────────────────────────────
  3 通过 / 0 失败 / 0 跳过
```

### 缺工具就跳过，但要说出来

没有 node 的环境里，后两层跳过并明说：

```
  · 跳过（没装 node；这两层需要 node 启动）
```

**跳过不算通过** —— 结尾会写 `3 通过 / 0 失败 / 2 跳过`。
这跟前面 `browser_audit.mjs` 的「没浏览器就跳过」是同一个原则：
缺环境不是错，但**不能静默算成绿**。

### 关于「检查之间有没有矛盾」

扫了一遍 56 条标题，没有发现对立断言 —— 都是互补的
（比如 31「outline: none 必须有焦点兜底」和 46「可聚焦控件必须有焦点视觉」）。

也查了有没有**空转**的检查（检查了 0 个对象、永远通过）——
输出里没有出现「0 个 / 0 处 / 0 项」这种计数。

---

## [2.64.0] — 2026-12-15

### PLATFORMS.md 上下两截在说反话

顶部那张树：

```
├─ adapters/                 ← 由 core + platform 生成目标平台产物
│    ├── web.css             Web（浏览器）
│    ├── qt.qss              Qt 样式表
│    ├── winui.xaml          WinUI 3 资源字典
│    ├── umg.json            UE5 UMG 数据表
│    ├── compose.kt          Android Compose
│    ├── swift.swift         SwiftUI
│    └── flutter.dart        Flutter
```

底部「当前状态」：

```
已实现：内核提取 + Web 适配器 + 平台声明机制
未实现：其他平台的生成器——按需再加，不预先造
```

**实际**：`platform/` 里只有 `web.json` 和 `umg.json`，`adapt.py` 里只有
`gen_web` 和 `gen_umg`。所以：

- 顶部**多了五个不存在的适配器**
- 底部**少了一个已实现的 UMG**

### 三处改动

1. 顶部树改成真实内容（web + umg），并明写「Qt / WinUI / Compose / SwiftUI /
   Flutter 还没有生成器」
2. 底部「当前状态」改成已实现/未实现两段清单，含 umg
3. §3「新平台怎么加」里写的是「在 `adapters/` 里加 `godot.mjs`」——
   **`adapters/` 目录不存在**，实际是 `adapt.py` 里加 `def gen_<name>`。
   示例路径也改成 `platform/<你的平台>.json`，避免让人以为 Godot 已经支持了。

### 新增检查 56

```
✓ platform/ 的 2 个平台都有声明 + 生成器，且都在文档里
```

三段：文档提到的 platform/*.json 必须存在；存在的必须写进文档；
每个声明必须在 adapt.py 里有 `def gen_<name>`。

验证：往文档里加一行不存在的 `platform/qt.json` →

```
✗ PLATFORMS.md 提到 1 个不存在的平台：platform/qt.json 都不存在
```

### 顺带：ai-snippet.md 是对的

它链接了 `tokens.css` + `components.css` 两个文件。不用改。

### 检查项数 79 → 80（四处）

---

## [2.63.0] — 2026-12-15

### 整篇接入指南教人只引一个文件，而那个文件里没有组件

`integrations/stacks.md` 开头：

> **核心事实：只需要一个 CSS 文件。**
> （示例就是在 HTML 里链接一个 `tokens.css` —— 就这一个文件。）

数了一下：**26 处 `tokens.css`，0 处 `components.css`，0 处 `cobalt.css`。**

而 `tokens.css` 里：**0 个 `.cb-` 类，15 条规则** —— 全是变量。
照着这篇文档做的每一个人，都会得到一个有变量、但按钮完全没样式的页面。

这是第 42 轮那次拆分留下的债：组件从 `tokens.css` 挪到 `components.css` 之后，
接入指南没跟着改。检查 21（tokens.css 不得包含类选择器）保证了拆分是对的，
但没有任何东西保证**文档也知道拆分发生了**。

### 22 行补成对，4 处措辞重写

- 所有 `<link ... tokens.css>` 都补上对应的 `components.css`（22 处）
- WordPress 的 `wp_enqueue_style` 是**跨行调用**，机械复制会拆出语法错误 —— 手工修成两个完整调用
- Rails 的 `stylesheet_link_tag "cobalt/tokens"` 没有 `.css` 后缀，没被匹配到 —— 手工补
- 「把 tokens.css 和 RECIPES.md 里的组件 CSS 复制进项目」——
  `RECIPES.md` 里**没有 CSS**，改成「把 tokens.css 和 components.css 复制进项目」
- `ONBOARDING.md` 4 处（含「tokens.css 是已生成好的完整产物」）
- `PATTERNS.md` 的层叠顺序示例补上 `@import "./components.css"`

### 新增检查 55

```
✓ 文档里没有「只引 tokens.css」的示例（都带了 components.css 或单文件包）
```

只抓「看起来像引入那一行」：`link` / `import` / `@import` /
`stylesheet_link_tag` / `wp_enqueue_style` —— 文件树和命令注释不算。
验证：删掉 ONBOARDING 里一行 components.css → `✗ 有 1 个示例只引了 tokens.css`

### 检查项数 78 → 79（四处）

---

## [2.62.0] — 2026-12-15

### dashboard 里那个搜索框，我应该用库自带的

上轮做 dashboard 时我手搓了一个搜索框：

```html
<div class="bar-search cb-textbox">
  <span class="fluent-icon">…</span>
  <input type="search" placeholder="搜索部署…">
</div>
```

它坏掉了，我以为是 `.cb-textbox` 缺 `:focus-within`，于是补了一条。

这轮写设置页时翻预览页才发现：**库里早就有 `.cb-searchbox`** ——
那个组件本来就有 `:focus-within`，就是给「图标 + 输入框」这个组合用的。

所以两件事同时成立：

```
.cb-textbox:focus-within   是对的补充（容器写法也得有焦点视觉）
.cb-searchbox              才是那页该用的组件
```

dashboard 已改用 `.cb-searchbox`。渲染审计从 11 降到 10 项 ——
`.cb-textbox` 不在那页了，对应的焦点断言被跳过（不是少了一项通过）。

> **补一个口子之前，先确认库里是不是已经有现成的。**

### 新增 examples/settings.html

表单页，把输入类组件都用上：

```
cb-textbox 五态  默认 / 聚焦 / 错误（带 cb-err）/ 禁用 / 带 cb-help
cb-combobox      区域选择
cb-numberbox     席位数
cb-taginput      标签
cb-toggle ×3     通知开关
cb-radio ×3      通知方式
cb-checkbox ×3   抄送（含禁用态）
cb-card + 危险区域
```

`<style>` 里仍然只有排版（页面容器、分节、字段列、左右对齐）。

审计 13/13 通过。

### 自己抓了一个无障碍错

写完发现我写了：

```html
<label for="region">区域</label>
<div class="cb-combobox">ap-east-1 …</div>
```

**`for` 只对可标注元素（input/select/textarea/button）有效。** 一个 div 永远
不会通过 `for` 关联到 label —— 屏幕阅读器读到这个输入控件时没有名字。

改成 `aria-labelledby`：

```html
<span class="cb-lbl" id="regionLbl">区域</span>
<div class="cb-combobox" aria-labelledby="regionLbl">…
```

`cb-numberbox` 那处同样处理，还补了 `role="group"`。

> `for` 指向不存在的 id 不会报错，也不会被 lint 抓到 ——
> 它只是**静默地什么也不做**。

### 审计现在默认测四个页面

```
preview.html             31/31  149/149
examples/dashboard.html  10/10    1/1
examples/settings.html   13/13    0/0
examples/monitor.html     9/9     1/1
```

---

## [2.61.0] — 2026-12-15

### dashboard 加了主题切换

和起手页同款的三态循环（跟随系统 → 亮色 → 暗色），10 行脚本。
示例现在可以直接当模板抄：外壳、主题、导航都齐了。

实测循环正确：

```
light=亮色 → dark=暗色 → system=跟随系统
```

### 三档密度实测

| 密度 | 命令栏高 | 溢出 | 裁切 |
|---|---|---|---|
| compact | 41 | 否 | 0 |
| default | 49 | 否 | 0 |
| spacious | 57 | 否 | 0 |

导航宽度三档都是 320 —— 因为 `--navigation-pane-width` 不随密度变，
这是刻意的（窗格宽度是布局常量，不是密度节奏）。

### 检查 54 扩到子目录

原来只要求根目录文件全覆盖。子目录的说明书（`examples/README.md`）
如果连地图上都没有，等于不存在。

```
✓ 目录树 51 个文件，无幽灵条目，根目录文件与 2 个文档子目录全覆盖
```

---

## [2.60.0] — 2026-12-15

### 示例页没有说明书

上轮加了 `dashboard.html`，但没人告诉读者它和 `monitor.html` 有什么区别、
两页的 `<style>` 里到底允许写什么。新增 `examples/README.md`：

```
│ 文件               │ 演示什么
│ dashboard.html     │ 完整应用外壳：导航窗格、命令栏、标签栏、指标卡、数据表格、键值侧栏
│ monitor.html       │ 单列页面：指标卡、提示条、服务表格
│ task-brief.md      │ 给 AI 的任务简报模板
```

判断标准写成了可执行的：**把 `<style>` 整段删掉，组件看起来应该还是对的，
只是不再分栏、不再居中。**

README 的「用起来」也从只指向 monitor.html 改成两页对照表。

### 暗色：实际切了一遍

```
切到 data-theme="dark"：
  body  rgb(32, 32, 32)
  card  rgba(255, 255, 255, 0.05)
  nav   rgba(58, 58, 58, 0.3)
```

渲染审计的对比度检查本来就在两种主题下各跑一遍，dashboard 11/11 通过 ——
所以暗色不是「看起来还行」，是**算过对比度**。

### 检查 54 补上了 examples/README.md

它只要求根目录文件全覆盖，子目录里新加的文档不在它的范围里。
这次手动加进了树 —— 如果以后子目录文档越来越多，这条检查该扩到「每个
子目录的 README 都要在树里」。

---

## [2.59.0] — 2026-12-15

### 示例页只有单列，看不出这个库能干什么

`examples/monitor.html` 只有表格 + 提示条 + 指标卡 —— 一个单列页面。
「用这个库搭出一个应用长什么样」，示例里没人示范。

新增 `examples/dashboard.html`：完整应用外壳。

```
导航窗格 cb-navview   320px，选中项、分组、分隔线
命令栏        搜索框 + 刷新 / 新建部署
标签栏 cb-tabs        3 个标签
指标卡 4 张           cb-stat
提示条 cb-infobar     带操作按钮
服务表格 cb-datagrid  5 行，含状态胶囊
侧栏          两张卡片 + cb-kv 键值表
```

`<style>` 里**只有排版**（外壳栅格、页面容器、间距），组件外观一处没写。
把它删掉，组件依然正确 —— 只是不再分栏、不再居中。

### 审计第一次跑它，抓出两个问题

```
渲染：✗ 10/11
  · 文本框 聚焦时外观有变化 — 聚焦前后样式完全相同
```

**我犯的错**：写了「`.cb-textbox` 容器包一个 `<input>`」——这是合法写法
（带前置图标时很常见），但组件库的焦点样式只写在 `:focus`，
焦点落在内部 input 上时容器永远不亮。

**审计犯的错**：它 `f.focus()` 选中的那个元素，默认它就是输入框。
对我这种 div 容器，`focus()` 是空操作 —— 样式当然不变。

两个都修：

```
components.css   .cb-textbox:focus → 加 :focus-within
audit_render.js  焦点目标不可聚焦时，找内部第一个可聚焦元素再 focus()
```

修完 11/11。

> 这个失败值钱的地方在于：**同一个检查同时暴露了库的缺口和它自己的盲区。**

### 然后 lint 拦下了我

窄屏规则里我写了：

`css
.cb-navview { width: auto; height: auto; flex-direction: row; overflow-x: auto; }
`

lint 直接报错：

`
examples/dashboard.html 1 error
  ✗ 44:5  不要重写组件库的 .cb-navview
`

**它是对的。** 我在组件库里写「不要重写组件外观」这条规则，
转头在自己的示例页里重写了。改成让外壳横向滚动，不再碰组件。

### 检查 54 又被自己坑了一次

加完 `dashboard.html`，检查 54 报「目录树列了仓库里没有的文件：dashboard.html」——
因为它用 `git ls-files`，而新文件还没 `git add`。

改成文件系统枚举，又报「漏了 3 个根目录文件」—— 那是我留下的三个 `_*.py` 临时脚本，
`.gitignore` 里早就忽略了它们，但文件还在磁盘上。

**两次都是检查把"开发时的中间状态"当成了"仓库内容"。**

### 审计现在默认测三个页面

```
preview.html        31/31  149/149
examples/dashboard  11/11    1/1
examples/monitor     9/9     1/1
```

---

## [2.58.0] — 2026-12-15

### 目录树漏了 15 个文件

README 的「目录」是新人认识这个仓库的第一张地图。核对了一下：

```
根目录跟踪 44 个文件，树里列了 36 个
实际漏了 15 个
```

漏的里面有几个是**入口级**的：

```
browser_audit.mjs   CI 里跑浏览器审计的脚本（第 48 轮加的，十轮没进树）
audit_render.js     渲染审计
audit_behavior.js   行为审计
CHANGELOG.md
CONTRIBUTING.md
ONBOARDING.md
VERSION
```

树重写成分组的：核心产物 / 文档 / 数据 / 工具链 / 浏览器审计 / 示例 / 接入 / dist。
50 个文件，`★` 标核心。

### 新增检查 54

```
✓ 目录树 50 个文件，无幽灵条目，根目录文件全覆盖
```

双向：

- 树里列了但仓库没有 → **幽灵条目**，跟着找找不到
- 根目录有但树里没列 → **地图不全**

### 这条检查自己踩了两次坑

第一版解析只按「两个以上空格」切文件名和描述，结果：

```
幽灵条目：['lint.mjs / test.mjs', 'tailwind.config.js Tailwind 预设',
          '工具链（Python，零依赖）', '核心产物', '数据' …]
```

分组标题和单空格分隔全被当成文件名。

第二版改成「只看名字列，遇到中文就停」，抓出真正的幽灵条目 —— `AGENTS.md`。
但它不在树里，它在 `AI-CONTRACT.md` 那一行的**描述**里：

```
│   ├── AI-CONTRACT.md     ★ AI 协作约束（不占用项目的 AGENTS.md）
```

**描述提到了别的文件名，于是被当成条目。** 修正后为 0。

> 三次才对。前两次都不是数据错，是我解析文本的方式错 ——
> 而这种错误如果不去验证，会让检查本身开始说谎。

### 检查项数 77 → 78（四处）

---

## [2.57.0] — 2026-12-15

### README 第一屏的规模数字，停在几个月前

README 第 42 行：

```
`components.css`：**1869 行 / 410 个规则 / 202 个类**
```

实际：

```
2010 行 / 441 个规则 / 213 个类
```

还有两处「202 个类」（仓库结构树、文档说明），和一处「单文件版约 79 KB，
gzip 后约 15 KB」—— 实际是 84.7 KB / 16.3 KB。

**这些数字没人会主动去数。** 改一次 CSS 不会有人顺手去数行数，
所以它们只会单向地越来越旧。

### 新增检查 53

```
✓ README 规模数字一致：2010 行 / 441 规则 / 213 类（152 + 61），全文类数无过时
```

两段：

1. 那一行「N 行 / M 个规则 / K 个类（B 基础 + V 变体）」五项逐一对账
2. 全文每一处「N 个类」都要等于实际类数 —— 因为同一份文件里它能出现在三处

验证：把数字改回 1869/410/202 →

```
✗ README 的规模数字和实际不符
   写的是 1869/410/202，实际是 2010/441/213（差 1869→2010, 410→441, 202→213）
```

### 为什么第 2 段是必要的

第 1 段只盯着一行。而 README 里「202 个类」出现三次，改的时候很容易漏掉一次 ——
**第一版检查漏掉的正是这种"同一事实写在多处"的情况。**

改完这个，README 里所有会变的数字（检查项数、类数、行数、规则数）现在全有检查。

### 检查项数 76 → 77（四处）

---

## [2.56.0] — 2026-12-15

### 130 KB、60 节的变更记录，却没有目录

CHANGELOG 已经不短了（加完这节是 60 条）。加一份索引：版本 / 日期 / 一句话。

```
| 2.55.0 | 2026-12-15 | 「给 html 加 150ms 颜色过渡即可」——这句话只对一半 |
| 2.54.0 | 2026-12-15 | CI 红了，而且只有一台机器红 |
| 2.53.0 | 2026-12-15 | 高对比度下，对话框还在投影 |
```

「一句话」直接取每节的第一个 `###` 标题 —— 不另写摘要，避免两处维护。

### 索引会漂，所以有检查 52

```
✓ 索引 59 条，与版本小节完全一致（含顺序）
```

验证：往索引里插一条正文不存在的 `2.99.9` →

```
✗ 索引和小节对不上：索引多 2.99.9
```

**索引和小节不一致，比没有索引更糟** —— 人会按索引去找，然后发现那节不存在。

### 顺手量了一遍体积

```
components.css   66.8 KB    gzip 12.9 KB   441 条规则 / 1906 行
tokens.css       17.5 KB    gzip  3.5 KB
dist/cobalt.css  84.7 KB    gzip 16.3 KB
仓库合计       1516.3 KB（82 个文件）
```

没有超过 200 KB 的文件，没有 node_modules，没有任何依赖。

本地那个 190 KB 的 `__pycache__/*.pyc` 确认**没有进仓库**（`.gitignore` 里早就写了
`__pycache__/` 和 `*.pyc`）。

### 检查项数 75 → 76（四处）

---

## [2.55.0] — 2026-12-15

### 「给 html 加 150ms 颜色过渡即可」——这句话只对一半

§8.1 原话。实测了一遍，往 `html` 加 `transition: background-color 300ms`，
然后切主题，看按钮和卡片：

```
按钮   rgb(0,95,184) → 25ms 时 rgb(7,103,189) → 稳定 rgb(96,205,255)   淡变
卡片   rgba(255,255,255,.7) → 25ms 时 rgba(255,255,255,.05) → 稳定      瞬切
```

**按钮淡变、卡片瞬切。**

### 为什么

CSS 变量在**计算值阶段**就被替换：变量一变，用到它的属性立刻是新值。
`html` 上的 `transition` 只管 `html` 自己的 `background-color` / `color`，
**管不到组件**。

按钮之所以淡变，是因为它本来就有 `transition: background-color`
（悬停用的那条，100ms），主题切换顺带复用了它。卡片没有悬停态，
所以没有过渡，于是瞬切。

> 也就是说：**主题切换的平滑度是"蹭"来的，不是设计出来的。**
> 蹭到的地方淡变，蹭不到的地方瞬切。

### 文档改成实测结论

§8.1 现在写着：变量不会因为 `html` 上的 transition 而过渡；整页切换是
**不均匀**的；要整页平滑只有两条路（`@property` 注册 token，或覆盖层淡出），
各自的代价也列了。

**本库不做主题过渡动画。** 瞬切是确定的，淡变是不均匀的 —— 后者看起来像 bug。

### 新增检查 51：对话框背景必须不透明

§8.3 承诺「对话框 → 实色（保证文字对比度）」。现在 `.cb-dialog` 用
`--solid-background-base` = `#F3F3F3`，确实不透明。

风险很具体：有人"顺手统一一下"把它换成 `--card-background-default`（`.7`），
对话框下面的铺底一复杂，里面的文字对比度就塌了 —— **而在纯色背景上肉眼看不出来**。

```
✓ 对话框用 --solid-background-base（#F3F3F3），不透明
```

验证：临时换成 `--card-background-default` →

```
✗ 对话框背景 --card-background-default 是半透明的（alpha 0.70）
```

### 检查项数 74 → 75（四处）

---

## [2.54.0] — 2026-12-15

### CI 红了，而且只有一台机器红

v2.53.0 的验证：Windows 3.11 ✓、Windows 3.12 ✓、Ubuntu 3.11 ✓、**Ubuntu 3.12 ✗**。

同一个提交、同一份代码，四台机器里三绿一红 —— **随机红灯**。

日志：

```
[31m✗ Chrome 20 秒内没有就绪[0m
##[error]Process completed with exit code 1.
Terminate orphan process: pid (2332) (chrome)
```

### 20 秒是给空闲机器定的

本地启动 headless Chrome 不到 1 秒。但 CI runner 同时在跑别的任务时，
冷启动一个浏览器超过 20 秒很常见。

改了三处：

```
① 启动超时 20s → 45s
② 失败时把 Chrome 的 stderr 尾巴打出来（否则只剩一句「没有就绪」）
③ 补一批启动参数：--disable-background-networking / --disable-sync /
   --disable-component-update / --disable-extensions … 少做无关的事就起得快
```

另外给导航加了 30 秒兜底：`Page.loadEventFired` 偶尔不来，
原来会无限等下去。

> **随机红灯比红灯更糟** —— 它教会人「重跑一次就好了」。
> 一旦大伙开始无视红灯，真的坏掉也看不出来。

### 为什么不加"失败自动重试一次"

想过。**没做。**

重试会把"基础设施不稳"变成"看不见"。真正该做的是让它别在 20 秒这个
人为门槛上失败 —— 而不是失败后再试一遍假装没发生。

超时从 20 秒放到 45 秒是修根因；自动重试是掩饰症状。

---

## [2.53.0] — 2026-12-15

### 高对比度下，对话框还在投影

§8.2 原话：

> `@media (prefers-contrast: more)` 下：
> - 所有描边转为 `currentColor`
> - `text-fill-secondary` / `tertiary` 提升为 `text-fill-primary`
> - **全部阴影移除，层级改用描边表达**

前两条真的实现了。第三条：

```
组件 CSS 实际在用的阴影   5 个
高对比度里被移除          4 个（card / flyout / tooltip / sticky）
漏掉                     dialog（用了 2 次）、drawer（用了 1 次）
```

**高对比度用户在对话框上看到的仍然是阴影**，而不是描边层级 ——
正是这条规则想避免的情况。而且高对比度模式服务的就是视力障碍用户，
这个漏洞落在最不该漏的地方。

补上之后 5 个全部移除。

### 第一次改错了文件

我直接改了 `tokens.css`，然后跑 build —— `tokens.css` 是**生成物**，
编辑被覆盖回去了。

真正要改的是 `adapt.py` 里的模板。检查 50 因此连报两次同样的错，
第二次我才反应过来。

> 生成物改了会被覆盖。这个仓库「单一来源」的原则是对的，
> 但它也意味着**改错地方时不会有任何提示**，只会有"改了没效果"。

### 新增检查 50

```
✓ 高对比度移除了组件在用的全部 5 个阴影
```

它不看 tokens.json 里声明了几个阴影，只看**组件真正 var() 引用了几个** ——
后者才是用户能看到的。验证：删掉 `--shadow-dialog: none` →

```
✗ 高对比度下仍有 1 个阴影没移除：--shadow-dialog
```

### §3.4 也补了一句

`--pane-min` / `--pane-max` 定义了，但**组件 CSS 里一次都没用**
（`var(--pane` 出现 0 次）。它们纯粹是给应用层布局用的数值。

文档现在明写这一点，免得有人以为哪个组件会替他把窗格宽度管好。

### 检查项数 73 → 74（四处）

---

## [2.52.0] — 2026-12-15

### 亚克力用在哪，文档说三个地方，实际五个

§6.2 原话：「用于 e3 / e5 / e7 层」。数了一遍 CSS：

```
.cb-flyout    acrylic   e3   ✓ 在范围内
.cb-calendar  acrylic   e3   ✓ 在范围内
.cb-toast     acrylic   ——   海拔表里根本没这一项
.cb-palette   acrylic   e7   ✓ 在范围内
.cb-navview   acrylic   e1   ✗ 表里 e1 明确「无亚克力」
```

两处出入：**Toast 不在海拔表里**，**导航窗格和 e1 的定义冲突**。

### 导航窗格那处不是 bug，是没写清楚

Web 上做不到真 Mica。导航窗格如果完全不透明，整页的层次感就塌了 ——
所以实现里给它加了 `backdrop-filter`，背景仍用 e1 的 `layer-fill-default`
（不是 e3 的 acrylic 背景）。

**这是本项目唯一一处偏离海拔表的地方**，现在单独写进 §6.2，并说明为什么。

顺手补了 Toast / Calendar 两行 —— 海拔表原来漏了它们。

### 新增检查 49

```
✓ 5 处 backdrop-filter 与 §6.2 清单完全一致
```

双向验：CSS 里有但表里没有 → 失败；表里有但 CSS 里没有 → 也失败。

验证：临时给 `.cb-card` 加 `backdrop-filter`（规格明确禁止）→

```
✗ 1 处用了 backdrop-filter 但没写进 §6.2：cb-card
```

### 为什么这条值得单独立项

`backdrop-filter` 是**每个元素单独开一个合成层**的东西。它出现在哪儿
直接决定滚动性能，而它的成本在代码 review 里完全看不出来 —— 一行
`backdrop-filter` 和一行 `background-color` 长得一样。

现在「用到哪」必须登记，登记的时候人要写清楚它属于哪一层。

### doctor 也补了一节

```
[8] 浏览器审计
  ✓ 找到浏览器：chrome.exe
    渲染 31 项 + 行为 149 项可以跑：node browser_audit.mjs
```

体检里现在能看到浏览器审计能不能跑，而不是只能从 README 里猜。

### 检查项数 72 → 73（四处）

---

## [2.51.0] — 2026-12-15

### 网格视图的图标是错的

顺着 §7.3 码位表核对「代码里用到的码位」：45 个码位，42 个在表里，14 个不在。

其中 12 个是表该补的（GlobalNavButton、ChromeMinimize、Light……），
2 个是 `▲` `▼` —— 那本来就是正文字体的几何字符，不该进图标表。

但核到 12 个未登记码位时，发现一个真问题：

```
E80A —— 官方名 TiltDown（倾斜箭头）
       用法：预览页「网格」视图按钮
```

**网格视图的图标一直显示的是个倾斜箭头。** 码位写错不会报错——
字体里有这个字形，就静默渲染成另一个图形。

网格该用 `E8A9`（ViewAll），而它正好在 §7.3 的「列了但没用」清单里：
这个库自己的码位表列了正确的图标，自己却没用它。

```
preview.html：1 处「网格」图标 TiltDown(E80A) → ViewAll(E8A9)
```

### 码位表补全

12 个只在代码里、表里没有的码位全部登记，名字以微软官方表为准
（抓了 learn.microsoft.com 的 Segoe Fluent Icons 列表核对）：

```
GlobalNavButton E700 · ChevronUp E70E · KeyboardClassic E765 · Light E793
Page E7C3 · ViewAll E8A9 · Message E8BD · ChromeMinimize E921
ChromeMaximize E922 · ChromeClose E8BB · Diagnostic E9D9 · ReportDocument E9F9
```

§7.3 同时注明边界：**这张表只管图标字体的 PUA 码位（U+E000–U+F8FF）**，
`▲` `▼` 是正文字体的几何字符，不往里塞。

### 新增检查 48

```
✓ 代码里用的 42 个码位都在 §7.3 里登记过
```

验证：把 E8A9 临时改成未登记的 E999 →

```
✗ 有 1 个码位没登记在 §7.3
```

### 为什么这值得一条检查

码位写错的代价是**静默的**：没有报错、没有警告，用户只会看到
「这个图标怎么不对」。检查 48 把「登记时人眼确认一次名字」变成了门槛 ——
写码位的人必须看它到底叫什么。

### 检查项数 71 → 72（四处）

---

## [2.50.0] — 2026-12-15

### 用户的第一条命令是坏的

`python cobalt.py init 我的项目` —— 文档和 README 都这么写。

实际跑：

```
✗ 目标目录不存在：...\我的项目
```

`cmd_init` 里就一句：

```python
if not target.is_dir():
    print(f"✗ 目标目录不存在：{target}")
    return 1
```

**init 的用途就是建新项目。** 目标目录不存在是正常情况，不是错误 ——
旧逻辑等于要求用户先手动 `mkdir` 再 `init`。

改成自己建目录，只在「路径存在但不是目录」时报错。

### 端到端验了一遍

```
init 退出码: 0
→ 新建目录 ...
  + cobalt.css (86639 B)
  + cobalt-local/tokens.json
  + cobalt-local/rules.json
  + cobalt-local/README.md
  + index.html (6244 B)

引用的本地文件：cobalt.css ✓
二次 init：用户改动保留 ✓
```

然后把生成的站点跑起来过审计：

```
页面: http://127.0.0.1:8741/index.html
  渲染：✓ 7/7      ⚠ 跳过 23 项：页面里没有那些组件
  行为：✓ 1/1      ⚠ 跳过 13 项
```

**起手页是真能用的**，不是「生成了一堆文件，打开白页」。

### 新增检查 47

```
✓ init 能建出完整起手项目，引用都能解析，二次运行不覆盖用户文件
```

四件事一起验：目录能建、文件齐全、引用都能解析、二次运行不覆盖用户改动。

验证：把建目录那行改回旧行为 →

```
✗ init 在目标目录不存在时失败
```

### 为什么之前没发现

检查 34 已经在验「init 的起手页只能引用真实存在的类」。
但它的做法是：**从 cobalt.py 里正则抠出 `STARTER_HTML` 字符串，再比对类名** ——
从头到尾没有执行过 init。

静态检查能验「模板内容对不对」，验不了「这条命令跑不跑得起来」。

> 只读字符串的检查，覆盖不到包着字符串的那段逻辑。
> 而用户碰到的是后者。

---

## [2.49.0] — 2026-12-15

### 只测组件预览是不够的

`browser_audit.mjs` 之前只测 `preview.html`。但那是**组件全集**页面 ——
它证明每个组件单独是对的，不证明拼起来是对的。

现在默认跑两个页面：

```
页面:   .../preview.html
  渲染：✓ 31/31
  行为：✓ 149/149

页面:   .../examples/monitor.html
  渲染：✓ 9/9      ⚠ 跳过 21 项：页面里没有那些组件
  行为：✓ 1/1      ⚠ 跳过 13 项
```

monitor.html 的数字低是正常的 —— 那页只有表格和几个按钮。
**跳过多少会明确列出来**，不会假装全过。

### 重构时踩了两个自己挖的坑

把单页流程改成多页循环，替换代码块时**误删了两行**：

```
await cdp.send('Page.bringToFront');        ← 焦点
const evaluate = async (expr) => {...}      ← 求值函数
```

第一个的表现是 `✗ evaluate is not defined`，一眼就看出来。
**第二个不看输出就会漏**：渲染审计安静地从 31/31 变成 24/24，
只多一行「⚠ 跳过 1 项：焦点可见性（浏览器窗口未聚焦）」。

如果我只看到"全部通过"就收工，这个退步会一直留着。

> **「通过」和「跑全了」是两件事。**
> 跳过项必须读，尤其是在数字变好看的时候。

### 为什么两个页面都要

- `preview.html` —— 组件单独都对（31 + 149）
- `examples/monitor.html` —— 拼起来也对（9 + 1，其余跳过）

前者防「组件坏了」，后者防「组件都好但放一起就坏」。

---

## [2.48.0] — 2026-12-15

### 「每个可交互控件必须实现完整五态，缺一不可」

SPEC §4.2 原话。照着核了 23 个交互控件：

```
cb-btn          hover ✓  press ✓  focus ✓  disab ✓   ← 唯一齐全的
cb-tab          hover ✓  press ·  focus ·  disab ·
cb-list-item    hover ✓  press ·  focus ·  disab ·
cb-combobox     hover ✓  press ·  focus ·  disab ·
cb-chip         hover ✓  press ·  focus ·  disab ·
```

**23 个里只有 1 个真的五态齐全。**

### 但不是所有缺失都是漏洞

多行输入框没有「按下」态，只读标签没有「禁用」态。
为了那句「缺一不可」去硬凑五态，做出来的就是假反馈 —— 这正是前面十几轮
一直在删的东西。

所以 §4.2 改成按控件类型分级：

| 类型 | Rest | Hover | Pressed | Focus | Disabled |
|---|---|---|---|---|---|
| 按钮类 | ✓ | ✓ | ✓ | ✓ | ✓ |
| 输入类 | ✓ | ✓ | — | ✓ | ✓ |
| 行与标签类 | ✓ | ✓ | — | ✓ | 视情况 |
| 只读展示 | ✓ | — | — | — | — |

### 但焦点这一条是真缺口

`.cb-list-item` / `.cb-tab` / `.cb-combobox` / `.cb-chip` **连焦点环都没有**。

这四个都能聚焦 —— 键盘用户 Tab 到它们上面，屏幕上什么变化都没有，
根本不知道自己停在哪。而鼠标测试完全看不出来。

补上：

```css
/* 独立控件：外扩双圈 */
.cb-combobox:focus-visible, .cb-chip:focus-visible { box-shadow: var(--focus-ring); }

/* 行式控件：inset，否则外扩的环会被容器裁掉 */
.cb-list-item:focus-visible, .cb-tab:focus-visible {
  box-shadow: inset 0 0 0 2px var(--focus-stroke-outer);
}
```

浏览器实测：四个都从 `none` 变成有值，`document.activeElement` 也都对。

### 新增检查 46

```
✓ 23 个可聚焦控件都有 :focus-visible 规则
```

验证：删掉 `.cb-combobox:focus-visible` → `✗ 1 个可聚焦控件没有焦点视觉`

这条检查以后会挡住「新加一个可聚焦控件但忘了写焦点环」。

### 检查项数 69 → 70（四处）

---

## [2.47.0] — 2026-12-15

### §5.2 动效库：19 条声明，逐条对了一遍

把 CSS 里所有 `transition` / `animation` 抽出来（18 处过渡 + 7 个 keyframes），
和 SPEC 的动效表逐条比对。

```
悬停变色   100ms easy-ease       ✓ 12 处都这么写
按下反馈    50ms easy-ease       ~ 只有 2 处用 ultra-fast
对话框出现 200ms decel-mid       ✓
Drawer 滑入 300ms decel-mid      ✓
Toast 进入 200ms decel-mid       ✓
骨架屏 1.6s linear               ✓
进度条 2s linear                 ✓
ProgressRing 1.5s/圈             ✓
Flyout 出现 150ms decel-mid      ✗ 实际用 decelerate-min
遮罩淡入   150ms decel-min       ✗ 实际用 easy-ease
展开/收起  height 200ms decel-mid ✗ 根本没有这条规则
各「消失」 100–200ms accel-*     ✗ CSS 里没有退出动画
```

### 最值得说的那条：展开/收起

旧版 §5.2 写着「`height 200ms decelerate-mid`」。CSS 里从来没有这条规则。

**而且也不该有**：过渡 `height` 会让每一帧都触发 reflow，树形列表展开时
能明显掉帧。折叠现在由原生 `<details>` 完成，瞬时——这是第 41 轮刻意做的选择。

规格和性能约束在这里是冲突的，**规格该让路**。新版明写：

> 展开 / 收起不做高度过渡……需要滚动或高度动画的地方，用 `transform` 或
> `opacity`，不要动布局属性。

### 退出动画为什么也不做

对话框 / Flyout / Drawer 关闭时直接 `display: none`。纯 CSS 的退出动画必须等
过渡结束才隐藏元素——一旦过渡没触发（无动效、元素已脱离文档流），
元素就会永久留在屏幕上。

`display` 过渡 + `@starting-style` 能做到，但那是新特性，加了就得处理兼容分支。

> Toast 是唯一有退出的：它的进出由演示脚本接管，脚本里同时写了
> `transitionend` 和 600ms 兜时。

### 新增检查 45：这张表现在自我校验

每行声明使用的时长 / 曲线 token，检查会验证 components.css 里真有规则同时用它们。

```
✓ §5.2 的 15 行动效参数都能在 components.css 里找到对应声明
```

验证：把 Drawer 行的曲线改成 `--curve-accelerate-max`（没有任何规则这么配对）→

```
✗ §5.2 有 1 行声明的动效在 CSS 里找不到
   Drawer 滑入（--duration-slow + --curve-accelerate-max）
```

### 顺手改掉两处曲线不符

Flyout 与遮罩的曲线和表里对不上。**改表而不是改代码**——现有曲线是照着
WinUI 的实际观感调的，为了对上文档去动它是本末倒置。

### 检查项数 68 → 69（四处）

---

## [2.46.0] — 2026-12-15

### CI 第一次跑浏览器审计，红了 3 项

上轮把浏览器审计接进 CI。第一次跑：

```
浏览器: Chrome/158.0.8127.108
渲染：✓ 31/31
行为：✗ 145/148
```

三条全在 toast：

```
· dismiss 后透明度归零: 实际 ""，期望 "0"
· 点关闭后立即开始消失: 实际 ""，期望 "0"
· 条数没变（过渡结束后才移除）: 实际 2，期望 3
```

### 组件是对的，断言是错的

`dismiss()` 里本来就写了：

```js
if (matchMedia('(prefers-reduced-motion: reduce)').matches) { el.remove(); return; }
```

**headless Chrome 默认就把 `prefers-reduced-motion` 报成 `reduce`。**
所以组件走「直接移除」——不设 opacity、不等过渡。这三条断言假设
「一定会渐隐」，在无动效环境里必然失败。

> 这不是组件 bug，是**断言写死了某一种环境**。
> 本地 Chrome 有动效，所以一直是绿的；CI 的 headless 没有。

### 修法：把两条路径都当成正确行为

```js
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
a.dismiss();
if (reduced) {
  eq('减少动效时直接移除（不走渐变）', a.el.isConnected, false);
} else {
  eq('dismiss 后透明度归零', a.el.style.opacity, '0');
}
```

并且补了一条**两种模式下都成立**的断言：

```
最终一定从 DOM 移除（含兜时）
```

这条才是真正要守的不变量 —— 组件里那个 `setTimeout(remove, 600)` 兜时
就是为了防止元素永久留在 DOM。之前的断言只覆盖了「有动效时」，没覆盖「没动效时」。

### `--reduced-motion`：让两条路径都能主动测

```bash
node browser_audit.mjs                    # 正常动效 → 31/31 + 149/149
node browser_audit.mjs --reduced-motion   # 减少动效 → 31/31 + 148/148
```

（148 不是少了一项失败，是「过渡期间条数不变」这条在无动效时本来就不适用。）

CI 里两个都跑：

```yaml
- run: node browser_audit.mjs
- run: node browser_audit.mjs --reduced-motion
```

### 行为的条数随环境变，这是个设计问题

`total` 会因为分支不同而不同（149 或 148）。这跟前面「项数必须固定」的原则
有冲突 —— 但这里是对的：**项数是「这次实际断言了多少」，不是「应当有多少」**。
文档里写的是两者都接受的范围，而不是一个假精确的数字。

---

## [2.45.0] — 2026-12-15

### 「第 2、3 层跑不进 CI」——这句话我信了很久

README 里一直写着：

> **第 2、3 层跑不进 CI** —— 不想为此引入 Playwright 这类重依赖。
> 它们是人工 / 代理验证工具，不是自动门禁。

这轮先把可行性算了一下，而不是继续假设。

结论：**根本不需要 Playwright。**

Chrome 自带 DevTools Protocol，Node 22+ 自带 `WebSocket` 和 `fetch`。
这两样凑起来就够驱动浏览器了 —— `browser_audit.mjs` 里没有一行 npm 依赖：

```
┌ 内置一个 30 行的静态服务器（把仓库喂给浏览器）
├ 拉起 headless Chrome（--remote-debugging-port）
├ 连 CDP WebSocket
├ 内联注入两份审计脚本
└ 轮询读 window.__cobaltAudit / __cobaltBehavior，定退出码
```

实测：

```
浏览器: Chrome/143.0.7499.41
渲染：✓ 31/31
行为：✓ 148/148
```

**31/31 不是白来的**：第一次跑只有 24/24，因为 headless 窗口默认没有焦点，
焦点可见性那 7 项被跳过了。加一句 `Page.bringToFront` 之后 `document.hasFocus()`
变 true，31 项全跑。

### 接进 CI

```yaml
- name: 浏览器审计（headless Chrome，零依赖）
  if: runner.os != 'macOS'
  run: node browser_audit.mjs
```

Linux / Windows 都跑（GitHub runner 自带 Chrome）。macOS 上 Chrome 路径不稳定，
先排除 —— 宁可少跑一个平台，也不要随机红灯。

**本机没装浏览器时跳过，不算失败。** 一个「没装 Chrome 就挂」的检查，
会让人把整个工具链卸掉。

### 顺手实现了一个我写进 README 但没做的功能

改文档时我顺手写了句「`browser_audit.mjs` 也可以指向你自己的页面：
`--url <地址>`」——**但当时根本没实现这个参数**。

这正是前面几轮一直在修的东西：文档描述了不存在的东西。所以立刻补上：

```bash
node browser_audit.mjs --url http://你的页面
```

顺带把注入方式从 `<script src>` 改成**内联注入**——跨域时相对路径取不到审计文件，
内联没有这个限制。实测指向另一个端口上的服务器，31/31 + 148/148 通过。

### 为什么这件事值得做

前面 47 轮里，有两层验证永远「等我想起来才跑」：

| 层 | 谁能跑 | 什么时候跑 |
|---|---|---|
| 源码 68 项 | CI | 每次推送 |
| Node 17 项 | CI | 每次推送 |
| lint | CI | 每次推送 |
| 渲染 31 项 | ~~只有浏览器~~ | **现在也进 CI 了** |
| 行为 148 项 | ~~只有浏览器~~ | **现在也进 CI 了** |

**零依赖是实现这件事的前提**，不是巧合。

---

## [2.44.0] — 2026-12-15

### 先补上欠的账：行为审计五轮没重跑

第 41 轮之后 CSS 改了很多 —— TreeView 换成 `<details>`、新增 Expander /
Splitter / KeyValueList、Slider 加悬停放大。**浏览器审计一次都没重跑。**

重跑结果：

```
渲染：✓ 31/31
行为：✓ 148/148
```

没有退化。但这是运气好的情况 —— 没有任何机制提醒我该重跑。

> 单元测试进 CI 会自己跑；浏览器审计不会。
> **一份只在「想起来」时才跑的验证，等于没有验证。**

目前仍然没有解（CI 里没有浏览器）。这轮先把「跑一次」这个动作补上，
并记在这里：以后每次改 CSS，必须手动跑 `?audit`。

### 目录的锚点

预览页的目录之前只是 `scrollIntoView` —— 地址栏不动。
翻到第 18 节想把它发给别人，链接还是 `preview.html`。

现在：

```
点条目 → 滚动 + history.replaceState('#sec-18')
直接打开 preview.html#sec-18 → 落到浮层那一节
```

用 `replaceState` 而不是 `pushState`：翻 26 个章节不该在历史里留 26 条，
按后退键应该回到上一个页面，而不是上一个章节。

实测：

```
点击「Card 与 ListView」→ hash=#sec-5，目标顶部 = 0，面板已关闭
打开 ?#sec-18          → 落在「浮层」，顶部 = 0，scrollY = 6918
```

### 行为审计 147 → 148

新增一条：点击目录条目后地址栏锚点必须更新。
之前只查「滚到了」「面板关了」，没查「地址变了」——
而那正是「可分享」的全部意义。

---

## [2.43.0] — 2026-12-15

### 用户唯一的定制入口，从来没有端到端测过

`cobalt-local/tokens.json` 是**用户换品牌色的唯一入口**。检查 15 测的是
合并函数本身 —— 但「build 真的会读它」没人验过。

它的失效模式最阴：**改了没反应，而且不会报错**。用户改完 accent 发现没变，
只会以为是自己写错了格式。

实测（这轮先手动跑了一遍）：

```
基线  --accent-fill-default = #005FB8
覆盖  改成本地 #FF00AA → build → #FF00AA ✓
未覆盖的键保持基线值 ✓
```

### 新增检查 44：覆盖必须真的进入产物

```
✓ cobalt-local/ 覆盖经完整 build 进入产物，未覆盖的键保持基线
```

**在临时副本里跑**，不在仓库里跑 —— build 会写 tokens.css 和 dist/*，
在仓库里跑就得「快照 → 覆盖 → build → 验证 → 还原 → 再 build → 比对」，
一次检查两轮 build，还怕还原失败留下连锁失败。

拷贝 69 个文件 + 一次 build，总成本不到 0.15 秒。

第一版是在仓库里跑的，跑完 `git status` 有改动 —— 虽然是我自己的编辑，
但提醒了我：**会写文件的检查必须假设自己会失败**，失败也要把仓库还原干净。

### 顺手核对了三组配对

```
light / dark token    61 / 61，键完全一致
tokens.css :root vs dark   dark 是子集（87 个只属于 :root 的是尺寸/间距，正确）
三档密度的键          完全一致
```

### 决定不做 `--only` 的 AND

想了很久。结论：**OR 才是搜段落时想要的语义**（`--only 文档 --only 索引`），
AND 的使用场景（同时命中两个关键词的段落）很少，而且标题里带空格，
语法怎么设计都别扭。

**为一个很少用的功能发明语法，就是给界面库添乱。** 文档里写明它是 OR。

### 检查项数 67 → 68（四处）

---

## [2.42.0] — 2026-12-14

### 上轮把自检从 7.3s 压到 5.9s，这轮让它「可观测」

上轮的优化是照着 cProfile 做的。但下次再变慢，没人会记得去跑 profiler ——
所以补一个**随时能看**的开关：

```bash
python cobalt.py test --timing
```

```
分段耗时（秒，取前 12）
  1.03  37. 两个 linter（Python / Node）必须对同一份代码得出一致结论
  0.74  36. 所有 JS 文件必须能通过语法检查
  0.62  42. 所有文本文件必须是合法 UTF-8，且没有编码乱码
  0.51  10. 内核一致性与平台声明
  0.41  18. doctor 在当前仓库应无阻塞问题
  0.35  29. 必须能在更老的 Python 上解析（跨版本语法）
  …
  5.14  合计
```

实现上只是让 `_section()` 记一下时间戳 —— **不测量优化，就是猜**。

### 为什么不做成 CI 的时间上限

考虑过在 CI 里加「超过 N 秒就失败」。**没做**，因为这在这台机器和 CI 机器上
本来就不是同一个数 —— 阈值设宽了没用，设紧了就是随机红灯。

一个会随机失败的门禁，比没有门禁更糟：人们会开始忽略它。

耗时是做给人看的诊断信息，不是门禁。

### 顺带核实了上一轮合批的覆盖面

改完担心「少起了进程，是不是也少查了东西」。核对：

```
检查 25：8 段配方 js 全部检查（消息里明确报 8）
检查 36：6 个 JS 文件全部检查（3 个 CJS + 3 个 ESM）
```

**优化前后的覆盖范围一致，只是不再一段一个进程。**

### 示例页的两份审计

```
examples/monitor.html?audit
渲染：✓ 9/9
行为：✓ 1/1   （跳过 21 项：页面里没有那些组件）
```

覆盖低是正常的 —— 那个示例页只有表格和几个按钮。
**跳过多少项会明确写出来**，不会假装全过。

---

## [2.41.0] — 2026-12-14

### 自检从 3 秒涨到 7.3 秒，查了一下

67 项检查跑 7.3 秒。这个库本身只有 79 KB CSS，不该这么慢。

用 `cProfile` + 给 `subprocess.run` 打点，结论很清楚：

```
30 次子进程调用，合计 5.31 秒 —— 占全部耗时的 73%
Windows 上每起一个进程约 0.17 秒
```

真正的时间不在检查逻辑里，在**起进程**上（`cobalt.py test` 只占 2 秒）。

### 三个主要来源

**1. 配方 js 逐段起进程（8 次，1.3 秒）**

```python
for _r in _list:                      # 8 个配方各有一段 js
    subprocess.run([_node, "--check", _tmpjs])
```

改成一次：把 8 段都写成文件，用一个 node 进程跑 `vm.Script` 逐个解析。
`vm.Script` 只解析不执行，和 `--check` 等价。

**2. 仓库 js 逐文件起进程（6 次，0.95 秒）**

同样合批。但这里踩了个坑：`dist/tailwind.config.js` 扩展名是 `.js`，
内容却是 `export default` —— **`vm.Script` 按 CJS 解析直接报错**。

所以改成按**内容**分流：有顶层 `import` / `export` 的走 `--check`，
其余走 `vm.Script`。

> 第一版按扩展名分流，检查 36 立刻报「1 个 JS 文件语法错误」。
> 它报对了 —— 是我把 ESM 文件喂给了 CJS 解析器。

**3. 乱码检查每行两次编解码（2.8 万行）**

加一条 `isascii()` 快路：纯 ASCII 行不可能是编码乱码。

### 结果

```
7.30s → 5.85s（省 20%）
子进程调用 30 → 20 次
```

剩下的 20 次里，`doctor`（0.40s）、`gen_reference --check`（0.32s）、
两个 linter（0.48s）是**真的有独立进程价值**的（验证 CLI 行为本身），不再动。

### 一条原则

**检查的复杂度应该跟着「要检查的东西」走，不是跟着「检查项数」走。**

67 项检查里有 30 次进程启动，其中 14 次是同一个动作重复
（8 段配方 + 6 个 JS 文件）。合批之后，检查项数不变，成本回到与内容匹配。

---

## [2.40.0] — 2026-12-14

### 把「文档吹牛」变成一条机器检查

上轮发现四个组件文档写了代码里没有。这轮继续扫，找到 **10 个小节的声明
需要脚本才能实现**，而这个库一个字节的 JS 都不含。

问题是：这些声明**读起来完全像已经支持了**。

```
| 列宽 | 可拖拽，拖拽手柄 8px 宽，悬停 col-resize |
| 虚拟滚动 | > 100 行必须虚拟化；行高固定以便计算 |
复制按钮 右上角，悬停显示，28×28 Subtle
最多同时 3 条，超出时最早的自动出队
```

### 先补能补的

**Slider 的「悬停/拖动放大到 24px」其实纯 CSS 就能做**：
`:hover` 和 `:active` 就是悬停与按住。

```css
.cb-slider:hover .cb-thumb,
.cb-slider:active .cb-thumb { transform: translateX(-50%) scale(1.2); }
```

**用 scale 而不是改 width/height** —— 后者每帧 reflow，拖动时会明显掉帧。
浏览器实测：基准 scale 1 → 悬停 1.2 → 实宽 24px，和文档的 24 一致。

文档措辞也跟着改：「拖动」→「按住」，因为实现就是 `:active`，不是拖动跟踪。

### 剩下 6 个补不上，那就写清楚

B2 ListView 多选、B3 DataGrid（列宽拖拽 / 行选择 / 虚拟滚动 / 键盘）、
B14 Breadcrumb 折叠、B17 CodeBlock 复制、C2 Toast 队列、C7 表单校验 ——
全部需要 JS。每个小节都加了一段 `**需 JS**`，说明哪些是 CSS 给的、
哪些得应用层自己做。

### 新增检查 43

扫 COMPONENTS.md 的每一节，凡是出现这些词：

```
虚拟滚动 · 懒加载 · Ctrl · Shift · 多选 · 复制 · 剪贴板
拖拽 · 拖动 · col-resize · 自动出队 · 最多同时 · 提交时校验
```

就必须同时出现「需 JS」或「未实现」，否则报错。

```
✓ 9 个涉及 JS 行为的段落都写明了「需 JS / 未实现」
```

验证：删掉 B17 的说明 →
`B17 CodeBlock（提到 复制 但没写需 JS）` → 还原。

> 这条检查的意义不在现在，而在以后 ——
> 谁再往文档里加一句"支持拖拽"，提交就会被拦下。

### 三个机械问题，检查当场全抓了

```
✗ dist/cobalt.css 已过期
✗ 文档里有 1 个不存在的类名    COMPONENTS.md: cb-toast-in
✗ 组件参考已过期               REFERENCE.md, components.json
```

第二条是我把 `@keyframes cb-toast-in` 当类名写进了文档。
**keyframes 名不是类名，但正则看不出区别** —— 改成描述性说法。

### 检查项数 66 → 67（四处）

---

## [2.39.0] — 2026-12-14

### 四个组件，文档写了，代码里一个字节都没有

上轮修 TreeView 时发现它的交互从没实现。顺着这个线索把 42 个小节全扫了一遍 ——
凡是声明里带「拖拽 / 多选 / 动画 / 折叠」的都查对应的 CSS 规则，结果：

```
cb-textarea   ✗ 不存在
cb-expander   ✗ 不存在
cb-splitter   ✗ 不存在
cb-kv         ✗ 不存在
```

文档把它们当既有组件在描述，**CSS 里连类名都没有**。
照文档写 `<div class="cb-expander">` 的人，拿到的是一个没有任何样式的 `div`。

### 四个都补上了

**TextArea —— 不另起类名**

```html
<textarea class="cb-textbox" rows="3"></textarea>
```

只加了一条 `textarea.cb-textbox` 覆盖尺寸，**悬停 / 聚焦 / 错误 / 禁用四态全部继承**。
不新建 `.cb-textarea` 的理由很实际：那样就得把五条状态规则抄一遍，
抄完就开始漂移。

浏览器实测：高 78 · `min-height` 64 · `padding` 8 10 · `resize: vertical`。

**Expander —— 原生 `<details>`**

```html
<details class="cb-expander" open>
  <summary>标题<span class="cb-expander-chevron">&#xE70D;</span></summary>
  <div class="cb-expander-body">内容</div>
</details>
```

实测：头部 48 · 展开 86 · 折叠 50（48 + 2px 边框）· 箭头 0° ↔ 180°。

**Splitter —— 只给外观，拖动归应用**

```
可见 1px · 命中区 8px（::before 左右各扩 4px）· col-resize 光标
悬停/拖动 accent-fill-default，box-shadow 向外 1px 凑成 2px 观感
```

**宽度为什么用 box-shadow 加粗而不是改 width**：改 width 会让两侧窗格在拖动时
反复 reflow，帧率直接掉；box-shadow 只走绘制。

拖动、双击重置、方向键微调**没有做** —— 那需要 JS，而本库不含 JS。文档里明写了。

**KeyValueList**

实测：`grid-template-columns: 140px 1fr` · 行高 32 · `.cb-kv--inline` 切 inline。

### 文档改了两处口径

1. **删掉不存在的类名** —— 我在历史说明里写了一句 `class="cb-textarea"`，
   但那个类从来不存在。检查 24 立刻报错。**用不存在的类名去解释「以前不存在」，
   等于把错误又写了一遍。**
2. **明写「未实现」** —— Splitter 的拖动、KeyValueList 的复制按钮，
   以前是平铺直叙的规格，读起来像已经支持了。现在单独列一段「未实现」。

### 检查当场抓到我自己两个疏漏

```
✗ preview.html 落后于组件库（2 个组件没展示）
    cb-kv--inline、cb-splitter--active
✗ 文档里有 1 个不存在的类名
    COMPONENTS.md: cb-textarea
```

两个都是这轮新写的东西造成的，都在提交前被拦住。

### 数字

```
基础类    144 → 152
变体       59 → 61
浏览器    行为 PASS 147 · 渲染 PASS 31
检查项    66（不变）
```

---

## [2.38.0] — 2026-12-14

### TreeView 从来就没法展开

预览页的 TreeView 描述写着：

> 每级缩进 16px · **展开箭头旋转 90°** · 选中态与 ListView 一致

浏览器实测：

```
.cb-tree details      → 0 个
[aria-expanded]       → 0 个
可点击的箭头           → 0 个
```

**六个 `.cb-tree-item` 纯静态**，箭头就是个 `<span>` 里塞了个字形。
点它没有任何反应，永远不会旋转。

描述里那句话，从写下的那天起就是假的。

### 用原生 `<details>` 实现，不引入 JS

这个库**不含任何 JS**（`Cobalt` 那个对象只活在 preview.html 里，是演示用的）。
所以展开/折叠必须纯 CSS —— 而正确的答案其实是浏览器自带的：

```html
<details class="cb-tree-item" open>
  <summary class="cb-tree-summary">
    <span class="cb-tree-chevron">&#xE76C;</span>
    ...
  </summary>
  <div class="cb-tree-item cb-tree-indent-1">…</div>
</details>
```

拿到的东西：

- 点标题行展开/折叠 —— 原生行为
- Enter / Space 键盘操作 —— 原生行为
- 屏幕阅读器自动播报“已展开/已折叠” —— 原生行为
- 不用写一行 `aria-expanded`，也就不会写错

**新增一个公开类 `.cb-tree-summary`**（分支的标题行），
基础类从 143 → 144。API 快照检查立刻拦下来了，更新后才放行。

### 顺手发现：文档里 3 个数值不对，4 个功能不存在

写 `<details>` 支持时对了下表：

| 文档写的 | 实际 | 处理 |
|---|---|---|
| 缩进每级 16px | 28 / 48 → 每级 20px | **改代码**，24 / 40 |
| 箭头 16px | 12px 框 + 8px 字形 | **改代码**，16px 框 + 12px 字形 |
| 旋转 150ms | `--duration-faster` = 100ms | **改代码**，`--duration-fast` = 150ms |

| 文档写的 | 实际 |
|---|---|
| 引导线 1px | 没有对应规则 |
| 连接线 1px | 没有对应规则 |
| 多选 Ctrl / Shift | 需要 JS，本库没有 |
| 拖拽放置指示 | 需要 JS，本库没有 |

前三条**让代码符合文档**（文档写的是 WinUI 的规格，是对的）。
后四条**让文档符合现实** —— 明写「未实现」，而不是留着让人以为有。

### 自己踩的两个坑

**1. 把行高套到了容器上**

```css
.cb-tree-item, .cb-tree-summary {
  height: var(--list-item-height-dense);   /* 32px，但 details 也被套上了 */
}
```

`<details>` 是容器不是一行。固定 32px 会把整棵子树压进去 ——
子项还在 DOM 里，但被裁掉了。加一条 `details.cb-tree-item { height: auto; display: block; }` 才对。

**2. 又一次读到过渡的中间值**

测箭头旋转时得到「展开 90°、折叠也 90°」，一度以为规则没生效。真相是
`open` 刚切到 false，过渡才刚开始，`getComputedStyle` 返回的还是起始值。

**这是我前面自己记录过的坑，这轮又踩了。** 正确做法一直是：
**关掉过渡再测，不要靠等。**

```js
const kill = document.createElement('style');
kill.textContent = '.cb-tree-chevron{transition:none !important}';
```

### 行为审计 137 → 147

新增 10 项：分支是 `<details>`、标题行是 `<summary>`、可聚焦、
展开时箭头 90°、折叠时 0°、折叠后高度小于展开、折叠后正好一行 32px、
点 summary 真的展开、再点真的折叠。

浏览器实测：**行为 PASS 147 / 渲染 PASS 31**。

### 检查项数 66（不变）

---

## [2.37.0] — 2026-12-14

### 出厂的 components.css 里有一段乱码

性能审计做到一半，扫注释时看到这个：

```
1749|    甯冨眬鍘熻 Layout
1751|    椤甸潰楠ㄦ灦鐢ㄨ繖浜涳紝涓嶈鑷繁鍐欐爡鏍煎拰闂磋窛銆?
1799| /* 绾靛悜鍫嗗彔锛屾寜闂磋窛闃舵 */
1814| /* 鑷€傚簲鏍呮牸锛氬垪瀹戒笉灏忎簬 180px */
```

**UTF-8 被当成 GBK 解码了。** 整段「布局原语 Layout」的注释全毁。

### 怎么进去的

前面某一轮我用 `python -c "..."` 内联写文件。Windows 控制台把输出按 GBK 处理，
UTF-8 字节被就地改写，写回去就是乱码。

**它没让任何检查失败。** 因为乱码在注释里，CSS 语法完全合法 ——
410 条规则、65 项自检、lint 全绿、浏览器渲染完全正常。

这就是最难清的那种债：**格式化工具不报，测试不报，只有人去看才会发现。**

### 修

用 `gb18030` 反解还原了 7 行注释：

```
甯冨眬鍘熻 Layout          → 布局原语 Layout
椤甸潰楠ㄦ灦鐢ㄨ繖浜涳紝…    → 页面骨架用这些，不要自己写栅格和间距。
绾靛悜鍫嗗彔锛屾寜闂磋窛闃舵  → 纵向堆叠，按间距阶梯
妯悜鎺掑垪                   → 横向排列
鑷€傚簲鏍呮牸锛氬垪瀹戒笉灏忎簬 180px → 自适应栅格：列宽不小于 180px
灞忓箷闃昏鍣ㄤ笓鐢?          → 屏幕阅读器专用
```

其中 3 行各丢了一个字节（变成 `?`，无法逐字节还原），按上下文重写。

### 新增检查 42：不许有乱码

遍历所有文本文件，两条判据：

1. **含私有区字符（U+E000–U+F8FF）或替换符（U+FFFD）** —— 这两类字符出现在
   源码里只可能是编码事故
2. **能编回 gb18030 再按 UTF-8 解出中文** —— 反推一遍就能确认是乱码

验证：造一个乱码探针文件 → `_probe_moji.md:3 含非法字符（私有区或替换符）` → 删掉。

**第一版检查漏了 U+FFFD**，只查了私有区。探针直接证明它抓不到 ——
补上之后才通过。

### 性能审计结果

用户提了「不要让性能变垃圾」，所以这轮顺手量了一下（浏览器实测）：

```
CSS 产物        78.5 KB · gzip 14.6 KB
规则数          410 条（含 tokens 共 460 条加载）
预览页元素      1035 个
主题切换        16.23 ms/次
密度切换        21.19 ms/次
```

**关键结论：14 处 transition 全部作用在合成友好属性上。**

```
background-color  12
border-color       2
transform          1
color              1
opacity            1
```

**没有一处过渡 width / height / top / left / margin / padding。**
这是有意为之 —— 过渡布局属性会让每一帧都触发 reflow，60fps 直接崩。
换颜色和透明度只走合成层。

16–21ms 是**用户点一下按钮**的代价，不是每帧的代价。这不构成问题；
但如果哪天有人给密度切换加个「平滑过渡」，就会每秒掉几十帧。

其他指标：`backdrop-filter` 5 处（Mica/亚克力，设计如此）、
`filter` 0 处、`will-change` 0 处、通配选择器 1 处
（`.cb-toast-host > *`，作用域明确，可忽略）。

### 检查项数 65 → 66（四处）

---

## [2.36.0] — 2026-12-14

### 12 段文档示例是断掉的 HTML

`REFERENCE.md` 里的 153 段 HTML 示例是给人**复制粘贴**用的。

想法检查一下它们是不是良构 —— 结果 12 段没闭合：

```
[1]  cb-calendar     未闭合: div, div
[18] cb-card         未闭合: div, div
[31] cb-datagrid     未闭合: div, table, thead, tr
[86] cb-navview      未闭合: nav
...
```

**根因在 `gen_reference.py` 的 `tidy()`**：

```python
if len(raw) > 14:
    raw = raw[:14] + ["<!-- … -->"]
```

超过 14 行就砍掉，直接加个省略注释 —— **没有补上被砍掉的闭合标签**。

### 为什么这个 bug 特别难发现

因为**浏览器会自己兜底**。

预览页里看得完全正常：未闭合的标签由解析器自动补上，视觉上一模一样。
只有当你把这段复制到自己项目里、再往里加内容时，才会发现后面的东西全跑进上一个
`<div>` 里了。

> 这又是「看起来能用，其实不能用」。
> 而且是**看起来能用得有说服力**——因为它真的在屏幕上渲染出来了。

### 修

截断时算一下还剩哪些标签没闭合，倒序补回去：

```
<div class="cb-card">          <div class="cb-card">
  <div class="cb-card-head">     <div class="cb-card-head">
    <h3>标题</h3>                  <h3>标题</h3>
  </div>            ──→         <!-- … 中间省略 -->
  <div class="cb-card-body">     </div>
    ...                          ...
```

153 / 153 现在全部良构。

### 新增检查 41

用 Python 的 `html.parser` 逐段解析 REFERENCE.md 里的 HTML 示例，
检查标签是否闭合、嵌套是否正确。

验证：把 `tidy()` 的截断逻辑改回旧版 →

```
✗ 12 / 153 段示例不是良构 HTML
```

### 一次徒劳的往返

第一次跑这个验证时，我用 `python -c "..."` 内联写脚本，里面有三重反引号
（markdown 代码块围栏）。**PowerShell 把反引号当转义字符吃掉了**，
结果打印「代码块 0 段，有问题的 0 段」—— 看起来像"全都没问题"。

真相是**一段都没解析**。

这个坑我前面踩过一次（模板字符串被 PowerShell 展开），这轮又踩了。
教训很直白：**脚本里有反引号，就写进文件再跑，不要内联。**

### 检查项数 64 → 65（四处）

---

## [2.35.0] — 2026-12-14

### 又接上两张表：字号阶梯、时长曲线

上一轮接了颜色（80 个值）。这轮把剩下的两类「文档列表 ↔ CSS 变量」也接上：

**§2.2 字号阶梯**（16 个值）

```
Caption      12 / 16   →  --font-size-caption     12px
                            --line-height-caption  16px
Body Strong  14 / 20   →  --font-size-body-strong 14px
                            --line-height-body-strong 20px
```

名称带空格（`Body Strong`），转成 kebab 再拼变量名。

**§5.1 时长与曲线**（15 条）

```
ultra-fast      50ms                      → --duration-ultra-fast
decelerate-max  cubic-bezier(0, 0, 0, 1)  → --curve-decelerate-max
```

曲线值比较前把空格全去掉 —— `cubic-bezier(0, 0, 0, 1)` 和
`cubic-bezier(0,0,0,1)` 是同一条曲线。

### 新增检查 40：海拔表引用的 token 必须存在

§6.1 那张表写的是 **token 名字**（`shadow-card`），不是 `var(--shadow-card)`。
检查 7 只认 `var()` 写法，管不到这种。

所以单独查一遍：八级海拔里引用的每个背景 / 描边 / 阴影 token，
都必须在 tokens.css 里存在。

顺带验了表下面那句断言 —— **「阴影永远是两段式」**：
表里引用到的 5 个 shadow token，逐个拆逗号数层数，少于两段就报。

```
§6.1 八级海拔引用的 26 个 token 全部存在，5 个阴影都是两段式
```

### 一处自己造成的坑

检查 39 一开始写成「用检查 38 里算好的 `_light38`」——
但检查 39 在源码里排在 38 前面，运行时变量还不存在，直接 NameError。

改成自带一份 tokens.css 解析。**两段代码之间靠局部变量传递数据，
等于埋了一个「换个顺序就炸」的地雷，而且没有任何提示。**

### 验证

三条都试过：

| 改动 | 结果 |
|---|---|
| Caption 字号 12 → 13 | `✗ 1 处对不上` |
| normal 时长 200ms → 220ms | `✗ 1 处对不上` |
| e2 的 shadow-card → shadow-cards | `e2 阴影：tokens.css 里没有 --shadow-cards` |

### 现在的文档校验覆盖

```
COMPONENTS.md    12 个组件尺寸
SPEC §1.1–1.6    80 个颜色值
SPEC §2.2        16 个字号 / 行高
SPEC §3.1         9 个尺寸基线
SPEC §3.3        30 个密度值
SPEC §5.1        15 条时长 / 曲线
SPEC §6.1        26 个 token 引用 + 5 个阴影层数
                 ─────────────
                188 个已校验项
```

### 检查项数 62 → 64（四处）

---

## [2.34.0] — 2026-12-14

### 80 个颜色值，一个都没被校验过

`SPEC.md` 的 §1.1–1.6 是六张颜色表：强调色、文本、控件、卡片、系统色、图表色板。
**之前检查 32 只管"数字"，颜色完全没管。**

颜色写错是最难发现的一类错误：

```
文档说  #005FB8
实际是  #0078D4
```

两个蓝肉眼几乎分不出，但品牌色已经偏了。而且不会有任何报错 ——
用户看到的就是"颜色好像有点不对"。

### 新增检查 38

```
§1.1–1.6 共 80 个颜色值与 tokens.css 完全一致
```

**核对的是 `tokens.css`，不是 `tokens.json`** ——
tokens.css 是用户真正 <link> 的那个文件。中间产物对不代表交付物对。

做法上有两个细节：

**1. 变量名直取，不做驼峰转换**

`SPEC` 里写 `accent-fill-default`，`tokens.css` 里就是 `--accent-fill-default`。
如果去对 `tokens.json`，就得把 `accent-fill-default` 映射成
`accentFillColorDefault` —— 中间凭空多出 "Color" 和 "Fill" 两个词，
机械转换必然出错。**对 CSS 就没这个问题。**

**2. 颜色归一成 (r,g,b,a) 再比**

同一个颜色有四种写法：

```
#FFFFFF
rgb(255,255,255)
rgba(255,255,255,1)
rgba(255,255,255,1.0)
```

不归一就会报一堆假失败。归一后比元组，`.90` 和 `0.90` 也自然等价。

验证：把 `accent-fill-default` 的亮色改成 `#0078D4`（Windows 经典蓝）→

```
1.1 强调色 --accent-fill-default 亮色：文档 `#0078D4`，实际 #005FB8
```

### 现在的文档数值校验

```
COMPONENTS.md    12 个组件尺寸
SPEC §3.1         9 个尺寸基线
SPEC §3.3        30 个密度值
SPEC §1.1–1.6    80 个颜色值
                 ─────────────
                131 个数值
```

### 检查项数 61 → 62（四处）

---

## [2.33.0] — 2026-12-14

### lint 警告清零（15 → 0）

这轮把剩下的 5 条一条条查清楚了。结论：**没有一条是组件写错**，
全部是「规则不认识合法情况」。

| 位置 | 规则说 | 实际 |
|---|---|---|
| `.cb-tag` 24px | 高度写死 | 行内 chip，高度由内容决定，WinUI 的 Chip 同样固定 |
| `.cb-chip` 28px | 高度写死 | 同上 |
| `.cb-calendar-weekdays span` 28px | 高度写死 | 文字行，不是控件 |
| `.cb-tl-item--active::before` | 疑似单段阴影 | `0 0 0 4px` 是**环**（halo），不是投影 |
| `monitor.html` 表格 | 缺 tabular-nums | 用了 `.cb-num`，字体特性由组件库提供 |

前三条用 `/* cobalt-ignore no-hardcoded-control-height */` 标掉，并写了理由 ——
**不是删警告，是记录「这里是故意的」**。

后两条改了规则本身：

- 阴影规则认识「环」：`x=0 y=0 blur=0 spread>0` 不是投影
- 数字对齐规则接受 `.cb-num`：页面不该为了过检查把字体重抄一遍

### 然后发现 lint 有两个实现

改完 `lint.mjs`，`cobalt.py lint` 还在报那条阴影警告。

**因为 lint 有两套独立实现**：

```
cobalt.py lint   ← CI 用的是这个
lint.mjs         ← 交叉验证用的是这个
```

规则各写一份。我改了其中一个，另一个不知道。

这不是第一次有这种风险 —— `test.mjs` 存在的意义就是交叉验证 Python 实现，
但它是**另一套检查**，管不到 lint 规则本身。

### 新增检查 37：两个 linter 必须得出一致结论

拿一个探针文件（7 种违规各一条）同时喂给两个 linter，比对 JSON 里的规则 id 集合。

**还要比对"阴性"**：光比"报了哪些"抓不到"一边报一边不报" ——
而这正是这轮踩到的情况。所以额外要求两个 linter 都对 `components.css`
判为干净。

验证：把 Python 版的「环不算阴影」判断撤掉 →
`✗ 对 components.css 的结论不一致` → 还原。

> 两个实现互为镜像时，最危险的不是它们都错，
> 而是**只有一个错了**——因为另一个会证明"是对的"。

### 顺带

- `cobalt.py build` 忘了跑，检查 33 立刻报「dist/cobalt.css 已过期」，
  连带项数少 1、文档对账也跟着报错。**一个产物过期会级联出三条假失败** ——
  这正是为什么检查 33 值得存在。
- 检查项数 60 → 61（四处）

---

## [2.32.0] — 2026-12-14

### 12 个组件的高度其实不跟密度

`data-density` 切到 `compact` 时，按钮变小了、输入框变小了 ——
但这些东西没变：

```
.cb-datagrid thead th     32 / 32 / 32
.cb-bulkbar               32 / 32 / 32
.cb-nav-header            40 / 40 / 40
.cb-palette-item          40 / 40 / 40
.cb-drawer .cb-head       56 / 56 / 56
...
```

浏览器实测出来的，不是猜的。

**为什么一直没发现**：检查 28 号称「所有控件高度都走 density token」，
但它内部有个 12 个类名的白名单 —— 而 datagrid、bulkbar、drawer、palette
都是后来加的，从来没进过那个名单。

> 一个检查的名字比它的实际范围大，比没有检查更危险。

### 修

12 条全部改成 token 组合，**default 档下的渲染值完全不变**：

| 选择器 | 原来 | 现在 | default 值 |
|---|---|---|---|
| `.cb-calendar-nav` | `28px` | `calc(var(--control-height) - var(--space-1))` | 28 |
| `.cb-datagrid thead th` | `32px` | `var(--control-height)` | 32 |
| `.cb-bulkbar` | `32px` | `var(--control-height)` | 32 |
| `.cb-infobar .cb-close` | `24px` | `var(--control-height-sm)` | 24 |
| `.cb-toast .cb-close` | `24px` | `var(--control-height-sm)` | 24 |
| `.cb-drawer .cb-head` | `56px` | `calc(var(--control-height) + var(--space-6))` | 56 |
| `.cb-drawer .cb-head .cb-close` | `32px` | `var(--control-height)` | 32 |
| `.cb-nav-header` | `40px` | `var(--list-item-height)` | 40 |
| `.cb-taginput .cb-title` | `24px` | `var(--control-height-sm)` | 24 |
| `.cb-palette .cb-search` | `48px` | `calc(var(--control-height) + var(--space-4))` | 48 |
| `.cb-palette .cb-palette-item` | `40px` | `var(--list-item-height)` | 40 |
| `.cb-palette .cb-foot` | `32px` | `var(--control-height)` | 32 |

浏览器实测（compact / default / spacious）：

```
datagrid thead th   28 / 32 / 40
bulkbar             24 / 32 / 40
nav-header          28 / 40 / 48
```

### 检查 28 的白名单从 12 个扩到 22 个

并改成报出实际检查了几个类：

```
✓ 22 类控件的 height 都走 density token，没有写死
```

扩完立刻抓到一个漏网的：`.cb-step .cb-dot` 24px。查了一下 ——
那是步骤条上的圆点，装饰元素，固定尺寸是**对的**。所以把 `cb-step`
从名单里去掉了，而不是硬改成 token。

**不是所有写死的高度都错。** 装饰性的（圆点、头像、徽章、分隔线、滑块几何）
本来就该固定。检查要能区分这两种，而不是一刀切。

### 检查 32 学会了算 calc()

改完之后检查 32 立刻报错：

```
Drawer 头部高：文档 [56]，CSS [32, 24]
```

因为它把 `calc(var(--control-height) + var(--space-6))` 里的数字全抓出来
当成两个独立的值。加了个只支持「两个 px 加减」的求值器：

```python
calc(32px + 24px) → 56px
```

不支持更复杂的表达式 —— **宁可算不出来报错，也不要悄悄算错。**

### 顺手清理了一个绕过组件库的页面

`verify.html` 用的是 `class="btn"`，不是 `cb-btn` —— 它自带一套按钮和卡片样式，
是 `cb-` 前缀改名之前留下的。它只引了 `tokens.css`，没引 `components.css`。

现在改成 `cb-btn` / `cb-card`，删掉本地那套实现，并补上 `components.css`。
实测按钮高度 24/32/40 跟着密度走了。

### 预览页的目录面板也写死了高度

上一轮加目录时写了 `height: 28px`。现在改成：

```css
height: calc(var(--control-height-sm) + var(--space-1));
```

default 下还是 28px，但三档密度都会跟着变。

### CI 的 lint 范围扩到根目录三个页面

之前只 lint `components.css` 和 `examples/`。
`preview.html`（最大的那个文件）从来没被 lint 过 —— 上面那个 28px 就是这么漏的。

### 新增检查 36：所有 JS 文件必须能通过语法检查

`audit_render.js` / `audit_behavior.js` / `audit_runner.js` 是三个
「只在浏览器里跑」的文件，没有任何静态校验。一个语法错误 = 页面上静默没有审计。

现在统一跑 `node --check`（6 个文件）。验证：在 `audit_runner.js` 里多写一个
`}` → `✗ 1 个 JS 文件语法错误` → 还原。

---

## [2.31.0] — 2026-12-14

### CI 里漏了一整个测试套件

`test.mjs` 是 Python 自检的**独立实现**，17 项，用来交叉验证
「两套实现是否得出同一结论」。它一直在本地手动跑。

CI 里从来没这一步。工作流里甚至有一行注释：「无 node，会跳过 Node 版交叉验证」——
**但根本没有那个步骤**，所以永远是「跳过」状态。

> 注释描述了一个不存在的东西，比没有注释更糟。

现在加上了：

```yaml
- name: Node 版交叉验证（独立实现）
  run: |
    if ! command -v node >/dev/null 2>&1; then
      echo "::warning::这个 runner 没有 node，跳过交叉验证"
      exit 0
    fi
    node test.mjs
```

五个矩阵任务都会跑（3 平台 × 3.11 + 2 个 3.12）。

### 检查 32 扩到 51 个数值

之前管 21 个（COMPONENTS.md 的 12 个 + SPEC §3.1 的 9 个）。这版加入
**SPEC §3.3 密度表**：10 个变量 × 3 档密度 = 30 个值。

```
--control-height          24 | 32 | 40
--control-height-sm       20 | 24 | 32
--control-height-lg       32 | 40 | 48
--list-item-height        28 | 40 | 48
--navigation-item-height  28 | 36 | 44
--density-padding-x        8 | 12 | 16
--density-font-size       12 | 14 | 14
--density-page-padding    16 | 24 | 32
--density-card-padding     8 | 12 | 16
--density-gap              6 |  8 | 12
```

做法同上：从 markdown 表格里解析，和 `tokens.json` 比。变量名到 token 键的映射
是显式的（`--density-padding-x` → `paddingX`，不是机械转换）。

验证：把 spacious 的 `--density-gap` 从 12 改成 14 →
`SPEC --density-gap/spacious：文档 14，token 12` → 还原。

### 现在的文档校验覆盖面

```
COMPONENTS.md    12 个组件尺寸
SPEC §3.1         9 个尺寸基线
SPEC §3.3        30 个密度值
                 ─────────────
                 51 个数值
```

---

## [2.30.0] — 2026-12-14

### REFERENCE.md 有 2130 行，没有目录

143 个组件排在一页里。想找 `.cb-badge` 只有两条路：Ctrl+F，或者从头滚。

加了一个**分组索引**，放在最前面：

```
## 索引

**按钮** — [`cb-btn`](#cb-btn)

**输入** — [`cb-calendar`](#cb-calendar) · [`cb-calendar-day`](#cb-calendar-day) ·
  [`cb-calendar-grid`](#cb-calendar-grid) · …
```

**索引是 `gen_reference.py` 从组件清单生成的**，不是手写 ——
手写 143 条，迟早会漏。

长分组按 100 字符折行并缩进两个空格。用 4 个空格在某些 markdown 解析器里
会被当成代码块，2 个不会。

### 为什么选择加索引，而不是拆成多个文件

拆开的话你得先知道「这个类在哪个文件里」才能搜。而单文件的强项恰恰是
**Ctrl+F 一次搜全库**。加索引拿到了分组导航，同时保留了全局搜索。

### 新增检查 35：索引里的每个链接都必须有对应标题

索引是自动生成的，锚点也是。类名改了、分组挪了，锚点就可能对不上 ——
**点进去跳到文件开头，是最容易被忽略的坏链接**（它不报错，只是没反应）。

检查会取出索引里的所有 `](#slug)`，和 `### \`.cb-xxx\`` 标题集合比对。

验证：把 `#cb-btn` 改成 `#cb-btn-renamed` → `✗ 索引里 1 个链接没有对应标题` → 还原。

### 顺手修了一个潜在错位

生成索引时我写了 `b.replace('_', '')` —— 把类名里的下划线去掉再当锚点。
但 GitHub 的 slug **保留**下划线，只去掉点和反引号。

现在所有类名都是 `cb-xxx` 横线命名，这个替换是空操作，所以没出问题。
但只要将来有人写一个带下划线的类名，索引链接就会全部失效。

**没有影响的错误也是错误** —— 它只是还没遇到触发条件。

### 检查项数 58 → 59（四处），又是对账机制自己报的

---

## [2.29.0] — 2026-12-14

### `cobalt.py test --only <关键词>`

58 项检查一次跑完要 3 秒。改一个组件时，你只关心相关的几条 ——
但现在得从上往下翻 200 行输出找。

```bash
python cobalt.py test --only 文档     # 8 项
python cobalt.py test --only 32       # 1 项
python cobalt.py test --only api      # 所有标题里带 api 的段落
```

实现方式：每个段落的标题从 `print(...)` 换成 `_section(...)`，
由它决定当前段落算不算「激活」；未激活段落里的 `ok()` / `no()` 直接返回。

**注意：跳过的段落代码仍然会执行**，只是不计入结果。
目的是「看重点」，不是「跑得快」——58 项本来也不慢。

### 挖出一个隐蔽的变量遮蔽 bug

加完 `--only`，`--only 32` 却报了 **23 项**。

原因：检查 32 里有个局部函数叫 `_section(header)`（用来从 markdown 里切出某一节），
和外层新加的 `_section(title)` **同名**。Python 里后定义的那个会遮蔽先生效的 ——
于是 31、30、29…15 这些段落的 `_section("31. xxx")` 全部调到了 markdown 切片版，
传进去的标题被当成 markdown 标题去搜，搜不到就什么都不打印。

结果是：**标题消失了，但段落照样执行**。所以看上去「23 项都跑过了」，
实际上每一条都跑在了错误的激活状态下。

修法：markdown 那个改名叫 `_doc_section`。

> 第一次改名时我又改错了 —— 把所有 `_section(...)` 调用一起批量替换了，
> 包括 31~15 那些本该调外层函数的。`--only 32` 变成 0 项才发现。
> **批量替换前要先分清「哪些是定义、哪些是调用、调用的是哪一个」。**

### 顺带修了一个自己造成的副作用

`--only` 模式下列表是残缺的，但「文档项数对账」还在拿它和文档里的 58 比 ——
每次 `--only` 都报「写 58 项，实际 26 项」。

现在 `--only` 模式跳过对账。**局部运行不能用来验证全局数字。**

---

## [2.28.0] — 2026-12-14

### `?audit` 之前只属于 preview.html

那个 runner 是内联在 `preview.html` 里的一段脚本，别的页面用不了。
`examples/monitor.html` 想加自检就得复制一遍那 40 行。

现在抽成独立文件 `audit_runner.js`，任何页面加一行就有：

```html
<script src="audit_runner.js" defer></script>
```

```bash
你的页面.html?audit
```

runner 用 `document.currentScript.src` 推出**自己所在的目录**，再从那里加载
`audit_render.js` 和 `audit_behavior.js` —— 所以它放在哪个目录都能用，
示例页、你自己的项目页都行。

### 加在 monitor.html 上实测

```
examples/monitor.html?audit

✓ 全部通过
渲染：✓ 9/9
  ⚠ 跳过 21 项：.cb-btn--sm、.cb-btn--lg、.cb-textbox…
行为：✓ 1/1
```

`preview.html?audit` 仍然是 31 + 137，没退化。

### 顺手修的两个细节

**1. 等待上限从 15 秒提到 60 秒**

后台标签页里 `setTimeout` 被节流到 1 秒，判题脚本又要跑十几秒。
原来的 15 秒轮询窗口太紧，在慢机器上会误报「脚本没有返回结果」。

**2. 面板加了 `max-height: 60vh` + 滚动**

跳过项多的时候（monitor 跳了 21 项），面板会长到占满半个屏幕。

---

## [2.27.0] — 2026-12-14

### `audit_render.js` 也做了可移植化

上一版把 `audit_behavior.js` 改成「没有这个组件就跳过」，这版轮到 `audit_render.js`。

它的问题和上一版一样，但更隐蔽：**大部分断言不会抛异常，只会静默报假失败**。

```js
const segH = px(cs('.cb-segmented button', 'height'));    // null → NaN
checkTrue('分段控件 sm 更矮', segSmH < segH, ...);         // NaN < NaN → false → 报失败
```

页面里没有分段控件，它不会崩，只会告诉你「分段控件 sm 更矮：NaN vs NaN」。

这比崩溃更糟 —— **崩溃你知道要修，假失败只会让你以为组件坏了。**

### 统一成三条规则

| 情况 | 结果 |
|---|---|
| 页面里没有 | 跳过（计入 `skips`） |
| 有但不符合规范 | 失败 |
| 有且正确 | 通过 |

实测：

```
preview.html           PASS 31   （无跳过）
examples/monitor.html  PASS 9    （跳过 .cb-btn--sm / .cb-textbox / 日历 / 分段控件…）
```

### 两个自己踩的坑

**1. 用了没定义的函数**

改成 `skip(...)` 之后忘了声明 `skip()` —— 页面里只有 `skips` 数组。
`ReferenceError` 被顶层 `.catch` 抓住，报成「审计中断：skip is not defined」。

**这正是上一版加顶层兜底的意义**：如果没加，这个错误会让审计永远挂着，
和下划线那个「等了 16 秒」一模一样。

**2. PowerShell 吃掉了模板字符串**

用 `pwsh` 的 here-string 写一段 JS 模板字符串时，`${...}` 被当成 PowerShell
变量展开，写进文件的是 `const msg = 审计中断：;` —— 语法错误，`node --check` 当场报。

改成用 Python 脚本改文件就好了。**这条没什么技术含量，但浪费了一次往返。**

### 现在的状态

```
audit_render.js    可移植（缺组件跳过）
audit_behavior.js  可移植（上一版已做）
```

两个都可以指向你自己的页面。跳过多少项会明确写出来，
不会假装「全过」也不会假装「有 bug」。

---

## [2.26.0] — 2026-12-14

### 审计只能在 preview.html 上跑

`audit_behavior.js` 里每个小节都硬依赖 preview.html 的具体结构。
拿到别的页面上跑会直接对 `null` 调方法，**整轮审计静默崩掉** ——
`window.__cobaltBehavior` 永远不出现，调用方一直等。

我第一次拿它去跑 `examples/monitor.html`，等了 16 秒没有任何结果。

### 改成：没有这个组件就跳过

「页面里没有」和「页面里有但做错了」是两件事，之前混在一起。

现在统一成三种结果：

| 情况 | 结果 |
|---|---|
| 页面里没有这个组件 | **跳过**（计入 `skips`，不算失败） |
| 有但不符合规范 | **失败** |
| 有且正确 | 通过 |

`examples/monitor.html` 上实测：

```
PASS 1
（跳过 12 项：页面里没有 拖放区、确认对话框、批量操作条、
  拖拽演示列表、分段控件、模态对话框与抽屉、Toast…）
```

只跑它真有的组件，不崩、不误报。preview.html 上仍然是 **PASS 137**，没退化。

### 三个只有真跑才发现的 bug

**1. 对 `null` 调 `.click()`**

表格那节假设有 `th[data-col="5"]`。别的页面有 `.cb-datagrid` 但列结构不同时，
`thBtn` 是 `null`，`thBtn.click()` 抛异常 —— 整个审计崩掉。加了结构判断。

**2. `getComputedStyle(null)`**

对话框那节在循环外面直接读 `document.getElementById('dlgScrim').display`。
页面里没有对话框就抛。给整节加了入口守卫。

**3. 把「不存在」当成「不合格」**

分段控件那条是 `if (!g || g.getAttribute('role') !== 'tablist') bad(...)`。
页面里没有 `#segKbd` 也报失败。拆成两个分支。

### 加了顶层兜底

即使将来某节又漏了守卫，也不会再静默挂起：

```js
})().catch((err) => {
  window.__cobaltBehavior = { ..., summary: `审计中断：${err.message}` };
});
```

**崩了也要留下证据**，而不是让调用方一直等一个永远不来的 Promise。

### 这意味着什么

`audit_behavior.js` 现在可以拿去测任何用了 Cobalt 的页面 ——
它会跑这个页面里存在的组件，跳过不存在的，并明确告诉你有多少项被跳过。

---

## [2.25.0] — 2026-12-14

### `init` 有个死胡同：装完就没法升级

上一版的 `init` 只创建、不覆盖。这条规则本身是对的 ——
你改过的 `cobalt-local/tokens.json` 和 `index.html` 不该被冲掉。

但副作用是：**`cobalt.css` 也永远不会被更新**。装完之后再跑 `init`，
五个文件全部「跳过」，用户没法升级设计系统。

新增 `--update`：

```bash
python cobalt.py init 你的项目目录 --update
```

只刷新 `cobalt.css`，`cobalt-local/` 和 `index.html` 一动不动。
实测：先把 `cobalt-local/tokens.json` 改成 `#FF0000`、把 `index.html` 换成
用户自己的页面，再跑 `--update` —— 两个文件原样保留，只有 CSS 被刷新。

### 检查 32 扩到 21 个数值，并开始管 `SPEC.md`

之前只覆盖 `COMPONENTS.md` 的 12 项。现在加入 `SPEC.md` §3.1 尺寸基线的 9 项：

| 项目 | 对应 token |
|---|---|
| 控件高度 | `density.default.controlHeight` / `Sm` / `Lg` |
| 列表项高度 | `density.default.listItemHeight` |
| NavigationView 项高 | `density.default.navigationItemHeight` |
| NavigationView 展开宽度 | `size.navigationPaneWidth` |
| NavigationView 收起宽度 | `size.navigationPaneCompact` |
| 圆角 · 控件 | `corner.control` |
| 圆角 · 浮层 | `corner.overlay` |
| 描边宽度 | `size.strokeThickness` |
| 焦点外圈 / 内圈 | `size.focusOuterThickness` / `InnerThickness` |

做法是从 `SPEC.md` 的 markdown 表格里**解析出行和数字**，再和 `tokens.json` 比。
不是两边各写一份常量。

验证：把「NavigationView 项高」从 36 改成 40 →
`SPEC NavigationView 项高：文档 [40]，token [36]` → 还原。

### 检查标题改准了

原来叫「COMPONENTS.md 里的数值必须和 components.css 一致」，
现在管两份文档，改成「文档里的数值必须和实现一致（COMPONENTS.md + SPEC.md）」。

> 检查的名字也是文档。名字不准，读的人就会以为它只管一件事。

---

## [2.24.0] — 2026-12-14

### 一条命令装进一个项目

之前「安装」章节写了四种方式：submodule、复制仓库、两个 CSS、单文件包。
四种都需要你先想清楚要哪种，然后手动做。

现在：

```bash
python cobalt.py init 你的项目目录
```

它只做三件事，**不碰 git、不装依赖、不假设你用哪个框架**：

```
你的项目/
├── cobalt.css              单文件包
├── cobalt-local/           本地覆盖模板
│   ├── tokens.json
│   ├── rules.json
│   └── README.md
└── index.html              起手页
```

**只创建不覆盖。** 已存在的文件会明确报「已存在，跳过」——
第二次跑同一个目录，五个文件全部跳过，不会把你改过的 `index.html` 冲掉。

### 起手页是真的能用的

不是截图，不是静态样式。浏览器实测：

```
按钮      32px 高 · rgb(0,95,184)
卡片      1 个
表格      3 行 · 4 个状态标签
对话格    打开 → 焦点进入 → Esc 关闭 → 焦点回到按钮
Toast     点一下出现 1 条
排序      点表头 → descending，行顺序改变
主题      点击循环 跟随系统 → light → dark，背景 rgb(243,243,243) → rgb(32,32,32)
```

一个用户拿到这个页面，能立刻看到「按钮长什么样、对话框怎么用、表格怎么排」。

### 新增检查 34：起手页只能引用真实存在的类

起手页是用户第一次接触这个库时看到的东西。它引用了不存在的类，
用户会以为**「这库坏了」**—— 实际上是模板过期了。

检查从 `cobalt.py` 源码里把 `STARTER_HTML` 抽出来，提取所有 `cb-` 类名，
和 `components.css` 比对。验证：把 `cb-btn--accent` 改成 `cb-btn--accentt`
（多一个 t）→ 检查转红 → 还原。

### 文档

- README「快速开始」把 `init` 放在第一位，并画出目录结构
- README「安装」保留原来的四种方式（适合不同场景）
- 检查项数 57 → 58（四处），**又是对账机制自己发现的**

---

## [2.23.0] — 2026-12-14

### 预览页有 27 个章节，却没有目录

`preview.html` 是一个连续的长页面。想看 DataGrid 得滚动大约 4000 像素 ——
或者先在 `REFERENCE.md` 里搜到名字，再回来找。

左侧那个 `cb-navview` 看起来像目录，其实是**示例应用的假导航**
（概览 / 部署 / 日志 / 成员…），点它没有任何反应，也不指向任何章节。
它是 NavView 组件的展示，不是导航。

### 加了一个真目录

标题栏新增「目录」按钮，点开是一个 27 项的列表。

**条目是从页面里的 `<h2>` 自动生成的**，不是手写的 ——
写了 27 条就得维护 27 条，加一节忘改一次。

点击条目会 `scrollIntoView` 到对应章节并关闭面板；Esc 关闭；点外部关闭；
关闭后焦点回到按钮。

### 顺手确认了一件做不到的事

这一轮本来想补「跨浏览器验证」—— 欠了六轮了。查了一下这台机器：

```
Edge    C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
Chrome  C:\Program Files\Google\Chrome\Application\chrome.exe
```

**只有 Chromium 内核的两个**。没有 Firefox，没有 Safari。
用 Edge 跑一遍 Chrome 跑过的东西，验证不了任何新东西。

所以：**跨浏览器验证仍然没有做**，`backdrop-filter`、`::selection`、
`scrollbar` 在 Gecko / WebKit 上的表现依然未知。

写在这里，而不是假装做过了。

### 行为审计 126 → 137 项

新增 11 项目录检查：条目数等于章节数、开合、`aria-expanded`、
焦点落在第一条、Esc 关闭且焦点返回、点击条目真的滚动、
目标章节对齐到视口顶部。

浏览器实测：**行为 PASS 137 / 渲染 PASS 31**。

---

## [2.22.0] — 2026-12-14

### 新增单文件包 `dist/cobalt.css`

一直说「零工具链，两个 `<link>`」。两个其实也不麻烦，但有些场景确实要一个文件：
CDN 直接引用、塞进 `<style>`、给别人发一个附件、不方便管理多文件的构建系统。

现在 `python cobalt.py build` 会同时产出 `dist/cobalt.css`：

```
tokens.css（变量 + 元素级重置）
components.css（组件）
       ↓ 按顺序拼接
dist/cobalt.css   78.5 KB
```

顺序不能反 —— `components.css` 里全是 `var(--token)`，变量必须先定义。

**gzip 后 14.6 KB**，服务器开 gzip 就行，不需要预压缩。

### 为什么不做压缩版

自己写 CSS 压缩器要处理字符串里的空格、选择器的后代组合符、`calc()` 里的运算符。
弄错一个边角就是「本地好的、线上坏」。而 gzip 已经把 78.5 KB 压到 14.6 KB ——
收益远大于风险。所以只拼合，不压缩，并且把理由写在 `gen_bundle()` 的注释里。

### 新增检查 33：单文件包不能过期

它是最容易悄悄过期的产物：改了 `components.css` 但忘了 build，
用单文件的人拿到的是旧样式，**而且完全没有报错**。

检查会重新生成一遍再逐行比对，不一致就报「第 N 行起不一致」。

验证：篡改 `dist/cobalt.css` 里的一个变量值 → 检查转红 → 还原。

### 顺便验证了它真的能用

建了一个只引用 `dist/cobalt.css` 的页面（不引 tokens.css、不引 components.css），
浏览器实测：

```
强调按钮  32px 高 · rgb(0,95,184) · 4px 圆角
普通按钮  32px 高 · rgb(0,95,184) · 4px 圆角
输入框    32px 高
变量      --accent-fill-default 已解析
暗色      data-theme="dark" 生效，页面背景 rgb(32,32,32)
```

### 文档

- README「安装」章节加「单文件版 / 分文件版」两种用法
- README 目录树补上 `dist/` 里到底有哪些东西
- 检查项数 56 → 57（两处），这次是**对账机制自己发现的** ——
  加完检查 33 立刻报「CONTRIBUTING.md 写 56 项，实际 57 项」

> 上一版加的对账机制，这一版第一次自己抓到了自己造成的漂移。
> 这就是它存在的意义。

组件库现在 **1869 行 / 410 条规则 / 202 个类**，
单文件包 **78.5 KB**。

---

## [2.21.0] — 2026-12-14

### 上一版只抽查了 5 个数值，这版覆盖 12 个

`COMPONENTS.md` 里能解析成数字的声明远不止 5 条。扩展后覆盖：

| 组件 | 检查项 |
|---|---|
| Toast | 宽、内边距 |
| Drawer | 宽、头部高 |
| ContentDialog | 最大宽、内边距 |
| Tooltip | 最大宽、内边距 |
| DataGrid | 表头高 |
| Popover | 最小宽、最大宽 |
| Segmented | 圆角 |

### 关键改进：现在能解析 token

之前只能比对写死的像素值。但组件库大量使用 `var(--space-6)`、`var(--corner-overlay)`
这类 token —— 文档写「内边距 24」，CSS 写 `var(--space-6)`，字面上永远对不上。

现在检查会先把 token 换成 `tokens.css` 里的实际值再比。
所以「把 Dialog 的内边距从 `--space-6` 改成 `--space-4`」这种改动也能被抓到：

```
Dialog 内边距：文档 [24]，CSS [16]
```

### 写这个检查时，检查本身错了三次

三次都是「看起来在跑，其实没查到」—— 和前几轮的组件 bug 是同一类：

1. **token 名字带了 `--`**：`var(--space-6)` 捕获到的是 `--space-6`，
   而查表函数按 `space-6` 拼接，拼成 `----space-6`，永远查不到 → 解析结果为空数组
2. **规则前面可能是 `}` 而不是换行**：`.cb-segmented` 紧跟上一条规则的 `}`，
   `find("\n.cb-segmented {")` 找不到
3. **切片从行首开始**：把选择器也切进去了，于是「第一个属性」前面是
   `.cb-drawer .cb-head {` 而不是 `;` 或行首，正则匹配不到 → 报「找不到 height」

**前两个是查找失败，第三个是静默漏检。** 第三个最危险：
它会让某条断言永远"通过"，因为取不到值就被当成没问题。

> 这次是靠「逐个断言都报错」发现的 —— 如果当初只加了 5 条、恰好都没踩到，
> 这个检查会一直是假绿的。

### 文档类名校验从 8 份扩到 10 份

新增 `CONTRIBUTING.md` 和 `integrations/stacks.md`。

`CONTRIBUTING.md` 里原本有个 `.cb-xxx` 占位符（示例用的假类名），
纳入校验后会被判成"不存在的类名"。改成「类名统一 `cb-` 前缀」——
既不影响表达，也不会再被误认。

---

## [2.20.1] — 2026-12-14

### CI 红了之后发现：检查项数不是常量

上一版加了「文档项数对账」，CI 立刻报：

```
README.md:229  写 56 项，实际 55 项
```

本地一直是 56 项。差别来自检查 29（跨版本语法）：本地能找到 Python 3.11
真跑一遍并计一项，CI 的 3.12 任务上找不到任何旧解释器，
走的是 `print("跳过")` —— **不计数**。

所以「56 项」这个数字在 CI 上是错的，在本地是对的。

修法：跳过也调用 `ok()`。没找到比对用的旧解释器不是失败，
但**计数必须稳定**，否则任何写死数字的文档都必然在某个环境里报错。

验证：临时把候选解释器列表清空模拟 CI，两种环境下都是 56 项。

> 「让文档数字可校验」这件事，先决条件是**被校验的数字本身是确定的**。
> 这一点我在加检查时没想到。

---

## [2.20.0] — 2026-12-14

### 这一轮只做一件事：把文档和实现对齐

用户提出「所有文档都要同步更新」。照做的时候发现，**不是漏更新了几处，
而是文档和代码已经系统性脱节了**。

`COMPONENTS.md` 是设计规格（数值 + 行为描述），不是类名索引。
它不会因为类名改名而报错，所以它安静地漂了很久。

### 找到 12 处不一致

| 组件 | 文档 | 实现 |
|---|---|---|
| Toast 宽 | 360 | 340 |
| Toast 进场 | `translateY(16px→0)` | `translateX(16px→0)` |
| Toast 退场 | `translateX(0→8px)` | `0→16px`，且没有移除兜底 |
| Drawer 宽 | 400（可 320/480/640） | 340 |
| Popover 宽 | 最大宽 400 | 固定 260 |
| Popover 箭头 | 8×8 旋转 45° | **没有实现** |
| Popover 定位 | 空间不足自动翻转 | **没有实现** |
| Tooltip 延迟 | 1000ms | **没有延迟** |
| Tooltip 进场 | `opacity + translateY(4px)` | 只有 opacity |
| Dialog 进场 | `scale(0.97→1)` | `translateY(8px) + scale(.98)` |
| Segmented 分段高 | 24（容器 28） | 28（容器 32） |
| Segmented 滑块 | transform 200ms | **没有实现** |
| DataGrid 排序箭头 | 12px | 8px |

### 怎么取舍的

**代码改文档的情况**（文档写的是更好的设计）：
Toast 宽 → 360、Drawer 宽 → 400、Popover → `min 260 / max 400 / 按内容伸缩`、
Dialog 进场 → `scale(.97)`、排序箭头 → 12px。

**文档改代码的情况**（文档写了从没实现的东西）：
Popover 的箭头和自动翻转、Segmented 的滑动指示器 —— 直接删掉。
Segmented 高度按实现写成 28/32（24 会比所有控件矮一截）。

**Tooltip 延迟**：文档要 1000ms，但那是桌面系统的保守值；
开发工具里 1 秒太长，鼠标划过一排图标会不停闪。改成 600ms 并写明理由。

**Tooltip 的 `translateY(4px)`**：没做。`transform` 已经在做水平居中，
再叠位移就要给 `--bottom` / `--right` 各写一份，不划算。文档里说明了。

### 补上缺失的 Scrim 章节

`cb-scrim` 已经存在两个版本了，但 `COMPONENTS.md` 里没有它 ——
对话框、抽屉、命令面板共用这一层，却没有任何地方记录它的规格。

新增 B19，写清了三个变体和那条硬要求：
**必须用 `[hidden]` 隐藏，不能用 opacity** —— 否则里面的按钮仍然能被 Tab 到。

### 顺手修掉一堆过期数字

| 位置 | 原值 | 实际 |
|---|---|---|
| `AI-CONTRACT.md` 类数 | 146 | 202 |
| `CONTRIBUTING.md` 检查数 | 36 | 56 |
| `README.md` 目录树里的类数 | 153 | 202 |
| `README.md` 自检项数（两处） | 41 / 55 | 56 |
| `README.md` 组件数 | 约 60 个组件 | 约 200 个类 |
| `examples/task-brief.md` AI-CONTRACT 大小 | 约 8KB | 约 11KB |

这个数字历史上被改过 **37 → 40 → 41 → 36 → 55 → 56**，每次都是人手更新漏了。

### 两个新检查，防止再次漂移

**检查 32**：`COMPONENTS.md` 里的数值必须和 `components.css` 一致。
抽查 5 个最常被引用的（Toast 宽、Drawer 宽、Dialog 最大宽、Tooltip 最大宽、表头高）。
做法是从文档里**解析出数字**再和 CSS 比对，不是两边各写一份常量。

**文档项数对账**（不计入检查项，跑在总结之前）：
扫描 `README.md` / `CONTRIBUTING.md` / `ONBOARDING.md` 里所有
`cobalt.py test … N 项` 和 `N 项检查`，和实际项数比对，不一致就退出码 1。

两个都用「故意改坏 → 确认变红 → 还原」验证过。

组件库现在 **1869 行 / 410 条规则 / 202 个类 / 60.7 KB**。

---

## [2.19.0] — 2026-12-14

### 命令面板的页脚在说谎

面板底部写着三行提示：

```
↑↓ 选择    ↵ 执行    Esc 关闭
```

**这三件事一件都不存在。** 输入框是 `readonly`，`aria-selected` 是写死的，
按任何键都没反应。

和上一轮的表格是同一个毛病：**界面自己承诺了键盘交互，而交互是假的**。
区别是这次承诺写在组件的脚注里，比一个三角图标更明确。

### 补全整套交互

- `Ctrl/Cmd + K` 全局唤起（监听在 `document` 上，否则焦点在输入框里按不出来）
- 打开即 `input.focus()` —— 按快捷键就是为了直接打字
- 输入即过滤，无结果时显示 `.cb-palette-empty`
- `↑↓` 在选择之间移动，`Enter` 执行并关闭，`Esc` 关闭
- `aria-selected` 跟着移动，`role="listbox"` / `role="option"` 齐全
- 关闭后焦点回到触发按钮

新增 `.cb-scrim--palette`：靠上 12vh 而不是居中。
居中的对话框适合「确认一件事」，命令面板适合「快速敲几个字」——
眼睛和手都在键盘上，面板出现在上方三分之一处最省移动。

### 两个只有真跑才会发现的坑

**1. 过滤要按「可见项」移动**

方向键如果按全部项索引移动，会落到被 `hidden` 的项上 ——
选中框看不见地跳走了，用户会以为键盘失灵。

**2. 搜索用 `data-label` 而不是 `textContent`**

`textContent` 会把快捷键文字、图标字符一起拼进来。
搜 `ctrl` 会命中一堆无关项。

### 测试抓出来的内存泄漏（第二个）

行为测试报 `Enter 产生一条 toast: 实际 0，期望 1`。

原因是 `Cobalt._toastHost` 缓存了宿主的 DOM 节点。**这个节点一旦被移除**
（页面切换、测试清理、某些框架的重渲染），后续所有 toast 都会
`appendChild` 到一个游离节点上 —— 代码不报错，toast 永远不出现。

修法：每次用之前检查 `isConnected`，没了就重建。

> 这个 bug 在正常使用中几乎不可能出现，只在「宿主被移除后继续弹 toast」
> 时暴露。它是被测试的清理逻辑逼出来的 —— 而真实应用里，路由切换
> 恰恰就是这种场景。

### 行为审计 107 → 126 项

新增 19 项：Ctrl+K 唤起、焦点进入输入框、过滤、方向键上下、无结果提示、
清空恢复、Esc 关闭与焦点返回、中文关键词匹配、Enter 执行并产生 toast。

浏览器实测：**行为 PASS 126 / 渲染 PASS 31**。

### 交互组件的账结清了

`cb-` 开头所有会响应用户操作的组件，现在都有真实行为并被行为测试覆盖：

按钮 / 输入 / 选择 / 滑块 / 日历 / 分页 / 页签 / 导航 / 树
对话框 / 抽屉 / Toast / Tooltip / Flyout / 命令面板 / 分段控件
拖放 / 拖拽排序 / 批量选择 / 表格排序

组件库现在 **1861 行 / 410 条规则 / 202 个类 / 60.3 KB**，
10 个组合配方（8 个带可执行 JS）。

---

## [2.18.0] — 2026-12-14

### 表格之前「看起来能排序」

`cb-datagrid` 的表头里有个 `<span class="cb-sort">` 图标 —— 一个朝下的三角。
它给人的暗示是「点这里能排序」。

**但它是 `<span>`：既没有点击处理，也键盘不可达，而且永远朝同一个方向。**

这种「假可排序」比完全不提示更糟 —— 用户会点，点完什么也没发生，
然后怀疑是不是卡了。

### 三处一起补

**1. 表头改成按钮**

```html
<th aria-sort="ascending" data-col="1">
  <button class="cb-sort-btn" type="button">服务<span class="cb-sort">&#xE70D;</span></button>
</th>
```

裸 `<th>` 键盘够不着；包一个 `<button>` 就同时获得 Tab、Enter、焦点环。

**2. `aria-sort` 三态**

`none` / `ascending` / `descending`。未排序时箭头压暗（可排但没排），
升序高亮为强调色，降序翻转 180°。

**3. 排序逻辑**

三个坑，都写进了配方注释：

- **必须把显示文本转成可比较的值**。字符串比较会让 `"12.40s" < "3.81s"`，
  `"1,284,930"` 也排不对。`%` 要除以 100，`s` 要去后缀，千分位要去逗号。
- **空值永远沉底**。`—`（暂无数据）在正序反序都不该顶到最上面 ——
  用户点「耗时降序」不是为了看一堆「暂无」。
- **同一时刻只能有一列有排序状态**，否则读屏软件会念出两个排序列。

### 配方：表格排序

9 个配方里第 7 个带交互代码。

### 行为审计 91 → 107 项

新增 16 项：表头是 `<button>`、键盘可达、初始顺序与 `aria-sort` 一致、
数字升序/降序、**空值双向都沉底**、只有一列有排序状态、
百分号解析、千分位解析。

浏览器实测：**行为 PASS 107 / 渲染 PASS 31**。

组件库现在 **1839 行 / 405 条规则 / 200 个类 / 59.4 KB**。

---

## [2.17.1] — 2026-12-14

### 一键审计在线上跑出了两个假失败

上线后第一时间打开 `preview.html?audit` 验证，结果是：

```
✗ 2 项失败
渲染：✗ 24/25
  焦点检查跳过：浏览器窗口没有焦点
行为：脚本没有返回结果
```

**两个都不是组件的问题，是 runner 的 bug。**

**1. `script.onload` 不等于「跑完」**

`audit_*.js` 里是一个 async IIFE。`onload` 只代表文件加载完，
结果要等 IIFE 自己跑完才挂到 `window.__cobaltAudit` 上。
原来的代码在 `onload` 后立刻读，读到 `undefined`。

改成轮询等待（最多 15 秒），拿到结果再渲染。

**2. 窗口未聚焦被算成失败**

`:focus` 样式在 `document.hasFocus() === false` 时根本不生效 ——
这是环境问题，不是代码问题。原来记进 `fails`，导致每次冷启动都一片红。

改成独立的 `skips`，面板上用 `⚠ 跳过` 显示，不计入失败，但**明确告诉你为什么少了几项**。

现在的输出：

```
✓ 全部通过
渲染：✓ 31/31
行为：✓ 91/91
```

未聚焦时：

```
✓ 全部通过
渲染：✓ 24/24
  ⚠ 跳过：焦点可见性（浏览器窗口未聚焦，点击页面后重跑）
行为：✓ 91/91
```

### 为什么值得单独发一版

一个验证工具如果会报假失败，它比没有更糟 ——
用两次之后人就学会忽略红色了。**红的可信度是这个工具唯一的价值。**

---

## [2.17.0] — 2026-12-13

### Tooltip 和 Flyout 之前只是「一个盒子」

有背景、有圆角、有阴影 —— 但不会出现在任何该出现的地方。
它们只会老老实实待在文档流里，和周围的文字排在一起。

和 `cb-dialog` 是同一类问题：**有外观，没有行为**。

### Tooltip 用纯 CSS 做完了

不需要 JS：

```html
<div class="cb-tooltip-anchor">
  <button aria-describedby="tip1">…</button>
  <div class="cb-tooltip" id="tip1" role="tooltip">提示内容</div>
</div>
```

`hover` 与 `focus-within` 都能触发 —— 键盘用户悬停不了，所以焦点这条不能少。
三个方向：默认上方、`--bottom`、`--right`。

### Flyout 需要 JS（点击开合）

`cb-flyout-anchor` 提供定位，JS 负责：点击开合、`aria-expanded` 同步、
Esc 关闭、点外关闭、方向键 / Home / End 移动、关闭后焦点回到按钮。

### 一个真实缺陷：过渡 `visibility` 会让 tooltip 永远不出来

第一版把 `visibility` 也写进了 `transition`：

```css
transition: opacity var(--duration-faster), visibility var(--duration-faster);
```

`visibility` 是**离散属性**，只在过渡的终点翻转。过渡没推进时
（后台标签页、动画被禁用、`prefers-reduced-motion`），它就永远停在 `hidden`。

实测：`focusWithin=true`、选择器能匹配、规则里写着 `visibility: visible`，
但 `getComputedStyle` 返回 `hidden`。

修法：**只过渡 `opacity`，让 `visibility` 立即切换**。

> 这是一个很常见的写法，多数时候"能用" —— 但在被打断的场景里会彻底失效，
> 而且看起来像样式没生效，极难定位。

### 行为审计 70 → 91 项

新增 21 项：Tooltip 默认隐藏 / 聚焦可见 / 失焦隐藏 / `role=tooltip`；
Flyout 开合、`aria-expanded`、焦点进入、方向键、末尾循环、Esc 关闭、
焦点返回、点外关闭、点内不关、隐藏后 `display: none`。

### 测试又教了一次时序

Flyout 用 `setTimeout(0)` 才挂「点外关闭」的监听（否则会被打开它的那次点击
立刻关掉）。测试如果只等一个微任务，监听器还没挂上，测出来「点外部关不掉」。

等一个宏任务就好了。这次是**测试错了，实现是对的** —— 值得区分。

浏览器实测：**行为 PASS 91 / 渲染 PASS 31**。

组件库现在 **1800 行 / 399 条规则 / 199 个类 / 57.8 KB**。

---

## [2.16.0] — 2026-12-13

### Toast 的文档代码抄下来是坏的

`RECIPES.md` 的「模板 E · Toast」里写着：

```js
el.className = `cb-toast cb-toast${variant}`;
```

而 CSS 里只有 `.cb-toast--ok` 和 `.cb-toast--err`。于是：

- `variant: 'success'` → 类名 `cb-toastsuccess` —— **不存在**
- `variant: 'error'` → 类名 `cb-toasterror` —— **不存在**
- `variant: 'info'`（默认值）→ 也没有对应样式

**照抄这段代码，得到的 toast 没有状态色竖条。** 语法正确、跑得通、看着像在工作，只是样式静默失效。

用 `gen_reference` 的类名检查也抓不到 —— 因为它只查文档里提到的 `cb-` 类名是否存在，
而 `cb-toastsuccess` 是运行时拼出来的字符串，静态文本里没有。

修法是加一张显式映射表：

```js
const TOAST_VARIANT = { success: 'ok', ok: 'ok', error: 'err', err: 'err', info: '' };
```

`info` 映射到空 —— 左边框本来就是 `--system-attention`，不需要修饰类。

### 顺手补齐三处缺失样式

- **`.cb-toast .cb-close` 完全没样式** —— 落在页面上是浏览器默认按钮（灰底黑边系统字）
- **`.cb-toast .cb-body` 没有 flex 规则** —— 长消息会把关闭按钮挤出容器
- **没有进场动画** —— 补了从右侧 16px 滑入

### 测试逼出来的内存泄漏

`dismiss()` 原本只靠 `transitionend` 移除元素：

```js
el.addEventListener('transitionend', () => el.remove(), { once: true });
```

实测：

```
opacity=0  connected=true      ← 已经透明了，但还在 DOM 里
```

`transitionend` 在后台标签页、动画被禁用、或过渡没生效时**不会触发**。
只靠它等于把每一条 toast 永久留在 DOM 里 —— 一个长跑的应用会攒下几百个隐藏节点。

加了 `setTimeout(() => el.remove(), 600)` 兜底。

### 行为审计 58 → 70 项

新增 12 项 Toast 检查：三种变体的类名映射、`cb-toast--ok` **真的有样式**
（用探针元素读 `borderLeftColor`）、宿主唯一、最多 3 条、丢弃最旧的、
关闭按钮存在且点击后开始消失。

浏览器实测：**行为 PASS 70 / 渲染 PASS 31**。

组件库现在 **1747 行 / 390 条规则 / 194 个类 / 55.7 KB**。

---

## [2.15.0] — 2026-12-13

### 验证从「我知道怎么跑」变成「一个链接就能跑」

前几轮我一直在说「两份浏览器审计要手动跑」。这轮把它变成一键：

```
https://521tnt.github.io/cobalt/preview.html?audit
```

打开就自动加载 `audit_render.js` 和 `audit_behavior.js`，右下角浮出一个结果面板：

```
✓ 全部通过
渲染：✓ 31/31
行为：✓ 58/58
```

失败时列出前 5 条，边框变红。

**为什么不做成 `cobalt.py render` 跑测试**：Python 驱动不了浏览器。
与其做一个假的「统一入口」，不如让验证本身一键可达 ——
所以 `cobalt.py render` 只是打印入口地址，不是假装在跑。

顺带一个好处：**线上站点就带着自检能力**。任何人打开那个链接，
看到的不是"作者说它没问题"，而是当场跑一遍的 89 项结果。

### README 的「自检」章节重写了

原来写着「37 项」，列了 17 条 —— 实际已经是 55 项 Python + 17 项 Node +
31 项渲染 + 58 项行为。**文档里最不可信的就是数字**，它们不会报错，只会慢慢过期。

新版按三层组织，每层写清「能抓什么」和「为什么这层抓不到另一层的东西」：

| 层 | 数量 | 在哪跑 | 抓什么 |
|---|---|---|---|
| 源码 | 55 + 17 | CI，三平台 × 两版本 | 值写错、契约漂移、文档腐化 |
| 渲染 | 31 | 真浏览器 | 实际渲染值与源码声明不一致 |
| 行为 | 58 | 真浏览器 | 配方 JS 逻辑错但语法对 |

并写明一个事实：**后两层进不了 CI**。不假装覆盖了。

### 也补了「编号不等于顺序」的说明

`cobalt.py test` 输出的编号是**稳定 ID**（CHANGELOG 里引用「检查 31」要能对上），
不按执行顺序 —— 新检查插在语义相关的地方，不是文件末尾。

这不是设计得好，是历史遗留。写清楚比装作不存在强。

---

## [2.14.0] — 2026-12-13

### 对话框和抽屉之前是「画」出来的，不是「用」出来的

`.cb-dialog` 一直是 `position: relative` 的静态块 —— 摆在页面里能看，
但**弹不出来**。没有遮罩、没有开关、没有 Esc、没有焦点管理。

新增 `.cb-scrim` 组件补上这一层：

```html
<div class="cb-scrim" hidden>            <!-- 对话框 -->
  <div class="cb-dialog" role="dialog" aria-modal="true">…</div>
</div>

<div class="cb-scrim cb-scrim--drawer" hidden>   <!-- 抽屉 -->
  <div class="cb-drawer" role="dialog" aria-modal="true">…</div>
</div>
```

配套三组进场动画（淡入 / 对话框上浮 / 抽屉右滑），都受 `prefers-reduced-motion` 保护。

### 一个容易做错的地方：`hidden` 不能省

用 `opacity: 0` 或 `visibility: hidden` 隐藏浮层，**里面的按钮仍然能被 Tab 到**。
这是最常见的假模态 bug —— 看着关了，键盘用户还能摸到背后的控件。

`.cb-scrim[hidden] { display: none }` 是硬要求，写进了配方注释，
行为审计里也有一条专门测它（隐藏后 `display` 必须是 `none`）。

### 配方：模态对话框与抽屉

8 个配方里第 6 个带交互代码。同一套 JS 同时管对话框和抽屉 ——
它们的交互行为完全一样，只是容器类不同。

写清的规则：

- **焦点陷阱**：Tab 到末尾回开头，Shift+Tab 到开头跳末尾
- **关闭后焦点回触发按钮**。注意 `document.activeElement` 可能是 `body`
  （程序化 click 不会聚焦按钮），要兜底
- Esc 要监听在 `document` 上，不能挂在面板上 —— 焦点可能在任意子元素里
- 点遮罩关闭要判断 `e.target === scrim`，否则点面板内部也会关

### 焦点返回的兜底是被测试逼出来的

第一版写的是 `lastFocus = document.activeElement`，测试结果：

```
open=true focusIn=true active=dlgInput closed=true restored=false
```

`restored=false` —— 关闭后焦点没回到触发按钮。

原因：测试里用 `btn.click()` 打开，**程序化 click 不会让按钮获得焦点**，
此时 `activeElement` 是 `body`。真实鼠标点击不会这样，但这个 bug 值得修：
兜底成 `openBtn` 之后 `restoredTo=openDlg`。

### 行为审计 32 → 58 项

新增 26 项模态检查：打开/关闭、焦点进入、`display` 真的变 `none`、
Tab 与 Shift+Tab 双向循环、Esc、焦点返回、危险操作确认在浮层里仍然生效。

浏览器实测：**行为 PASS 58 / 渲染 PASS 31**。

### 第四次栽在同一个坑上

测抽屉位置时得到 `right=1710`、视口宽 1386 —— 看起来抽屉跑到屏幕外 324px。

真相：**滑入动画还在进行中**，`translateX` 还没归零。关掉动画再测：
`right=1370 / 视口 1370`，完全正确。

这已经是第四次「测量到中间状态」：
过渡色值（3.33 假对比度）、窗口失焦（假焦点失败）、后台节流（假卡死）、
动画未完成（假错位）。

> 凡是测「变化后的状态」，都要么等它稳定，要么**把变化本身关掉**。
> 后者更可靠 —— 等待依赖时序，禁用不依赖。

组件库现在 **1720 行 / 380 条规则 / 194 个类 / 54.6 KB**。

---

## [2.13.0] — 2026-12-13

### 三个输入框键盘聚焦时毫无反馈

`components.css` 里有 18 处 `outline: none`。其中三处的注释写着：

```
/* cobalt-ignore-next-line no-outline-none-without-focus-ring -- 焦点环由 .searchbox:focus-within 提供 */
```

**那个规则不存在。**

`.cb-searchbox`、`.cb-taginput`、`.cb-palette .cb-search` 这三个容器都没有任何
`:focus-within` 规则。内部 `<input>` 写了 `outline: none`，焦点环本该由容器提供，
而容器什么也没做。

浏览器实测：光标放进搜索框，`document.activeElement` 确实是那个 input，
但容器边框还是默认灰 `rgba(0,0,0,0.16)`、`box-shadow: none`。
**键盘用户完全看不出焦点在哪。**

修法是补上三条 `:focus-within`，让底边变成强调色 + 内嵌阴影（和 `.cb-textbox:focus` 一致）。

> 这比"忘记写"更糟：注释断言了一件事，而断言是假的。
> **一句假注释可以永久性地压制一个检查。**

### 补了 5 个组件的焦点态

`.cb-tab` / `.cb-nav-item` / `.cb-list-item` / `.cb-menu-item` / `.cb-palette-item`
都是有 hover 没有 focus —— 鼠标能看见，键盘看不见。

整行项目（list/nav）用内嵌焦点框，避免被父容器的圆角裁掉。

顺带补了 `.cb-segmented button:hover` —— 之前鼠标移上去没反馈。

### 新增检查 31：每处 outline:none 都必须有焦点兜底

规则写进文档不执行等于没写；注释写「已有焦点环」但实际没有更糟。
所以查真规则：每处 `outline: none`，必须能在 CSS 里找到同一组件（或祖先）
的 `:focus` / `:focus-visible` / `:focus-within` 规则。

验证方式还是老一套：删掉 `.cb-searchbox:focus-within` 重现原 bug →
`✗ 1 处 outline:none 没有焦点规则兜底` → 还原。

### 渲染审计 24 → 31 项

新增 7 项焦点可见性：真的聚焦一次，比较聚焦前后的渲染差异。
覆盖文本框、搜索框、标签输入框、按钮、分页、日历格、分段控件。

### 又踩了三个测量陷阱

**1. `document.hasFocus() === false` 时 `:focus` 样式根本不生效**

测出来「聚焦前后一模一样」，5 项全红。不是代码错，是浏览器窗口没焦点。
需要先点一下页面。审计里加了守卫，遇到这种情况明确提示而不是假失败。

**2. 后台标签页把 `setTimeout` 节流了**

审计卡在 `stage=2` 不动。不是死循环 —— 是每个 40ms 的等待被节流成 ~500ms，
累计超过 CDP 的 20 秒上限。

顺带说明：我一度以为「读到的还是旧结果」，其实是因为脚本超时没跑完，
`window.__cobaltAudit` 保留着上一次的值。**缓存的对象会骗人** ——
后来加了 `__auditStage` 分段标记才定位到。

**3. 过渡已经禁用了，等待就该同步**

既然测量期间 `transition: none`，改完属性强制一次重排（`void root.offsetHeight`）
就够了，不需要异步等待。全部改成同步后，审计从超时变成 1 秒内跑完。

### 顺带修了 lint 自己的一个 bug

给上面那些规则加注释时我写了：

`css
/* 容器型输入：内部 input 是 outline:none，焦点环必须由容器提供 */
`

**lint 把注释里的 outline:none 当成真声明**，报了两个假违规。

同类问题更早出现过一次：CSS 注释里的 .cb-skel-* 被当成真实类名。

根因是 
ule.test(line) 拿到的是**原始行**，没剥离注释。
现在 lint.mjs 先剥离 /* ... */（含跨行），再喂给规则；
cobalt-ignore 指令仍然按原始行解析，因为它本身就写在注释里。

新增 Node 测试 4b：注释里写满违规文字的文件，必须 **0 issue**。
把 stripComments 关掉验证过 —— 立刻报 3 个假违规，测试转红。

> 注释是写给人看的，不应该触发任何规则。

### 纠正上一轮的一个错误结论

上一轮我说「分段控件的焦点环可见（`focused=has ring`）」。
**那是假的** —— 我读到的是选中态的 `shadow-card`，不是焦点环。
当时没有校验 `document.hasFocus()`，也没有区分两个 shadow 的来源。

这轮用「聚焦前后样式必须发生变化」的差分法重测，才是对的。

组件库现在 **1666 行 / 363 条规则 / 192 个类 / 52.3 KB**。

---

## [2.12.0] — 2026-12-13

### 修一个无障碍硬伤：分段控件没有键盘焦点

`.cb-segmented button` **完全没有 `:focus-visible` 规则**。

键盘用户 Tab 到这个控件，看不到焦点落在哪一段上 —— 这个控件对他们是不可用的。
而其他所有组件（按钮、输入框、日历、分页）都有焦点环，只有它漏了。

补上之后，选中态原有的 `shadow-card` 会被焦点环覆盖：
**可见性优先于层次感**，这是有意的取舍。

### 补上完整的键盘导航

分段控件本质上是 tablist，但之前：

- 没有 `role="tablist"` / `role="tab"` → 读屏软件只念一串按钮，不知道它们互斥
- 没有 roving tabindex → 用户要按 4 次 Tab 才能跳过这个控件
- 没有方向键支持

新增配方「分段控件的键盘导航」，7 个配方里第 5 个带交互代码。规则里写清了：

- 只有选中的段 `tabindex="0"`，其余 `-1`
- 方向键循环，`Home` / `End` 跳首尾
- `keydown` 里必须 `preventDefault()`，否则方向键会滚页面
- **点击切换时不要抢焦点** —— 鼠标用户点完焦点该留在原处
- 禁用的段要从键盘循环里排除

### 预览页的分段控件现在真的能用键盘操作

不是静态样式了。

### 行为审计 18 → 32 项

新增分段控件键盘导航的验证：方向键选中是否正确、焦点是否跟随、
roving tabindex 是否只有 1 个、焦点环是否真的可见、循环与边界。

浏览器实测：**行为 PASS 32 / 渲染 PASS 24**。

组件库现在 **1638 行 / 355 条规则 / 192 个类 / 51.1 KB**。

---

## [2.11.0] — 2026-12-13

### 配方里的 JS 从「语法检查」升级到「行为验证」

之前只做了 `node --check`。**语法正确 ≠ 逻辑正确** ——
一个 `!==` 写成 `!=`、一个 `trim()` 忘了加，都能过语法检查而行为是错的。

现在 `audit_behavior.js` 把四段配方代码**真的跑一遍**，派发真实事件、断言真实结果：

| 配方 | 验证了什么 |
|---|---|
| 文件上传 | `dragenter` 加高亮、`dragleave` 取消 |
| 危险操作确认 | 输一半禁用、**尾随空格也禁用**（证明没偷懒做 trim）、输对启用、清空复原 |
| 批量操作条 | 没选中时隐藏、选 2 项显示「已选 2 项」、清空又隐藏 |
| 拖拽排序 | 拖到第一项上沿真的排到前面、松手清除 dragging 类、位次标签更新 |

浏览器实测 **PASS 18**。

这份测试证明的不只是「代码能跑」，而是**配方里写的那些规则真的成立** ——
比如「精确匹配，不 trim」这条注释，现在有测试背书。

### 预览页的拖拽演示现在是真的

之前那段「拖动中」是静态加了个 class，看着像但拖不动。
现在 preview.html 里真的实现了拖拽排序，可以拿鼠标拖。

同时补了静态状态示意（拖动中 / 落点占位），因为这两个类现在是 JS 动态加的，
源码里搜不到，但用户需要看到它们长什么样。

### 两个审计的分工

| 文件 | 查什么 | 手段 |
|---|---|---|
| `audit_render.js` | 长什么样 | 读 `getComputedStyle` |
| `audit_behavior.js` | 动起来对不对 | 派发事件 + 断言结果 |

都跑不进 CI（需要浏览器）。CI 仍然只做源码级检查，这两份是人工/代理验证工具。

组件库现在 **1630 行 / 354 条规则 / 192 个类 / 50.7 KB**。

---

## [2.10.0] — 2026-12-13

### 分段控件补齐变体

之前只有一个形态。现在：

| 类 | 作用 |
|---|---|
| `.cb-segmented--sm` | 小尺寸，跟随 `--control-height-sm`，用于工具条 |
| `.cb-segmented--block` | 等分整行，按钮平分宽度 |
| `.cb-segmented--icons` | 纯图标，按钮为正方形 |
| `button[disabled]` | 禁用态 |

顺带把按钮内边距从写死的 `12px` 换成 `var(--space-3)`。

### 说清「两个间距网格」

`SPEC.md` §3.2 原来只写了 WinUI 的 4 阶梯，但 `components.css` 里实际存在
`2px` / `6px` / `10px` / `14px` —— 看起来像随手写的，其实是组件内部的光学调整。

现在文档里逐条解释了每一档的用途（分段控件内边距、TextBox 右侧给清除按钮留位、
列表项让开 3px 选中条……），并写明规则：

- **页面级布局用 4 的阶梯**（`--space-*`）
- **组件内部可以用 2 的网格**，但必须是列出的那几种用途
- **不许出现 3 / 5 / 7 / 9 / 11 / 13 / 15**

**规则写进文档不执行等于没写**，所以加了检查 30 强制执行。

顺手修了两处自己违规的地方：`gap: 3px` → `2px`、badge `padding: 0 5px` → `0 4px`。

### 渲染审计扩展到 24 项

`audit_render.js` 从 15 项扩到 24 项，覆盖密度递增、对比度、布局溢出、
分段控件三个变体、错误输入框、列表项选中条。

浏览器实测 **PASS 24**。

### 又踩了同一个坑

检查 30 里我又写了 `f"{re.sub(r'\\s+', ...)}"` —— 反斜杠进 f-string。
**检查 29 当场抓住**：`cobalt.py:2039 f-string expression part cannot include a backslash`。

上一轮加这条检查是对的 —— 它第一次真正拦住了一个新犯的老错误。

### 审计里踩的两个测量陷阱

1. **边框宽度在 125% 缩放下会变**：`1px` 边框被浏览器对齐成 `0.8 CSS px`
   （1 设备像素）。高度不受影响，但边框会。→ 绝对像素断言跨 DPR 不可靠，
   改成查颜色。
2. **`block` 变体的宽度不能跟父容器 border-box 比**：父容器有 padding 和边框，
   `width:100%` 填的是内容区。→ 改成「占父容器 80% 以上」。

组件库现在 **1630 行 / 354 条规则 / 192 个类 / 50.7 KB**。

---

## [2.9.0] — 2026-12-13

### 第一次用真实浏览器验证

这个仓库做了十轮「读源码」的检查 —— 类名存在、token 引用有效、对比度算得对 ——
但从来没有证明过**浏览器里真的长这样**。

这一轮浏览器可用了，于是：

**1. 密度系统真的在工作**

```
             按钮  sm   lg   输入框  日历格
compact      24   20   32    24     24
default      32   24   40    32     32
spacious     40   32   48    40     40
```

全部递增、全部同步。上一轮把 `.cb-calendar-day` 从写死 34px 改成
`var(--control-height)`，这里得到了确认。

**2. 离线对比度计算与真机一致**

| | 离线算的 | 浏览器实测 |
|---|---|---|
| 亮色 强调按钮 | 6.31 | **6.31** |
| 亮色 危险按钮 | 5.66 | **5.66** |
| 暗色 强调按钮 | 11.67 | **11.67** |
| 暗色 危险按钮 | 10.34 | **10.34** |

四组数字完全吻合。说明 `contrast.py` 那套纯数学的检查是可信的 ——
它能替代人眼到什么程度，现在有了证据。

**3. 布局无溢出**：1370px 视口下没有任何元素超出。

**4. 新组件符合意图**：日历 296px / 8px 圆角、拖放区虚线、面包屑当前项 600 字重。

### 新增 `audit_render.js`

把上面的验证固化成可重复的脚本。在 `preview.html` 里跑，输出 `PASS 15` 或失败详情。

它读的是 `getComputedStyle` —— 浏览器实际渲染的值，不是源码推测。

**踩到的坑**：第一次测出来暗色按钮对比度 **3.33**，看起来像严重 bug。
其实是 `.cb-btn` 有 `transition: background-color`，切主题后立刻读拿到的是**过渡中的中间色**。
等 250ms 再读就是正确的 11.67。

> 这和最初那次「切两次主题得到假读数 2.03」是同一个坑。
> **测量有时序，异步状态要等它稳定。**

### 说明

`audit_render.js` 需要浏览器，**跑不进 CI**（不想为此引入 Playwright 这类重依赖）。
它是人工/代理验证工具，不是自动门禁。CI 仍然只做源码级检查。

---

## [2.8.0] — 2026-12-13

### 新增：密度系统与尺寸阶梯的校验

延续上一轮的思路 —— 找**能算出来、但肉眼很难发现**的问题。

**密度单调性**：`compact < default < spacious`，每个键都要成立。

这条能抓到的错误长这样：

```
✗ density.controlHeight 不是递增的: default=32.0 > spacious=16.0
```

切到 spacious 时控件反而变小 —— 用起来一定觉得别扭，但没人会想到去查 token。

**密度键齐备**：三档必须有完全相同的键。少一个键意味着那一档里某个控件
悄悄用了别档的值。

**尺寸阶梯**：`controlHeightSm < controlHeight < controlHeightLg`，
`listItemHeightDense < listItemHeight`。

### 新增检查 28：控件高度不能写死

控件写死 `height` 是最隐蔽的密度 bug：切到 compact 时按钮变小了、
日历格子却没变，整体节奏就乱了。

检查范围限定在会跟随密度的控件类（按钮、输入、列表项、导航项、页签、
日历格、拖拽手柄）。装饰性伪元素（`::before` 的选中条）尺寸固定是合理的，不查。

### 修掉一处真实问题

`.cb-calendar-day` 原本写死 `height: 34px` —— **整个日历完全不响应密度切换**。
改成 `var(--control-height)` 之后跟随 24 / 32 / 40。

这是审计脚本扫出来的，不是猜的。

### 新增检查 29：必须能在更老的 Python 上解析

**这条是被 CI 打脸之后加的。**

我写了这样一行：

`python
_bad_h.append(f"{re.sub(r'\\s+', ' ', _sel)[:40]} = {_v}")
`

本地 Python 3.12 跑得好好的 —— PEP 701 放开了 f-string 里用反斜杠。
CI 的 3.11 直接：

`
SyntaxError: f-string expression part cannot include a backslash
`

**本地全绿，CI 挂掉。** 而且 st.parse(feature_version=(3,11)) 抓不到这种差异 ——
只能真拿老解释器跑一遍。

所以检查 29 会自动找 3.11（py -3.11 或常见安装路径），用它解析全部 .py 文件。
CI 矩阵也从「只有 3.11」扩成「3.11 + 3.12」（Ubuntu 和 Windows 各加一个 3.12 任务）——
最低版本和最新版本都要测。

> 这和第 5 轮那个「只在 Linux 上炸的路径 bug」是同一类问题：
> **在单一环境里测试，会把环境差异藏起来。**

### 关于剩下的硬编码

组件库里还有 42 处硬编码高度（复选框 20px、开关 20px、滑块轨道 4px…），
36 处硬编码 padding。这些多数是**合理的固定细节值** —— WinUI 的复选框
就是 20px，不随密度变。

所以没有一刀切地「禁止硬编码」，而是**只锁住那些必须跟随密度的地方**。
如果以后发现某个固定值其实该跟随密度，把它加进检查 28 的控件清单即可。

组件库现在 **1610 行 / 348 条规则 / 189 个类 / 50.0 KB**。

---

## [2.7.0] — 2026-12-13

### 新增：颜色对比度检查

这是本项目第一件**不需要看渲染就能验证视觉**的事。对比度是可以算出来的。

`contrast.py` 解析 `tokens.css` 的亮/暗两套变量，对 14 组前景/背景配对
计算 WCAG 对比度（正文 4.5，大字/非文本 UI 3.0），共 **28 组**：

| 配对 | 阈值 | 为什么 |
|---|---|---|
| 主文字 / 页面底色 | 4.5 | 正文 |
| 次要文字 / 页面底色 | 4.5 | 正文 |
| 三级文字 / 页面底色 | 3.0 | 辅助信息，允许更低 |
| 文字 / 卡片底色 | 4.5 | 卡片内正文 |
| 文字 / 输入框底色 | 4.5 | 输入内容 |
| 强调按钮文字 / 强调色三态 | 4.5 / 3.0 / 3.0 | 静止 / 悬停 / 按下 |
| 错误文字 / 错误背景 | 4.5 | 提示可读性 |
| **危险按钮文字 / critical 三态** | 4.5 | **这里真出过 bug** |

当前 **28 / 28 全部达标**。

命令行：`python cobalt.py contrast` 输出完整表格。

### 建模踩的坑

第一版把半透明背景一律压到**白色**上算，结果暗色主题里卡片色
`rgba(255,255,255,0.05)` 压到白底变成纯白，和白色文字算出来是 **1.00** ——
看起来像「文字和背景同色」的严重 bug，其实只是模型错了。

正确做法：半透明表面要叠在**该主题的页面底色**上。

> 教训：算出来的异常值先怀疑模型，再怀疑数据。

### 验证方式

把亮色 `--system-critical-hover` 改成接近白字的 `#F5B5B0`，
重现当年那个「悬停后按钮几乎看不见」的 bug：

```
[light] 危险按钮（悬停）: 1.73 (需要 4.5)
```

检查抓到了。这条 bug 当初是靠人眼发现的，现在可以算出来。

---

## [2.6.0] — 2026-12-13

### 组合配方补上交互代码

之前只有 HTML 和「规则」，但真正卡人的是交互 ——
bulkbar 怎么算选中数、confirm-input 怎么启用按钮、拖放怎么做视觉反馈。
只有 HTML 的配方，抄过去还是得自己现想一遍。

现在 6 个配方里有 4 个带 `js`：

| 配方 | 交互代码做了什么 |
|---|---|
| 列表页全貌 | 统计勾选数、同步 bulkbar、取消选择 |
| 危险操作确认 | 输入匹配资源名才启用删除按钮 |
| 文件上传 | dragover 拦截 + 激活态切换 + drop 处理 |
| 拖拽排序 | 中线判断落点、拖动态、dragend 清理 |

### 新增配方：拖拽排序

配套 `.cb-drag-handle`。规则里写清了几个必踩的坑：

- 列表项要加 `draggable="true"`，否则 `dragstart` 不触发
- `dragover` 必须 `preventDefault()`，否则不会触发 `drop`
- 落点用「鼠标是否越过中线」判断
- Firefox 要在 `dragstart` 里 `setData` 才会启动拖拽
- **排序完成后要持久化，失败时回滚 —— 不要只改 DOM**

### 检查 25 扩展：JS 必须能过语法检查

用 `node --check` 逐个校验配方里的 js。抄过去跑不起来比没有更糟。

（没装 Node 时跳过这一项，不影响其他检查。）

组件库现在 **1610 行 / 348 条规则 / 189 个类 / 49.9 KB**。

---

## [2.5.0] — 2026-12-13

### 新增组件：评分 Rating

| 类 | 说明 |
|---|---|
| `.cb-rating` | 容器 |
| `.cb-rating-star` | 单颗星，空心为未选中 |
| `.cb-rating-star--on` | 已选中（强调色，配实心星字形 `&#xE735;`） |
| `.cb-rating--readonly` | 只读模式：不可点，悬停不变色 |
| `.cb-rating-value` | 分值文字（等宽数字） |

### 新增检查 26：每个组件都必须有自己的文档小节

检查 24 的反向。24 防「文档写了不存在的类」，26 防「存在的类没文档」。

**这条检查写错过一版，值得记下来。**

第一版是「类名在 `REFERENCE.md` 里出现过」。我故意把 `cb-rating-star` 的整节删掉测它，
**它照样通过** —— 因为这个名字在 `cb-rating` 的子元素列表里也出现过。

改成精确匹配 `### `.cb-xxx`` 小节标题之后，才真正抓得到。

> 教训：**检查必须精确到你要保证的那个事实。**「文中提到过」和「有自己的一节」
> 是两件事，前者通过不代表后者成立。这是本项目第三次「检查看起来在跑，其实没检查」。

组件库现在 **1610 行 / 348 条规则 / 189 个类 / 49.9 KB**。

---

## [2.4.0] — 2026-12-13

### 新增组件

**文件拖放区**

| 类 | 说明 |
|---|---|
| `.cb-dropzone` | 虚线边框容器，悬停加深 |
| `.cb-dropzone--active` | 拖入时：虚线变实线、染成强调色 |
| `.cb-dropzone--disabled` | 禁用 |
| `.cb-dropzone-icon` / `-title` / `-hint` / `-actions` | 图标 / 标题 / 限制说明 / 按钮区 |
| `.cb-file-item` | 已上传文件条目（名称 + 右侧大小） |

**拖拽排序**

| 类 | 说明 |
|---|---|
| `.cb-drag-handle` | 抓取手柄，`grab` / `grabbing` 光标 |
| `.cb-list-item--dragging` | 拖动中的项：抬起（阴影 + 微透明） |
| `.cb-list-item--placeholder` | 落点占位：虚线强调色框 |

### 新增：组合配方

`recipes.json` + `REFERENCE.md` 的「组合配方」一节。5 个高频组合：

- 列表页全貌（page + toolbar + datagrid + bulkbar + pagination）
- 危险操作确认（dialog + confirm-input，必须手输资源名）
- 空状态
- 加载骨架
- 文件上传

配方不只给 HTML，还写**规则** —— 比如「bulkbar 放在表格上方、只在有选中项时渲染」，
「空状态不是错误，不要用红色」。单个组件好抄，难的是知道怎么拼。

### 新增检查

- 25. 配方必须合法：`uses` 和 `html` 里的类名都要真实存在，每个配方必须有 `notes`

### 命名修正

新增时先写成了 `.cb-sortable--dragging`，但那只有修饰符、没有基础类
`.cb-sortable` —— 违反本仓库自己的命名体系。
改成 `.cb-list-item--dragging / --placeholder`，挂在已有的列表项上。

组件库现在 **1586 行 / 338 条规则 / 184 个类 / 48.9 KB**。

---

## [2.3.0] — 2026-12-13

### 新增组件

三个数据后台最常用、之前完全缺失的组件。全部只用 token、零硬编码，
状态齐全（hover / focus / disabled / selected）。

**日期选择器**

| 类 | 说明 |
|---|---|
| `.cb-datepicker` | 触发器，长得像组合框，右侧日历图标 |
| `.cb-datepicker--placeholder` | 未选择时用二级文字 |
| `.cb-calendar` | 弹出面板（亚克力底 + flyout 阴影） |
| `.cb-calendar-head` / `.cb-calendar-title` / `.cb-calendar-nav` | 月份导航 |
| `.cb-calendar-weekdays` / `.cb-calendar-grid` | 7 列网格 |
| `.cb-calendar-day` | 单日 |
| `--outside` / `--today` / `--selected` | 非本月 / 今天 / 选中 |

**分页**

| 类 | 说明 |
|---|---|
| `.cb-pagination` | 容器，可换行 |
| `.cb-pagination-total` | 「共 248 条」 |
| `.cb-page-btn` | 页码按钮，`--current` 是强调色实心 |
| `.cb-pagination-ellipsis` | 省略号 |

**面包屑**

| 类 | 说明 |
|---|---|
| `.cb-breadcrumb` | 容器 |
| `.cb-breadcrumb-item` | 链接项，悬停变主文字色 |
| `.cb-breadcrumb-item--current` | 当前页，加粗不可点 |
| `.cb-breadcrumb-sep` | 分隔符 |

### 同时

- 预览页的三个 `style="height:24px;font-size:12px"` 内联高度
  换成了新加的 `.cb-btn--sm`（2.2.0 补的尺寸变体）—— 预览页 0 warning
- 标题栏控件的 28px 高度用 `cobalt-ignore-start/end` 显式豁免并写明理由
  （模拟 Windows 标题栏，系统值不跟随密度）

组件库现在 **1509 行 / 320 条规则 / 173 个类 / 46.1 KB**。

---

## [2.2.0] — 2026-12-13

### 改动

**`tokens.css` 从此只有变量和元素级重置，零类选择器。**

之前它末尾还住着一层「工具类」：`.fluent-icon`、`.cobalt-num`、`.cobalt-mono`、
`.cobalt-skeleton`、`@keyframes cobalt-shimmer`。三个问题叠在一起：

1. **它们是类，不是变量** —— 放错文件了
2. **用的是 `cobalt-` 前缀**，而组件库用 `cb-` —— 第二套命名，
   正是本项目一直在消除的问题
3. **这段模板在 `cobalt.py` 和 `adapt.py` 里各硬编码了一份**

搬家的同时对名字：

| 2.1.0 | 2.2.0 | 说明 |
|---|---|---|
| `.cobalt-mono` | `.cb-code` | 行内代码 / 技术名词 |
| `.cobalt-skeleton` | `.cb-skeleton` | 骨架屏底色块 |
| `@keyframes cobalt-shimmer` | `@keyframes cb-shimmer` | |
| `.fluent-icon` | `.fluent-icon`（不变，但移入 components.css） | 图标字体，全局约定 |
| `.cobalt-num` | 删除 | 与 `.cb-num` 重复 |
| `.cobalt-table td/th` | 删除 | 无人使用 |

### 同时修掉三个更要命的 bug

**1. `cobalt.py build` 和 `adapt.py web` 产出不同的 `tokens.css`**

两套模板各生成一份，数字格式（`.90` vs `0.90`）、字体栈、注释都不一样。
CI 校验的是 `adapt.py` 的产物 —— 所以谁跑 `build`，谁就得到一份
CI 认为「不同步」的文件，而且很难想明白为什么。

现在 `build` 直接调用同一条流水线，`gen_css` 已删除。

**2. `dist/tokens.d.ts` 有 4 个不存在的变量名，还漏了 76 个**

原因是命名真相有三处：`names.json`（声称唯一真相）、`cobalt.py` 里手抄的
`CSS_NAME` 表、以及 `kebab()` 启发式回退。手抄表落后以后，缺的键就落到
启发式，算出和 `adapt.py` 不一致的名字。

现在 `CSS_NAME` 从 `names.json` 派生；缺映射直接抛错而不是猜；
`TokenName` 直接从 `tokens.css` 读，声明什么由实际定义了什么决定。

结果：`tokens.d.ts` 与 `tokens.css` **170 个变量完全一致**。

**3. 自检会写文件（又一次）**

检查 2、10a、23 都会真的重新生成 `tokens.css` / `core.json`。
`extract_core.py` 和 `adapt.py` 现在都支持 `--out`，检查一律写到临时目录。

`pre-commit` 钩子也加了一条：自检前后 `git status` 必须一致，
否则拒绝提交 —— 检查必须是只读的。

### 新增检查

- 21. `tokens.css` 零类选择器、零 `cobalt-` 前缀
- 22. `dist/tokens.d.ts` 的 `TokenName` 必须与 `tokens.css` 变量集合**完全相等**
- 23. `adapt.py` 产出必须与仓库里的 `tokens.css` 一致（写到临时目录比对）

---

## [2.1.0] — 2026-12-13

### 改动

**`preview.html` 不再自带一份组件 CSS，改为引用 `components.css`。**

这是本项目最后一个结构性隐患的清除。之前预览页里有一份内联的组件样式
（`components.css` 最初就是从它提取出来的），两份必须逐字一致 ——
靠检查 14g 约束着，每加一个组件都要在两个文件里写两遍、还不能写岔。

现在：预览页 `<link href="components.css">`，HTML 里写 `cb-` 类名，
内联 CSS 只剩演示外壳（titlebar / 色板 / 规格表这些）。

**等价性怎么保证的**：转换前把预览页的 293 条规则和组件库逐条比对，
248 条在组件库里有逐字等价的版本（可删），28 条改名后保留（演示上下文里的组件类），
42 条纯演示保留。转换后重新归一化比对：
**丢失 0 条、声明不同 0 处**。

### 新增

- 检查 14f 改为按 HTML 的 `class` 属性判断（组件是「用」出来的，不是「定义」出来的）
- 检查 14g 改为「preview 内联 CSS 不得定义任何组件类」——防它退化回两份实现

### 修复

- 新检查立刻抓到 2 个从未在预览页展示过的变体：`cb-delta--flat`、`cb-status--idle`
- 统计卡网格改用 `cb-grid`（顺手 dogfooding 布局原语）

### 已知问题（下一版修）

- `tokens.css` 末尾其实还有一个「基础层」：`.fluent-icon`、`.cobalt-num`、
  `.cobalt-mono`、`.cobalt-skeleton`、`@keyframes cobalt-shimmer`、减弱动效重置。
  这些是**工具类**不是变量，却住在 tokens 文件里，而且用的是 `cobalt-` 前缀 ——
  **第二套命名**，正是本项目一直在消除的问题。
  更糟的是这段模板在 `cobalt.py` 和 `adapt.py` 两个生成器里**各硬编码了一份**。

---

## [2.0.0] — 2026-12-13

**BREAKING** —— 清理公共 API。

1.0.0 发布后检查发现两处问题，趁还没有下游依赖时修正：

1. **6 个演示类混进了组件库**。它们本来是 `preview.html` 的页面装饰（字体规格表、色板网格、
   预览页外壳），在从预览页提取组件库时被一并带了出来。
2. **13 个子元素类名过短**（`cb-t` / `cb-d` / `cb-m` / `cb-s` …）。
   这些类要写在用户的 HTML 里，`<span class="t">` 这种名字既不可读也容易撞车。

按本仓库的版本规则（重命名/删除公共类名 = MAJOR），这次是 2.0.0。

### 迁移表

| 1.0.0 | 2.0.0 | 用途 |
|---|---|---|
| `cb-t` | `cb-title` | 空态/信息条/Toast/标签输入/时间线的标题 |
| `cb-d` | `cb-caption` | 说明文字 |
| `cb-m` | `cb-message` | 消息正文 |
| `cb-s` | `cb-chart-label` | 图表头的小标签 |
| `cb-cnt` | `cb-tree-count` | 树节点计数 |
| `cb-grp` | `cb-palette-group` | 命令面板分组 |
| `cb-pi` | `cb-palette-item` | 命令面板条目 |
| `cb-act` | `cb-toast-action` | Toast 操作按钮 |
| `cb-accel` | `cb-accelerator` | 快捷键提示 |
| `cb-chev` | `cb-tree-chevron` | 树展开箭头 |
| `cb-results` | `cb-palette-results` | 命令面板结果区 |
| `cb-time` | `cb-timeline-time` | 时间线时间戳 |
| `cb-is-focused` | `cb-textbox--focused` | 强制聚焦态（改用变体命名） |

### 已删除

| 1.0.0 | 说明 |
|---|---|
| `cb-spec-row` | 字体规格行 —— 预览页的演示元素 |
| `cb-spec-key` | 同上 |
| `cb-swatches` | 色板网格 —— 预览页的演示元素 |
| `cb-sw` | 单个色块 —— 同上 |
| `cb-chip-c` | 色块内部的方块 —— 只服务于上面那个演示 |
| `cb-shell` | 预览页外壳 |
| `cb-sub-h` | 预览页小节标题 |

> 如果你在 1.0.0 的几小时内克隆过，全局替换上表左列即可。

### 同时修复

- cobalt.py test 有副作用：检查 19 原来用写模式跑 gen_reference.py，
  源码本身坏掉时会把 REFERENCE.md / components.json 也写坏
  → 改成 --check 模式，只比对不写。**测试不该有副作用。**
- cobalt.py test 失败时不列出是哪几项 → 现在结尾集中列一遍
- 加了 pre-commit 钩子（.githooks/）：自检红就不让提交

- `.cb-row` 缺少 `flex-wrap: wrap`（预览页有，组件库漏了）
- `.cb-page-title` 缺少显式 `color`
- `preview.html` 与 `components.css` 的 82 个同名类声明现已逐条一致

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
