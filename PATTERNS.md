# Cobalt · 模式与约定

组件规格见 `COMPONENTS.md`。本文件覆盖交互模式、键盘、文案、无障碍、工程落地。

---

# 一、交互模式

## 1.1 表单

**布局**
- 单列表单为主。两列仅用于**成对的短字段**（省/市、开始/结束时间）
- 标签在输入框**上方**，间距 4px，字号 14
- 必填标记：标签后跟 `*`（`system-critical`）。**不要用「(选填)」标记大部分字段**——反过来标必填更省字
- 字段说明文字在标签下方或输入框下方，12px `text-fill-secondary`
- 字段间距 16px；分组之间 24px + 分组标题

**校验**
| 时机 | 行为 |
|---|---|
| 输入中 | 不校验（异步唯一性检查除外，需 500ms 防抖） |
| 失焦 | 校验该字段，显示错误 |
| 提交 | 校验全部，滚动到第一个错误并聚焦 |
| 修正后 | 立即清除错误，不等待再次失焦 |

**提交按钮**
- 主按钮在**左**（表单动作区）或右下角（对话框），全产品统一
- 提交中：按钮进入 loading（图标换 ProgressRing 16px），禁用重复提交
- 成功后：跳转 或 Toast，二选一
- 失败后：按钮恢复，错误显示在**对应字段**；仅当错误不属于任何字段时用 InfoBar

**草稿**
- 超过 5 个字段的表单必须有自动保存（本地 + 服务端）
- 保存状态显示在表单标题旁：`已保存 · 12:04` / `保存中…`
- 离开有未保存更改时拦截并提示

## 1.2 列表与筛选

```
[ 搜索框 ]  [ 筛选 Chip ]  [ 筛选 Chip ]        [ 排序 ▾ ] [ 视图切换 ] [ ⋯ ]
────────────────────────────────────────────────────────────────────────
N 个结果 · 已筛选 2 项                     [ 清除全部 ]
────────────────────────────────────────────────────────────────────────
```

- 筛选变更**立即生效**，不需要「应用」按钮
- 筛选状态写入 URL query，可分享可刷新
- 结果计数在筛选后显示，格式：`N 个结果`
- 无结果时用对应类型的 EmptyState（见 COMPONENTS B10）
- 筛选条件超过 3 个时，次要筛选收进「更多筛选」Flyout

## 1.3 批量操作

1. 勾选 ≥ 1 项后，在表格容器内、表头上方显示批量操作条，保留全选与排序入口
2. 操作条内容：`已选 N 项` + 操作按钮 + `取消选择`
3. 清空后用 `hidden` 隐藏批量条。焦点若在即将隐藏的按钮上，返回表头复选框
4. 破坏性批量操作必须二次确认，且确认文案包含**数量**：`删除 12 个部署？`
5. 跨页选择时提示 `已选 12 项（含其他页）`
6. 在选择框或批量条内按 Esc 清除选择；普通表格不拦截其他单元格里的 Esc

## 1.4 破坏性操作

| 级别 | 判定 | 处理 |
|---|---|---|
| L1 可撤销 | 删除单条记录、取消任务 | 直接执行 + Toast 带「撤销」（5s 内） |
| L2 需确认 | 删除多条、回滚部署 | 二次确认对话框 |
| L3 需输入确认 | 删除项目、清空数据、转移所有权 | 要求输入资源名 |

L3 对话框文案：

```
标题   删除项目 "api-gateway"？
正文   这会永久删除 24 个部署记录、3 个环境变量和全部构建历史。
       此操作不可撤销。
输入   请输入 api-gateway 以确认
按钮   删除项目（输入匹配前禁用）
```

**不要用「确定要删除吗？」这种文案。**

## 1.5 空 / 加载 / 错误 三态

**三态必须同尺寸、同位置**，切换时布局不跳动。

