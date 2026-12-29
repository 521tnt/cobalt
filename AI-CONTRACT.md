# Cobalt · AI 协作约束

> 本文件由 **Cobalt 设计系统**拥有，描述的是"写界面时必须遵守什么"。
> 它**不是**项目级配置。项目自己的 `AGENTS.md` / `CLAUDE.md` / `.cursorrules` 属于项目，
> 需要时把 `integrations/ai-snippet.md` 里那几行粘进去即可。

---

## 零、先读这一条，它决定了后面所有事

**Cobalt 是一个组件库，不是一套"怎么写样式"的规范。**

```html
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="components.css">
```

然后你这样写界面：

```html
<button class="cb-btn cb-btn--accent">保存</button>
<div class="cb-card"><div class="cb-card-head">标题</div>…</div>
<div class="cb-datagrid"><table>…</table></div>
<span class="cb-status cb-status--ok">运行中</span>
```

**没有一行样式。** 按钮的颜色、圆角、阴影、悬停、焦点、禁用态，全在
`components.css` 里，已经写好了。

### 你要做的判断只有一个

| 情况 | 做法 |
|---|---|
| `components.css` 里有这个组件 | **直接用它**，只用类名，不写任何样式 |
| 没有，但可以拼出来 | **组合已有组件**（如 `cb-card` + `cb-stat`） |
| 真的没有 | 才写样式，且**只能用 token**，并告诉我缺什么 |

**绝大多数情况下你的答案是第一种。** 全库有 217 个类和 40+ 组件类型，
覆盖按钮、输入、表单、列表、表格、卡片、对话框、抽屉、提示、导航、图表容器等。

### 为什么这条最重要

以前这套东西是"规范 + 模板"，你要照着写 CSS —— 于是每个页面都是手写的，
每次手写都可能写错，错了只能靠 linter 事后抓。

现在是"组件库"：**样式不在你的控制范围内，所以也不可能写错。**

> 已经有一个验证过的对比：
> 同一份「服务监控」页面，手写版有 **120 个样式声明**（其中 40 处是颜色/圆角/阴影这类组件外观），
> 组件库版只有 **3 个声明**（全部是栅格和间距），**组件外观 0 处**。
> 见 `examples/monitor.html` 与本文档末尾的验收数字。

---

## 零点五、这个设计系统不需要任何工具链

`tokens.css` 和 `components.css` 都是**完整的、已提交的产物**。
不管你的项目是 Python / Go / Rust / PHP / C# / Java / Ruby / 纯静态 HTML，都一样——
`<link>` 两个文件就行，**不需要 npm、不需要构建、不需要任何运行时**。

`tokens.json` 是给工具消费的（Tailwind 配置、Figma 变量、平台专用产物）。
只有当你想改 token 或组件库时才需要重新生成——那一步可以用 Python、Node，或者任何语言，
甚至手改 CSS。

**不要因为这套规范而给项目引入 Node 依赖。**

---

## 一、动手前读什么

**第一步永远是查组件库**，不是查规范。

```bash
# 组件库里有什么类？
grep -o '\.cb-[a-z0-9-]*' components.css | sort -u
```

或者直接看 `COMPONENTS.md` 的目录（每个组件都标了对应的类名）。

| 任务 | 读什么 |
|---|---|
| **任何界面** | **先看 `components.css` 有没有现成组件** |
| 想知道某个组件怎么用 | `COMPONENTS.md` 对应那一条（含 HTML 结构） |
| 拼装完整页面 | `examples/monitor.html`（组件库版，零手写样式） |
| 新建页面 / 布局 | `SPEC.md` §3.4 布局栅格、§6 层级与材质 |
| 颜色 / 主题 | `SPEC.md` §1 颜色、§8 主题 |
| 表单 / 校验 / 提交 | `PATTERNS.md` §1.1 表单 |
| 列表 / 筛选 / 批量操作 | `PATTERNS.md` §1.2–1.4 |
| 空态 / 加载 / 错误 | `COMPONENTS.md` B10、C5、C7 |
| 文案 / 报错信息 | `PATTERNS.md` §3 文案与术语 |
| 图表 | `COMPONENTS.md` §E 数据可视化 |
| 键盘 / 无障碍 | `PATTERNS.md` §2、§4 |
| 动效 | `SPEC.md` §5.2 动效模式库 |
| **组件库里真的没有** | `RECIPES.md`（兜底模板），且只能用 token |
| 换强调色 | `SPEC.md` §1.1，改 `tokens.json` 后重新生成 |