| 场景 | 加载 | 空 | 错误 |
|---|---|---|---|
| 首次加载 | 骨架屏（已知结构） | 首次使用空态 | 错误空态 + 重试 |
| 刷新 | 保留旧数据 + 顶部 2px 进度条 | — | InfoBar，保留旧数据 |
| 局部更新 | 局部骨架 | — | 局部内联提示 |
| 提交 | 按钮 loading | — | 字段级错误 |
| 全页跳转 | 全屏 LoadingOverlay | — | 全页错误 + 返回 |

**加载显示延迟**：任何 loading 指示器延迟 **300ms** 出现。快于 300ms 的操作不显示 loading，否则会闪烁。

## 1.6 搜索

- 防抖 **200ms**
- 少于 2 字符不请求
- 结果返回 > 300ms 才显示 ProgressRing
- 高亮匹配片段：字重 600，不改颜色
- 保留最近 5 条搜索历史（本地存储）
- 支持 `Ctrl/Cmd + K` 打开命令面板做全局搜索

## 1.7 撤销

- 可撤销操作执行后，Toast 显示「已删除 · 撤销」，停留 **5s**（比普通 Toast 长）
- 撤销窗口内服务端标记为待删除，不真正删除
- 超过窗口后提交删除
- 不可撤销的操作在确认文案中明说

## 1.8 实时与协作

- 数据更新时**不要整块替换**，用局部更新 + 200ms 高亮闪烁（背景 `accent-fill-subtle` → 透明）
- 他人正在编辑的字段：左侧 2px 该用户颜色条 + 右上角小头像
- 冲突时保留双方，提供对比选择，不要静默覆盖
- 连接断开：顶部 Banner `连接已断开，正在重连…`
- 重连成功：Banner 变为成功态，3s 后消失

## 1.9 权限

- 无权限的**功能入口隐藏**，不是禁用（禁用会让用户反复尝试）
- 但如果是**升级可获得**的功能，则禁用 + Tooltip 说明如何解锁
- 无权限的页面直接 404，不暴露存在性
- 操作被拒时用 InfoBar 说明原因和申请途径

## 1.10 引导与首次使用

- 首次使用用**空状态内的说明 + 一个主按钮**，不做多步引导弹窗
- 需要多步的用 Checklist（可折叠，右下角，完成后自动消失）
- 不使用全屏遮罩式引导（用户会立刻关掉）
- 功能提示（Tooltip/气泡）最多同时一个，且每个用户只显示一次

---

# 二、键盘

## 2.1 全局

| 键 | 行为 |
|---|---|
| `Tab` / `Shift+Tab` | 焦点前进 / 后退 |
| `Enter` | 激活焦点元素；在表单中提交 |
| `Space` | 激活按钮 / 切换 CheckBox |
| `Esc` | 关闭最上层浮层；无浮层时清除当前选择 |
| `Ctrl/Cmd + K` | 打开命令面板 |
| `Ctrl/Cmd + S` | 保存 |
| `Ctrl/Cmd + Z` / `Shift+Z` | 撤销 / 重做 |
| `Ctrl/Cmd + F` | 页内搜索 |
| `?` | 快捷键帮助 |

横向标签栏：左右键按阅读方向循环切换，`Home` / `End` 到首尾，跳过禁用和带 `hidden` 的项。`Tab` 从选中标签进入面板，`Shift+Tab` 返回。不拦截系统组合键。自动激活适用于本地已有面板；远程加载的内容应另做手动激活，避免每次移动焦点都发请求。

可交互评分组用 `radiogroup` / `radio`：方向键按阅读方向循环并立即选择，`Home` / `End` 到最低分和最高分。只有选中的星（0 分时为第一颗）进入 Tab 顺序。带 `data-cb-rating-clear` 时，`Delete` / `Backspace` 或再次激活已选星清零；鼠标悬停只做临时预览。

可交互日历用 roving tabindex：初始及月份按钮切换后，选中日（没有选中时为今天或本月第一个可用日）是 Tab 停靠点；方向键移动后停靠点跟随当前焦点日，其余日期 `tabIndex=-1`。方向键按天或周移动，`Home` / `End` 到本周内首个 / 最后一个可用日（不越出本周），`PageUp` / `PageDown` 换月，加 Shift 换年；跳过禁用日期。方向键只移动焦点，`Enter` 或空格选择，`aria-pressed` 跟随选中日期。

可调整分隔条用可聚焦的 `role="separator"`，`aria-orientation="vertical"`，`aria-valuenow` / `min` / `max` 跟随脚本接管的起始窗格宽度。左右方向键按阅读方向调整 8px，加 Shift 调整 32px；双击复位。指针拖动期间只更新宽度和拖动样式，松开且宽度有变才派发 `cobalt:resize`；取消或失焦恢复原宽。后窗格必须已经可伸缩，脚本不改写它的内联尺寸。

## 2.2 列表 / 表格

有序列表的拖动排序要有不依赖拖动的操作。每行提供带项目名的“上移 / 下移”按钮，既能点按，也能用 Tab 定位后按 Enter 或空格。移动后焦点跟着该按钮；到达首尾用 `aria-disabled="true"` 标记边界并由脚本阻止继续移动。只在顺序实际改变后，用 `role="status"` 提示项目名、新位次和总数，不播报鼠标途经的每个位置。

普通表格保留原生 Tab 顺序，空格键切换焦点所在的复选框。下面是应用自行实现完整交互式网格时的键盘约定，不要只给普通表格加 `role="grid"`。

| 键 | 行为 |
|---|---|
| `↑` `↓` | 移动选中行 |
| `←` `→` | 移动选中列（表格） |
| `Home` / `End` | 首 / 末行 |
| `PageUp` / `PageDown` | 翻页 |
| `Space` | 切换选中 |
| `Shift + ↑/↓` | 范围选择 |
| `Ctrl/Cmd + A` | 全选 |
| `Enter` | 打开 / 进入编辑 |
| `F2` | 进入编辑 |
| `Delete` | 删除选中 |
| `Ctrl/Cmd + C` | 复制 |

## 2.3 树 / 折叠

原生 `details` 的 `summary` 通过 Enter / 空格展开和收起。下列方向键约定只适用于自定义树控件。

| 键 | 行为 |
|---|---|
| `←` | 收起当前节点，或跳到父节点 |
| `→` | 展开当前节点，或跳到第一个子节点 |
| `Home` / `End` | 首 / 末可见节点 |
| `*` | 展开同级全部 |

## 2.4 焦点管理规则

- 弹层打开：焦点移入弹层的第一个可聚焦元素。破坏性确认**要求输入资源名时落确认输入框**（没有输入框时落「取消」，不落主按钮）
- 弹层关闭：焦点返回触发它的元素；**触发元素已被移除时**（删除成功后），交给一个稳定控件（页面标题 `tabindex="-1"`），不要落到 `body`
- 仅模态弹层需要禁用背景并限制焦点。非模态菜单允许 Tab / Shift+Tab 按文档顺序离开，失焦时收起，不抢回焦点。
- 在菜单触发按钮按 ↓ 打开并聚焦首项，↑ 从末项打开。菜单内 ↑ / ↓ 循环，Home / End 到首尾，Enter 或空格激活，Esc 关闭并返回触发按钮。关闭后不接管页面快捷键。
- 提示条关闭时，如果焦点原本在条内，依次尝试同组下一条、上一条和指定的稳定位置。程序关闭其他提示条时不要移动用户焦点。
- 元素被移除时：焦点移到逻辑上的相邻元素，不要丢到 `body`
- 页面切换时焦点移到页面主标题（`h1`，加 `tabindex="-1"`）

---

# 三、文案与术语

## 3.1 术语表

**同一概念全产品必须同一个词。** 这是统一感最强的来源，比配色重要。