**优先级：用组件 > 组合组件 > 兜底模板 > 自己写（最后手段）。**

真的需要写样式时：颜色、间距、尺寸、圆角、阴影一律引用 CSS 变量，例如
`var(--accent-fill-default)`、`var(--space-4)`、`var(--corner-control)`。

---

## 二、十条硬约束

1. **禁止硬编码颜色。**
   不写 `#005FB8`、`rgb(...)`、`rgba(...)`。用 `var(--accent-fill-default)`、`var(--text-fill-primary)`。

2. **禁止 `transition: all`。**
   明确列出属性：`transition: background-color var(--duration-faster) var(--curve-easy-ease)`。

3. **字重只有 400 和 600。**
   不写 500、700、`bold`；Tailwind 里不用 `font-medium` / `font-bold`。

4. **禁止 `outline: none` 而不给焦点替代。**
   独立控件默认用 `box-shadow: var(--focus-ring)`（1px 内圈 + 2px 外圈）。行式控件可用内圈，强制配色时保留基础层的系统色轮廓。

5. **圆角上限 8px。**
   控件 `var(--corner-control)`（4px），浮层 `var(--corner-overlay)`（8px）。
   例外：Chip、头像、徽章、开关轨道。

6. **控件边框的底边更深。**
   `border-bottom-color: var(--control-stroke-secondary)`。这给了 Fluent 控件特有的下沉感。

7. **输入框聚焦只改底边。**
   底边变 2px 强调色 + 背景变 `var(--control-fill-input-active)`，**其余三边不动**。
   不要做成四边描边。强制配色下的系统焦点轮廓是例外，不要清除。

8. **按钮字重是 400，不是 600。**
   很多仿 Fluent 的都把按钮加粗了，一看就不对。

9. **数字列右对齐 + `tabular-nums`。**
   所有数字、ID、时间戳、金额。

10. **状态按控件类型来，不是所有控件都五态。**（详见 `SPEC.md` §4.2）
    按钮类：Rest / Hover / Pressed / Focus / Disabled 全都要。
    输入类：**没有 Pressed**（点了是聚焦，不是按下）。
    只读展示：只有 Rest / Focus，**没有 Disabled / Hover**。
    硬凑出来的状态是假反馈。
    Hover 用 `var(--duration-faster)`（100ms），Pressed 用 `var(--duration-ultra-fast)`（50ms）。

---

## 三、视觉签名

这几处做到位，界面一眼就是 Cobalt：

1. **焦点环**：常规双圈，强制配色用系统轮廓。用 Tab 走一遍，必须处处可见。
2. **导航 / 列表选中**：`var(--subtle-fill-secondary)` + **左侧 3×16 强调色胶囊**（圆角 1.5px，垂直居中）。
3. **两段式阴影**：`var(--shadow-flyout)` 本身就是「大范围柔和 + 2px 贴边」。不要自己写单段阴影。
4. **控件无阴影**：按钮、输入框、标签一律不加阴影。只有 e3 以上浮层才有。
5. **海拔靠背景+描边表达**：见 `SPEC.md` §6.1 的 e0–e7 表。
6. **信息层级靠颜色不靠字号**：弱化用 `var(--text-fill-secondary)`，不要缩小字号。

---

## 四、主题与密度（强制）

任何页面都必须同时支持：

```html
<html data-theme="light">     <!-- 或 dark；不写则跟随系统 -->
<html data-density="compact"> <!-- 或 default / spacious；不写则 default -->
```

- 高度用 `var(--control-height)` / `var(--list-item-height)`，**不要写死 `height: 32px`**
- 水平内边距用 `var(--density-padding-x)`
- 页面内边距用 `var(--density-page-padding)`
- 字号用 `var(--density-font-size)` 或 `var(--font-size-*)`

写死尺寸会让密度切换失效。

首屏防闪烁，在 `<head>` 内联执行（纯 JS，无需构建）：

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

服务端渲染时直接输出属性即可，不依赖这段脚本。

---

## 五、Token 不够用时

**不要自己造值。** 按顺序：

1. 先在 `tokens.json` 里找语义匹配的
2. 没有 → 在 `tokens.json` 对应分组**新增一个 token**，命名遵守 `SPEC.md` §9.1
3. 重新生成 `tokens.css`（`python cobalt.py build`；没有工具链就用任意语言的脚本，别手改 —— 下次生成会被覆盖）
4. 用新 token