| 概念 | 统一用词 | 禁止 |
|---|---|---|
| 用户创建的资源集合 | **项目** | 工程、空间、工作区、仓库 |
| 一次代码变更 | **提交** | commit、版本 |
| 一次部署动作 | **部署** | 发布、上线、release |
| 一个部署的标识 | **修订** | 版本号、revision |
| 可复用的配置集合 | **环境** | 阶段、stage |
| 长时运行的任务 | **任务** | 作业、job |
| 一次性执行记录 | **运行** | 执行、build |
| 用户可配置的键值 | **环境变量** | 配置项、参数 |
| 密钥类凭据 | **密钥** | secret、token（除非确指 token） |

**建立术语表的时机**：写第一个组件之前。之后每加一个概念就登记。

## 3.2 错误信息公式

```
[发生了什么] + [为什么] + [怎么办]
```

| ❌ | ✅ |
|---|---|
| 操作失败 | 部署失败：镜像 `v1.2` 在仓库中不存在。请检查标签拼写，或先推送该镜像。 |
| 网络错误 | 无法连接到服务器。请检查网络，然后重试。 |
| 参数错误 | 端口必须是 1024–65535 之间的数字。 |
| 无权限 | 你没有部署权限。请联系项目管理员授予 Deployer 角色。 |
| 系统繁忙 | 服务器当前负载过高，请求已排队。通常 30 秒内完成。 |

规则：
- 不暴露堆栈、错误码给终端用户（放日志，或折叠在「详情」里）
- 不用「请稍后重试」这种没有信息量的话
- 不用感叹号
- 不用「您」
- 中文用全角标点

## 3.3 按钮文案

| 场景 | 写法 |
|---|---|
| 保存 | `保存`（不是「提交」「确定」） |
| 创建 | `创建项目`（动词 + 对象） |
| 删除 | `删除`（单个）/ `删除 12 项`（批量） |
| 危险确认 | `删除项目`（重复对象名） |
| 取消 | `取消`（永远不要「否」「返回」） |
| 关闭 | `关闭`（对话框）/ `完成`（流程结束） |

**永远不用「确定」/「是」/「否」**——它们不传达动作。

## 3.4 数字、日期、单位

| 类型 | 格式 | 例子 |
|---|---|---|
| 计数 | 千分位 | `1,284,930` |
| 大数（中文） | 万 / 亿 | `128.5 万` · `1.2 亿` |
| 大数（英文/技术） | k / M / G | `1.28M` · `12.4k` |
| 百分比 | 一位小数，除非 < 0.1% | `0.02%` · `12.4%` |
| 耗时 | 自适应单位 | `340ms` · `1.24s` · `2m 18s` · `1h 04m` |
| 日期 | `YYYY-MM-DD` | `2026-09-21` |
| 时间 | `HH:mm:ss` | `14:43:44` |
| 日期时间 | 相对优先 | `3 分钟前` · 悬停显示 `2026-09-21 14:43:44` |
| 文件大小 | 1024 进制 | `1.2 MB` · `340 KB` |
| 端口 | 纯数字 | `8080` |
| 时区 | 跟随浏览器，可在设置中固定 | — |

**所有数字列右对齐 + `tabular-nums`。**

## 3.5 时间显示

| 距今 | 显示 |
|---|---|
| < 1 分钟 | `刚刚` |
| < 1 小时 | `N 分钟前` |
| < 24 小时 | `N 小时前` |
| < 7 天 | `N 天前` |
| ≥ 7 天 | `2026-09-21` |

悬停 Tooltip 永远显示精确时间。

---

# 四、无障碍

## 4.1 对比度矩阵

| 组合 | 亮色 | 暗色 | 要求 |
|---|---|---|---|
| `text-fill-primary` / `solid-background-base` | 15.8:1 | 16.3:1 | ✅ AAA |
| `text-fill-secondary` / `solid-background-base` | 5.7:1 | 10.5:1 | ✅ AA |
| `text-fill-tertiary` / `solid-background-base` | 4.8:1 | 5.7:1 | ✅ AA |
| `text-fill-tertiary` / `card-background-default` | 4.9:1 | 5.3:1 | ✅ AA |
| `text-on-accent-primary` / `accent-fill-default` | 6.3:1 | 11.7:1 | ✅ AA |
| `accent-text-primary` / `solid-background-base` | 9.0:1 | 12.2:1 | ✅ AAA |
| `system-critical` / `system-critical-background` | 4.8:1 | 6.6:1 | ✅ AA |
| `system-success` / `system-success-background` | 4.8:1 | 5.6:1 | ✅ AA |

> 这些数字由检查 76 对账（用 `contrast.py` 现算）。

正文优先用 `text-fill-primary`。跨月日期等辅助小字可用 `text-fill-tertiary`，仍须达到 4.5:1；更换背景后按透明度重新合成计算。禁用态用 `text-fill-disabled`，不要把必要说明放在禁用控件里。

## 4.2 键盘可达性清单

每个组件上线前用 Tab 走查：

- [ ] 可 Tab 到达
- [ ] 焦点在正常和强制配色下均可见，且不会被滚动容器裁切
- [ ] 焦点顺序符合视觉顺序
- [ ] `Enter` / `Space` 可激活
- [ ] `Esc` 可退出（如适用）
- [ ] 弹层焦点陷阱正确
- [ ] 关闭后焦点返回触发元素

## 4.3 屏幕阅读器

| 组件 | 要求 |
|---|---|
| 图标按钮 | 必须有 `aria-label` |
| 状态点 | 必须有文字，或 `aria-label` |
| 表格 | `<th scope="col">`；排序用 `aria-sort`，普通表格用有名称的原生复选框，不在行上写 `aria-selected` |
| 列表与折叠树 | 当前项用 `aria-current="true"`；`details` / `summary` 自带展开语义，只有完整的自定义树控件才用 `tree` / `treeitem` |
| 标签页 | `tablist` 有名称，`tab` 和 `tabpanel` 通过 `aria-controls` / `aria-labelledby` 互指，只有选中项进 Tab 顺序，其他面板用 `hidden` |
| 对话框 | `role="dialog"` / `aria-modal="true"` / `aria-labelledby` |
| Toast | `role="status"` `aria-live="polite"`；错误用 `role="alert"` `assertive` |
| 加载 | `aria-busy="true"` + `aria-live="polite"` 播报 |
| 进度 | `role="progressbar"` + `aria-valuenow/min/max` |
| 折叠 | `aria-expanded` |
| 装饰性图标 | `aria-hidden="true"` —— 字体私用区字形（`&#xE…;`）会进可访问名 |
| 分段控件 | 没有对应面板时用 `aria-pressed`，别套 `role="tablist"`（那要求 tabpanel） |
| 表单说明 / 错误 | 文本加 `id`，输入框 `aria-describedby`；出错时 `aria-invalid="true"` |
| 命令面板 | listbox 只放 option / group；分组 `role="group"` + 名字；空结果 `role="status"` |
| 菜单 | 触发按钮有 `aria-haspopup="menu"`、`aria-expanded` 和 `aria-controls`，菜单通过 `aria-labelledby` 引用按钮。展开后只有一个可用项 `tabindex="0"` |
| 提示条 | 仅消息正文使用 `role="status"` 或紧急时使用 `role="alert"`；操作放在播报区外，关闭按钮名称应能区分每条消息 |
| 滑块 | `label` 标出名称和单位，`input type="range"` 提供范围、步长与当前值；不重复设置角色或值属性。方向键按 `step` 调整，Home / End 到两端 |
| 评分 | 带名称的 `radiogroup`；每颗星是原生按钮上的 `radio`，只有选中的星 `aria-checked="true"`。只读组保留原生 `disabled` |
| 日历 | 每个日期都有完整年月日，跨月跨年也不省略；今天用 `aria-current="date"`，本月选择用 `aria-pressed`；可交互时只用 roving tabindex，方向键与 Enter / 空格分开焦点和选择 |
| 分隔条 | 可调整时用可聚焦的 `role="separator"`，`aria-orientation="vertical"` 和 `aria-valuenow/min/max` 表示当前宽度；拖动与键盘调整共享同一套范围约束 |