临时造值会在下次重构时变成技术债。

---

## 六、交付前自查

**工具链是可选的，但自查是必须的。**

如果你有 Python（macOS / Linux 通常自带）：

```bash
python cobalt.py lint <你的目录>
```

如果你在 Node 项目里：

```bash
node lint.mjs <你的目录>
```
**如果两者都不可用，就人工过一遍这份清单：**

```
[ ] 全文搜索 "#" —— 没有硬编码色值（tokens.css 除外）
[ ] 全文搜索 "transition: all" —— 没有
[ ] 全文搜索 "font-weight" —— 只有 400 / 600
[ ] 全文搜索 "outline: none" —— 每一处都有替代焦点提示，强制配色下仍有轮廓
[ ] 全文搜索 "border-radius" —— 没有超过 8px（Chip / 头像除外）
[ ] Tab 键走一遍 —— 焦点环处处可见
[ ] 切换内容面板才用 tablist；每个 tab 和 tabpanel 用 ID 双向关联，筛选按钮用 aria-pressed
[ ] 当前项用 aria-current，普通表格用原生复选框；不要用 aria-selected 标示失败或当前服务
[ ] 拖动排序同时提供点按和键盘入口；取消后顺序不变，移动后焦点跟随原操作按钮
[ ] 非模态菜单能用 Tab 移出，Esc 回到触发按钮；提示条的关闭和操作按钮不放进消息播报区域
[ ] 可交互评分用带名称的 radiogroup / radio，方向键和 Home / End 可改分；只读组保留禁用星
[ ] 可交互日历用方向键移动焦点、Enter / 空格选日，跨月按钮与禁用日期可达；DatePicker 弹出由应用接管
[ ] 可调整分隔条用可聚焦的 role="separator" 和 aria-valuenow；同一单行 flex 容器只放一个，后窗格已可伸缩；方向键 8px、Shift 32px
[ ] 切 data-density="compact" —— 不破版
[ ] 切 data-theme="dark" —— 正常
[ ] 缩放到 200% —— 不破版
[ ] 空 / 加载 / 错误三态都实现，且尺寸一致
[ ] 按钮用动词，没有「确定」
[ ] 图标按钮都有 aria-label
```

---

## 七、跳过检查

确实需要偏离时，用行内指令并**写明理由**：

```css
/* 单行 */
/* cobalt-ignore-next-line no-hardcoded-color -- Mica 材质演示，渐变必须用实色 */
background: linear-gradient(135deg, #1b3a5c, #0e2233);

/* 多行声明（渐变、多层阴影等）用区间 */
/* cobalt-ignore-start no-hardcoded-color -- 模拟桌面壁纸，不属于设计 token */
background:
  radial-gradient(120% 90% at 12% 8%, rgba(0,120,212,.45), transparent 60%),
  linear-gradient(150deg, #1b3a5c, #0e2233 55%, #16324a);
/* cobalt-ignore-end */
```

| 指令 | 作用 |
|---|---|
| `cobalt-ignore-next-line [rule]` | 忽略下一行（或只忽略指定规则） |
| `cobalt-ignore [rule]` | 忽略本行 |
| `cobalt-ignore-start [rule...]` … `cobalt-ignore-end` | 忽略一段区间，可指定多条规则 |
| `cobalt-ignore-file [rule]` | 忽略整个文件的某条规则（**慎用**） |

**忽略必须带 `-- 理由`。** 没有理由的忽略在 code review 时应被要求补上。
同一处反复忽略同一规则 → 说明规范有缺口 → 去改 `tokens.json`，而不是到处加 ignore。

---

## 八、禁止清单

- 硬编码颜色、间距、字号、圆角、阴影
- `transition: all`
- 字重 500 / 700
- `outline: none` 无替代
- 圆角 > 8px（Chip、头像、徽章、开关轨道除外）
- 按钮加阴影
- 单段阴影
- 第二个强调色
- 彩色图标（必须跟随 `currentColor`）
- 行内 `style` 设置颜色
- 自造 token 值
- 用缩小字号来表达层级弱化
- **为了用这套规范而给项目引入 Node / npm 依赖**

---

## 九、规范和你的判断冲突时

规范优先。如果你确信规范有问题：

1. 先按规范实现
2. 在交付说明里指出具体冲突点和理由
3. 由人决定是否修改 `tokens.json` 或规范文档

**不要静默偏离。** 静默偏离让规范失去权威，且没人知道为什么这个页面长得不一样。