**动态内容播报**：搜索结果数量、保存状态、Toast 内容都需要 `aria-live`。不要给整个页面加 `aria-live`。

## 4.4 动效与视觉

- `prefers-reduced-motion: reduce` 时过渡时长和延迟归零；清理逻辑不能只依赖 `transitionend`
- `prefers-contrast: more` 时控件、卡片与分隔线描边转 `currentColor`，移除层级阴影
- `forced-colors: active` 时单独检查焦点轮廓、原生勾选、开关圆点、选中标记和进度填充，不依赖阴影
- 不用纯颜色传达信息：状态点配文字、折线配线型、图表提供数据表视图
- 文字放大到 200% 时布局不破坏（不用固定高度容器装文本）

---

# 五、工程落地

## 5.1 CSS 结构

```css
/* 1. tokens.css —— 变量，唯一事实来源的产物 */
@import "./tokens.css";

/* 2. components.css —— 组件外观（库自带，不用自己写） */
@import "./components.css";

/* 3. base —— 你自己的重置与全局（少量） */
/* 4. utilities —— 少量工具类 */
```

> 只引 `tokens.css` 会得到一堆变量和没有任何样式的元素 ——
> 组件规则全在 `components.css` 里。想引一个文件就用 `dist/cobalt.css`。

用 `@layer` 明确优先级：

```css
@layer tokens, base, components, utilities, overrides;
```

**产品级覆盖只放在 `overrides` 层**，且必须登记原因。

## 5.2 目录结构

```
cobalt/
├── SPEC.md              基础规范
├── COMPONENTS.md        组件规格
├── PATTERNS.md          模式与约定
├── tokens.json          唯一事实来源（手写：数值）
├── names.json           手写：WinUI 资源名 → CSS 变量名
├── adapt.py             平台适配器（生成 tokens.css 等）
├── preview.html         组件可视化预览
├── verify.html          生成产物验证
└── dist/                生成产物，禁止手改
    ├── cobalt.css         单文件版（tokens + components）
    ├── tokens.d.ts
    ├── tailwind.config.js
    ├── figma-variables.json
    ├── umg-tokens.json
    └── theme-*.json
```

构建：

```bash
python cobalt.py build                     # 全部生成（推荐，零依赖）
python cobalt.py build --accent '#0078D4'  # 换强调色种子
python cobalt.py check                     # 校验 + 检查产物同步
```

**只有 `tokens.json` 与 `names.json` 是手写的。** 其余全部由 `extract_core.py` + `adapt.py` 生成，改产物会在下次构建时被覆盖。

## 5.3 Tailwind 映射

```js
// 完整映射由 python cobalt.py build 生成 → dist/tailwind.config.js
// 不要从文档手抄：生成物跟着 tokens.json 走，抄下来的这份一定会过期。
// 形状（节选，只示意结构）：
export default {
  theme: {
    extend: {
      colors: {
        accent: {
          DEFAULT: 'var(--accent-fill-default)',
          // + secondary / tertiary / subtle / text / on-accent
        },
        text: {
          primary: 'var(--text-fill-primary)',
          // + secondary / tertiary / disabled
        },
        // + control / card / surface / elevated / subtle / divider / system-*
      },
    },
  },
};
```

**Tailwind 只映射到 CSS 变量，不写死色值**——否则主题切换失效。

## 5.4 TS 类型

```ts
// 由 tokens.json 生成
export const tokens = {
  accentFillDefault: 'var(--accent-fill-default)',
  // …
} as const;

export type Density = 'compact' | 'default' | 'spacious';
export type Theme = 'light' | 'dark' | 'system';
export type ControlSize = 'sm' | 'md' | 'lg';

export const breakpoints = { sm: 0, md: 640, lg: 1024, xl: 1440, xxl: 1920 } as const;
```

## 5.5 主题与密度初始化

```ts
export function initCobalt(opts: { theme?: Theme; density?: Density } = {}) {
  const root = document.documentElement;

  const applyTheme = (t: Theme) => {
    if (t === 'system') root.removeAttribute('data-theme');
    else root.setAttribute('data-theme', t);
  };

  applyTheme(opts.theme ?? 'system');
  if (opts.density) root.setAttribute('data-density', opts.density);

  // 阻止主题切换时的闪烁
  root.style.colorScheme = '';
}
```

在 `<head>` 内联执行，避免首屏闪烁：

```html
<script>
  (function () {
    var t = localStorage.getItem('cobalt-theme') || 'system';
    var d = localStorage.getItem('cobalt-density') || 'default';
    if (t !== 'system') document.documentElement.setAttribute('data-theme', t);
    document.documentElement.setAttribute('data-density', d);
  })();
</script>
```

## 5.6 组件 API 约定

所有组件统一：

```tsx
interface CommonProps {
  size?: 'sm' | 'md' | 'lg';      // 映射到控制高度
  disabled?: boolean;
  loading?: boolean;
  className?: string;
  'data-testid'?: string;
}
```

- 用 `className` 透传，不做 `style` 对象 API（会绕过 token）
- 事件用原生名（`onClick` / `onChange`），不发明 `onValueChange`
- 受控与非受控都支持，但同一组件内不混用

## 5.7 质量门禁

CI 里跑：

| 检查 | 规则 |
|---|---|
| 禁止硬编码色值 | 正则 `#[0-9a-fA-F]{3,8}` 与 `rgba?\(` 出现在组件样式中即失败（tokens.css 除外） |
| 禁止 `transition: all` | — |
| 禁止 `outline: none` 无替代 | 后面必须跟 `box-shadow` |
| 禁止字重 500/700 | 只允许 400 / 600 |
| 禁止圆角超 8px | 除 Chip 与圆形 |
| 禁止行内 `style` 设色 | — |
| 对比度检查 | 语义色对自动跑对比度断言 |
| 视觉回归 | `browser_audit.mjs` 的渲染断言（读 `getComputedStyle`，**不截图**） |

## 5.8 版本与变更

- 遵循 SemVer
- Token **新增** → minor；**改名或删除** → major
- 组件新增 prop → minor；**删除 prop 或改默认值** → major
- 每个版本附迁移说明，明确列出改名映射
- 弃用：先标记 `deprecated` 一个 minor，再在下一个 major 移除

---

# 六、走查清单

新页面提交前逐项确认。

## 视觉

- [ ] 颜色全部来自 token，无硬编码
- [ ] 字号取自 Type Ramp 的 8 档
- [ ] 字重只有 400 / 600
- [ ] 间距取自 4px 阶梯
- [ ] 圆角只有 4（控件）/ 8（浮层）
- [ ] 控件无阴影
- [ ] 阴影是两段式
- [ ] 数字用等宽 + tabular-nums，右对齐
- [ ] 图标颜色跟随 `currentColor`

## 交互

- [ ] 状态按 `SPEC.md` §4.2 的分类表来（按钮类五态；输入类没有 Pressed；
      只读展示只有 Rest / Focus）
- [ ] 悬停 100ms，按下 50ms
- [ ] 进入用 decelerate，离开用 accelerate
- [ ] 无 `transition: all`
- [ ] 加载指示器延迟 300ms
- [ ] 空 / 加载 / 错误三态同尺寸

## 无障碍

- [ ] Tab 走一遍，焦点环全部可见
- [ ] 焦点顺序符合视觉顺序
- [ ] 图标按钮有 `aria-label`
- [ ] 状态不只靠颜色
- [ ] 弹层焦点陷阱 + 焦点返回
- [ ] 对比度达标
- [ ] `prefers-reduced-motion` 生效

## 文案

- [ ] 术语符合术语表
- [ ] 按钮用动词，不用「确定」
- [ ] 错误信息含原因 + 怎么办
- [ ] 空状态文案区分四种类型
- [ ] 数字格式符合规范

## 工程

- [ ] 无硬编码色值
- [ ] 密度变量生效（compact 下不破版）
- [ ] 暗色主题正常
- [ ] 高对比度模式正常
- [ ] 200% 缩放不破版
