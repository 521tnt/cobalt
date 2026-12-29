# Cobalt · 组件规格

标注说明：**【Fluent】** = 照搬 WinUI 3 既定规格；**【Cobalt】** = 本语言自定。

所有高度 / 内边距 / 字号均引用密度变量，切换 `data-density` 自动生效。

---

# A. 输入

## A1 Button 【Fluent】

```
高度 var(--control-height) · 圆角 4 · 内边距 0 var(--density-padding-x)
字号 var(--density-font-size) · 字重 400
边框 1px control-stroke-default，底边 1px control-stroke-secondary
```

| 变体 | 默认 | 悬停 | 按下 |
|---|---|---|---|
| Standard | `control-fill-default` | `control-fill-secondary` | `control-fill-tertiary` |
| **Accent** | `accent-fill-default` + `text-on-accent-primary` | `accent-fill-secondary` | `accent-fill-tertiary` |
| Subtle | 透明 | `subtle-fill-secondary` | `subtle-fill-tertiary` |

Accent 按钮边框用 `control-stroke-on-accent-default`，底边用 `control-stroke-on-accent-secondary`。

**按钮字重是 400，不是 600。** 这是最常被做错的一处。

默认密度下最小高度：`sm` 24 / `md` 32 / `lg` 40。普通字号下图标按钮为方形；文字放大时允许控件增高，不裁切文字。

## A2 TextBox 【Fluent】

```
高度 var(--control-height) · 圆角 4 · 内边距 0 6px 0 10px
背景 control-fill-default · 边框 1px，底边 secondary
placeholder text-fill-secondary
```

| 状态 | 变化 |
|---|---|
| 悬停 | 背景 `control-fill-secondary` |
| **聚焦** | 背景 `control-fill-input-active`，**底边变 2px 强调色，其余三边仍 1px** |
| 错误 | 底边 `system-critical`（2px 当聚焦时） |
| 禁用 | 背景 `control-fill-disabled`，文字 `text-fill-disabled` |

> **聚焦时只有底边变强调色并加粗到 2px。** 不要做成四边描边——这是最容易做错的地方。

**多行输入不另起一套类名**：直接给 `<textarea>` 加上 `.cb-textbox`，
悬停 / 聚焦 / 错误 / 禁用四态全部继承，不用维护第二份状态规则。

```html
<textarea class="cb-textbox" rows="3"></textarea>
```

```
最小高 64 · 内边距 8 10 · resize: vertical（右下角手柄由浏览器提供）
行高跟随 --line-height-body
```

> 早先这里写的是一堆具体数值，但 CSS 里**没有任何 textarea 规则** ——
> 照字面理解去写多行输入的人，拿到的是一个 32px 高、被裁掉的框。

## A3 ComboBox 【Fluent】

```
高度 var(--control-height) · 圆角 4 · 内边距 0 6px 0 10px
背景 control-fill-default · 边框同 Button
右侧 ChevronDown 12px，颜色 text-fill-secondary
下拉面板：圆角 8，亚克力底，shadow-flyout，内边距 4
选项高 32，圆角 4，悬停 subtle-fill-secondary
```

## A4 CheckBox 【Fluent】

```
方框 20×20 · 圆角 4
未选 背景 control-fill-default，边框 1px control-stroke-secondary
已选 背景 accent-fill-default，无边框，对勾 12px / 描边 1.5 / text-on-accent-primary
半选 背景 accent-fill-default，居中横线 10×2；强制配色恢复浏览器原生标记
标签 14px，与方框间距 8px
```

半选设置原生 `input.indeterminate` 属性，不是 HTML 属性。它只表示一部分行已选，不是第三种提交值。表格配方用 16px 的 `.cb-checkbox--sm`，半选与普通尺寸使用同一横线。

## A5 RadioButton 【Fluent】

```
圆形 20×20
未选 透明底，边框 1px control-stroke-secondary
已选 边框 accent-fill-default，内部圆点 10px accent-fill-default
标签间距 8px
```

## A6 ToggleSwitch 【Fluent】

```
轨道 40×20 胶囊
关闭 背景 control-fill-secondary，边框 1px control-stroke-secondary，滑块 text-fill-secondary
开启 背景 accent-fill-default，无边框，滑块 text-on-accent-primary
滑块 12px 圆形，距边 4px
过渡 transform 150ms easy-ease
```

## A7 Slider 【Cobalt】

可操作滑块用原生 `input[type="range"]`，不需要 JS。推荐让可见标签包住输入框，复制多个实例也不必分配 `id`：

```html
<label class="cb-slider">部署比例（%）
  <input type="range" name="rollout" min="0" max="100" step="1" value="62">
</label>
```

已有表单布局时，直接给输入框加类名，标签的 `for` 指向唯一的 `id`：

```html
<label for="offsetMs">时间偏移（毫秒）</label>
<input class="cb-slider" type="range" id="offsetMs" name="offsetMs" min="-20" max="20" step="5" value="-5">
```

- 默认宽 220px，不超过容器宽度；输入区高度跟随 `--control-height`。强调色取 `--accent-fill-default`，轨道和滑块由浏览器绘制，系统强制配色时保留原生外观。
- 拖动、点轨道、触摸和键盘由浏览器处理。方向键按 `step` 微调，Home / End 到两端；翻页键步幅由浏览器决定。
- `name` 用于提交，`value` 是表单重置时的初值。`disabled` 会跳过 Tab 且不参与提交。不要再加 `role="slider"`、`tabindex` 或手写 `aria-valuenow`。
- 预览中额外的数字读数**需 JS**：监听 `input` 更新相邻的 `output`，给 `output.defaultValue` 设置初值即可跟随表单重置。没有脚本时不显示可能过期的读数。

**自绘兼容样式**：旧版 `.cb-track` / `.cb-fill` / `.cb-thumb` 仍可使用。轨道高 4px，圆形滑块 20px，悬停或按住以 `scale(1.2)` 放大到 24px。它们不是原生输入的必需子元素；只复制自绘结构不会产生交互。

## A8 NumberBox 【Cobalt】

WinUI 的 NumberBox 只有上下微调按钮。Cobalt 补充完整规格：

```
结构 [ − ] [ 数值 ] [ + ]
最小高度 var(--control-height) · 圆角 4
数值区居中或右对齐，tabular-nums；数值和单位同排，行高 1.5
两侧按钮宽 32，Subtle 样式，禁用时 40% 不透明度
聚焦：整个控件底边 2px 强调色
滚轮：悬停时滚轮改变数值，步长 = step
长按：按住 500ms 后开始连续增减，间隔 80ms
```

| 属性 | 默认 |
|---|---|
| `step` | 1 |
| `min` / `max` | 无限制 |
| `precision` | 0 |
| `unit` | 后缀，显示在数值右侧，`text-fill-secondary` |
| `allowEmpty` | false |

越界时数值变 `system-critical` 并在下方显示提示，**不阻止输入**（失焦时钳制）。

## A9 DatePicker / CalendarView 【Cobalt】

```
DatePicker 高度 var(--control-height) · 圆角 4
结构 [ 📅 图标 ] [ 2026 / 09 / 21 ] [ ▼ ]
三段落各自可点击，聚焦段落背景 accent-fill-subtle
```

CalendarView：

```
面板默认宽 296，文字放大时至少 12em，不超过父容器 · 圆角 8 · 亚克力底 · shadow-flyout · 内边距 12
星期表头 12px text-fill-secondary
日期格七列等分 · 最小高 var(--control-height) · 行高 1.5 · 圆形圆角
  今天    文字 accent-text-primary + 字重 600，强制配色下加下划线
  选中    背景 accent-fill-default，文字 text-on-accent-primary
  悬停    subtle-fill-secondary
  其他月  text-fill-tertiary，aria-label 仍写完整年月日
月份标题 Body Strong · 左右箭头按钮宽 28，高度跟随密度
```

**交互（需 JS）**：用 [可交互日历](REFERENCE.md#可交互日历) 配方，或在页面末尾引入 [calendar.js](examples/calendar.js)。带 `data-cb-calendar` 的日历才会初始化：值为选中的 `YYYY-MM-DD`（可留空），非法或落在禁用日期时按未选择处理；`data-cb-calendar-today` 覆盖今天标记，`data-cb-calendar-disabled` 用空白分隔禁用日期。方向键按天或周移动，Home / End 到本周内首个 / 最后一个可用日，PageUp / PageDown 换月（加 Shift 换年），方向键只移动焦点，Enter 或空格选择；禁用日期自动跳过。初始及月份按钮切换后，Tab 停靠点为选中日（无选中时为今天或本月首个可用日）；方向键移动后停靠点跟随焦点日。值变化派发 `cobalt:datechange`，视图变化派发 `cobalt:monthchange`。DatePicker 触发器的弹出与焦点返回由应用管理。

## A10 AutoSuggestBox / SearchBox 【Cobalt】

```
SearchBox 高度 var(--control-height) · 圆角 4（可全圆角胶囊，二选一全产品统一）
左侧 Search 图标 16px text-fill-secondary
有内容时右侧出现 Cancel 按钮 16px
建议面板：宽 = 输入框宽，圆角 8，亚克力，shadow-flyout，最大高 320，可滚动
建议项高 32，悬停 subtle-fill-secondary
高亮匹配片段：字重 600，不改变颜色
```

**搜索行为约定**
- 输入防抖 **200ms**
- 少于 2 个字符不触发请求
- 结果 > 300ms 才显示 ProgressRing
- 无结果时面板内显示一行文字，不弹空状态

## A11 RatingControl 【Cobalt】

```
星 24×24 · 间距 2 · 字形 18px
未选 stroke currentColor + text-fill-tertiary
已选 fill accent-text-primary
悬停 预览到该星，离开后恢复已选值
键盘 ← → / ↑ ↓ 循环调整，Home/End 到极值
```

**交互（需 JS）**：用 [可交互评分](REFERENCE.md#可交互评分) 配方，或在页面末尾引入 [rating.js](examples/rating.js)。`data-cb-rating` 写 0 到星数的初始值；每颗星是原生按钮上的 `radio`，整个组是带名称的 `radiogroup`，只有选中星进入 Tab 顺序（0 分时为第一颗星）。加 `data-cb-rating-clear` 后，再次点击已选星或按 Delete / Backspace 清零；焦点先更新再派发 `cobalt:rating`，应用可在监听器中接管焦点并自行保存。未加载脚本或 `.cb-rating--readonly` 的禁用星只负责静态展示。

## A12 ColorPicker 【Cobalt】

```
面板 312 宽 · 圆角 8 · 亚克力
饱和度/明度方块 280×180
色相条 280×12，圆角 6
Alpha 条 280×12（可选）
预览色块 32×32，圆角 4，描边 control-stroke-secondary
Hex 输入框 + RGB/HSV 切换
```

## A13 TagInput（标签输入）【Cobalt】

```
容器：同 TextBox 外观，高度自适应，内边距 4 6 4 6，flex-wrap
标签：高 24，圆角 4，背景 subtle-fill-secondary，文字 12px
      右侧 × 按钮 16×16
输入区：flex: 1，最小宽 80px，无边框无背景
聚焦：容器底边 2px 强调色
删除：Backspace 在空输入时删最后一个
```

## A14 FileUpload / Dropzone 【Cobalt】

```
默认：虚线边框 1px control-stroke-secondary，圆角 8，内边距 32，居中
      图标 32px text-fill-secondary
      主文字 14px / 600 · 副文字 12px text-fill-secondary
悬停：边框 control-stroke-default，背景 subtle-fill-tertiary
拖入：边框 2px accent-fill-default，背景 accent-fill-subtle
上传中：替换为文件名 + ProgressBar + 百分比 + 取消按钮
已完成：文件图标 + 文件名 + 大小 + 删除按钮，行高 40
错误：边框 system-critical，下方错误文字
```

## A15 SegmentedControl 【Cobalt】

```
容器：背景 subtle-fill-secondary，圆角 4，内边距 2
分段：高 = control-height − 4（默认 28，容器 32），圆角 3，字号 12
选中：背景 solid-background-quarternary + shadow-card，文字 text-fill-primary
未选：透明，文字 text-fill-secondary
选中态直接切换，不做滑动指示器（滑块动画在段数变化时会露馅）
切换面板：用标签语义和对应面板，键盘规则见 D2（需 JS）
仅作筛选：保留原生按钮，用 aria-pressed 反映按压状态，不设 tablist
变体：--sm（工具条）· --block（等分整行）· --icons（纯图标方形）
```

---

# B. 展示

## B1 Card 【Fluent】

```
圆角 4 · 内边距 var(--density-card-padding)
背景 card-background-default · 边框 1px card-stroke-default · shadow-card
```

变体：`secondary` 用 `card-background-secondary`；`interactive` 额外加悬停 `subtle-fill-secondary` + `cursor: pointer`。

卡片内边距与卡片间距比建议 **1:1.5**（如 padding 12，gap 18 取 16）。

## B2 ListView 【Fluent】

```
最小项高 var(--list-item-height) · 圆角 4 · 内边距 0 12px 0 14px
悬停 subtle-fill-secondary
当前项 subtle-fill-secondary + 左侧 3×16 强调色胶囊（圆角 1.5，垂直居中）
长名称可断行，空间不足时版本号和状态换到下一行
```

静态清单用 `ul` 与 `li`，当前项标 `aria-current="true"`。列表项不会自动生成复选框；需要多选时请显式提供有名称的原生复选框。**需 JS**：全选、范围选择和批量操作由应用维护。已有 `role="option"` 等选择控件仍可沿用 `aria-selected` 样式。

**有序列表（需 JS）**：使用 [拖拽排序配方](REFERENCE.md#拖拽排序)。`ol[data-cb-sortable]` 的直接子项使用 `li.cb-list-item`，每行保留 `.cb-drag-handle`、`.cb-name` 和显示位次的 `.cb-meta`。未加载脚本时仍按原顺序展示，手柄隐藏。

启用后可拖手柄，也可用原生“上移 / 下移”按钮。拖动时行使用 `.cb-list-item--dragging`，目标行上沿或下沿显示 2px 虚线。放下才更改顺序，取消不改动。`.cb-list-item--placeholder` 仍可用于独立占位示意，不是交互配方的必需节点。

## B3 DataGrid 【Cobalt】

WinUI 的 DataGrid 能力有限，Cobalt 定义完整规格——这是数据后台最核心的组件。

```
容器：圆角 4 · 边框 1px card-stroke-default · 背景 card-background-default
表头：高 32 · 背景 solid-background-tertiary · 底边 1px divider-stroke-default
      字号 12 · 字重 600 · 文字 text-fill-secondary
      可排序列的 12px 排序箭头常驻：未排序压暗、升序/降序高亮（降序翻转）
行：高 32（compact 24 / spacious 40）
    底边 1px divider-stroke-default
    悬停 整行 subtle-fill-tertiary
    选中 整行 accent-fill-subtle + 左侧 3px 强调色
    斑马纹 不使用
单元格：内边距 0 12px · 字号 var(--density-font-size)
        数字右对齐 + tabular-nums
        表格过宽时在容器内部横向滚动
```

| 能力 | 规格 |
|---|---|
| 排序 | 表头是 `<button>`（键盘可达）。点一次升序、再点降序、循环。空值永远沉底 |
| 列宽 | 可拖拽，拖拽手柄 8px 宽，悬停 `col-resize`，拖动时显示 2px 强调色指示线 |
| 列固定 | 左固定列右侧 1px `control-stroke-secondary`；右固定列左侧同理 |
| 列显隐 | 表头右侧按钮 → Flyout 内 CheckBox 列表 |
| 行选择 | 原生复选框支持点击和空格键；表头勾选本页可用行，部分勾选显示半选 |
| 批量操作 | 有选择时在表头上方显示「已选 N 项」和取消按钮，保留列标题、排序和全选入口 |
| 行展开 | 左侧 16px ChevronRight，展开时旋转 90°，`200ms decelerate-mid` |
| 内联编辑 | 双击进入编辑，单元格变 `control-fill-input-active` + 底边 2px 强调色 |
| 加载 | 骨架行 × 5（保持表头），不用居中转圈 |
| 空态 | 表头保留，表体区显示 EmptyState |
| 虚拟滚动 | > 100 行必须虚拟化；行高固定以便计算 |
| 键盘 | ↑↓ 移行 · ←→ 移列 · Enter 编辑 · Esc 取消 · Space 选中 · Ctrl+A 全选 |

**需 JS**：普通 `<table>` 不需要改成 `grid`。直接复制[列表页配方](REFERENCE.md#列表页全貌)或在相同结构上加载 [table-selection.js](examples/table-selection.js)。行复选框的 `checked` 是唯一选择依据；状态是“失败”不等于选中。脚本在计数时同步 `data-cb-checked`，只用于行背景和左侧标记，强制配色下改为虚线框。

以下高级能力是交互规格，不能靠 CSS 自动获得：

```
排序的点击处理与数据重排（.cb-sort-btn 的外观和 aria-sort 三态是 CSS）
列宽拖拽（8px 手柄、col-resize 光标、2px 指示线）
行选择（整行点击 / Shift 范围 / Ctrl 增量 / 跨页选择）
行展开的展开逻辑（16px ChevronRight 与旋转是 CSS）
虚拟滚动（> 100 行）
键盘导航（↑↓←→ / Enter / Esc / Space / Ctrl+A）
```


## B4 TreeView 【Cobalt】

```
结构      分支用原生 <details class="cb-tree-item">，标题行是 <summary class="cb-tree-summary">
          零 JS：展开状态、键盘（Enter/Space）、屏幕阅读器播报全部由浏览器提供
最小项高  32（compact 24 · spacious 40），跟随 --list-item-height-dense，长名称可换行
缩进      每级 16px（.cb-tree-indent-1 = 24，.cb-tree-indent-2 = 40，基准 8）
展开箭头  16px 框内 12px 字形，展开时旋转 90°，150ms（--duration-fast）
当前项    同 ListView（微填充 + 左侧 3×16 强调色胶囊）
分支折叠  子项由 <details> 原生隐藏，容器高度从 n 行收回 1 行
```

```html
<div class="cb-tree">
  <details class="cb-tree-item" open>
    <summary class="cb-tree-summary">
      <span class="cb-tree-chevron" aria-hidden="true">&#xE76C;</span>
      <span class="fluent-icon" aria-hidden="true">&#xE8B7;</span>
      <span class="cb-lbl">services</span>
      <span class="cb-tree-count">4</span>
    </summary>
    <div class="cb-tree-item cb-tree-indent-1" aria-current="true">
      <span class="cb-tree-chevron" style="visibility:hidden" aria-hidden="true"></span>
      <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
      <span class="cb-lbl">api-gateway</span>
    </div>
  </details>
</div>
```

叶子行可以是不带 `<details>` 的普通 `.cb-tree-item`，但要放一个
`visibility:hidden` 的箭头占位，否则文字会和有箭头的兄弟行错位。

**未实现**（文档以前写着，代码里没有 —— 现在明说）：

```
引导线 / 连接线   没有对应规则
多选（Ctrl / Shift）需要 JS 维护选择集，而本库不含 JS
拖拽放置指示      同上
```

要做这些，得在应用层自己加 —— 组件库只给静态外观。
## B5 Avatar 【Cobalt】

```
尺寸 20 / 24 / 32 / 40 / 48 / 64
圆形（默认）或圆角 4（方形，用于组织/项目）
图片：object-fit: cover
回退：背景取自名称哈希映射到 chart-1..10，文字 text-on-accent-primary
      取名称首字（中文取第一个字，英文取首字母）
      字号 = 尺寸 × 0.4，字重 600
状态点：右下角 8px 圆形，描边 2px 背景色
      在线 system-success · 离开 system-caution · 离线 system-solid-neutral
头像组：重叠 -8px，最多 4 个 + 「+N」圆形
```

## B6 Badge / Tag / Chip 【Cobalt】

```
Badge（计数）
  高 16 · 最小宽 16 · 圆角 8 · 内边距 0 5
  背景 accent-fill-default · 文字 text-on-accent-primary · 字号 11 · 字重 600
  无内容时显示为 8px 圆点
  99+ 截断

Tag（分类标签）
  高 24 · 圆角 4 · 内边距 0 8 · 字号 12
  中性：背景 subtle-fill-secondary · 文字 text-fill-secondary
  彩色：背景 system-* 对应 background · 文字 system-* 主色
  可删除：右侧 × 12px

Chip（可选中标签）
  高 28 · 圆角 14（胶囊）· 内边距 0 12 · 字号 12
  未选：边框 1px control-stroke-default · 背景 control-fill-default
  已选：背景 accent-fill-default · 文字 text-on-accent-primary · 无边框
  带图标时图标 14px 在左
```

> Chip 是唯一允许使用全圆角的控件。Badge 用圆角 8 而不是胶囊。

## B7 Tooltip 【Fluent】

```
圆角 4 · 内边距 8 12 · 字号 12
背景 solid-background-quarternary · 边框 1px control-stroke-default · shadow-tooltip
最大宽 320 · 纯 CSS 实现（hover / focus-within），不需要 JS
延迟 600ms · 消失 150ms —— WinUI 用 1000ms，开发工具里太长，划过一排图标会闪
出现动画只做 opacity：transform 已用于水平居中，再叠位移要按方向各写一份
```

## B8 Popover 【Cobalt】

```
圆角 8 · 内边距 4 · 亚克力底 · 边框 1px · shadow-flyout
宽度按内容伸缩：min 260 · max 400
定位 锚点下方偏移 4px；靠近右边时用 `--end` 右对齐，避免溢出视口
出现 opacity + scale(0.97→1) · duration-fast + curve-decelerate-min
非模态菜单：Esc 或选中项后回到触发按钮，移出或点外时不抢回焦点
未做：箭头、自动翻转、最大高限制（需要 JS 量视口空间，留给使用方）
```

**单层操作菜单需 JS**：见[完整配方](REFERENCE.md#单层操作菜单)。菜单项使用原生 `button type="button" role="menuitem"`，箭头在可用命令间循环，Tab 不困在菜单内。触发器和菜单互相引用；`disabled` 项、隐藏项及分隔线跳过。普通内容浮层不应套 `role="menu"`。

## B9 Skeleton 【Cobalt】

```
基础色 subtle-fill-secondary
微光 background-position 1.6s linear infinite
圆角 4（跟随被替代元素）
尺寸必须与真实内容一致，避免加载完成时跳版
```

| 场景 | 结构 |
|---|---|
| 列表 | 5 行：32×32 圆形 + 两行文本条（60% / 40% 宽） |
| 表格 | 表头保留，5 行 × 列数个文本条 |
| 卡片 | 标题条 40% + 正文 3 行 |
| 详情 | 头像 48 + 标题 50% + 4 行正文 |
| 图表 | 按图表形状的灰块 |

## B10 EmptyState 【Cobalt】

```
居中 · 垂直内边距 48 · 最大宽 400
图标 32px（stroke 2）text-fill-tertiary
标题 Body Strong 14/600 · 上间距 16
说明 Body 14 text-fill-secondary · 上间距 8 · 居中 · 最多两行
操作 最多一个主按钮 · 上间距 16
```

四种标准空态，**文案必须区分**：

| 类型 | 图标 | 标题写法 |
|---|---|---|
| 首次使用 | 功能图标 | 「还没有 X」+ 说明如何创建 |
| 筛选无结果 | Filter | 「没有匹配的结果」+ 提供清除筛选按钮 |
| 搜索无结果 | Search | 「找不到 "关键词"」+ 建议检查拼写 |
| 出错 | ErrorBadge | 「无法加载 X」+ 重试按钮 |

**不要用同一个插画配不同文案。**

## B11 Stat / KPI Card 【Cobalt】

```
圆角 4 · 内边距 16 · card 层级
标签 Caption 12 text-fill-secondary
数值 Title 28/36 / 600 · tabular-nums · 上间距 4
变化量 Caption 12 · 上间距 4
  上升 system-success + ▲ · 下降 system-critical + ▼ · 持平 text-fill-secondary + —
  注意：不是所有上升都是好事（如错误率），需按语义反转配色
单位 Body 14 text-fill-secondary，跟在数值后
迷你图 可选，高 32，无坐标轴，仅折线 + 面积渐变
```

## B12 Timeline 【Cobalt】

```
左侧轴线 2px divider-stroke-default，距左 11px
节点 10px 圆形，居中在轴线上
  已完成 背景 accent-fill-default
  进行中 背景 accent-fill-default + 外圈 4px accent-fill-subtle
  待处理 背景 solid-background-base + 边框 2px control-stroke-secondary
内容区左内边距 32 · 项间距 20
标题 Body Strong 14/600 · 时间 Caption 12 text-fill-secondary
描述 Body 14 text-fill-secondary
```

## B13 Steps / Stepper 【Cobalt】

```
横向：序号圆 24 + 连接线 2px + 标签在下方
  已完成 圆背景 accent-fill-default + 对勾 · 连接线 accent-fill-default
  进行中 圆背景 accent-fill-default + 序号 · 连接线 divider
  待处理 圆背景 solid-background-base + 边框 1px control-stroke-secondary + 序号 text-fill-secondary
标签 Caption 12 · 进行中 text-fill-primary，其余 text-fill-secondary
纵向：同上，标签在右侧，连接线垂直
可点击回到已完成步骤（进行中及之后不可点）
```

## B14 Breadcrumb 【Cobalt】

```
项 Body 14 · 间距 4 · 分隔符 ChevronRight 12px text-fill-tertiary
当前项 text-fill-primary，不可点击
父级项 text-fill-secondary，悬停 text-fill-primary + 背景 subtle-fill-secondary
超过 4 级时中间折叠为「…」按钮，点击弹出 Flyout 显示被折叠层级
```

**需 JS**：「超过 4 级折叠为「…」」需要应用决定折叠哪几级、并挂 Flyout。
CSS 只提供 .cb-breadcrumb-sep 这类静态外观。


## B15 Expander 【Fluent】

```
结构      原生 <details class="cb-expander">，标题行是 <summary>
圆角      4 · 边框 1px card-stroke-default · 背景 card-background-default
头部高    48 · 标题 Body 14 · 右侧 ChevronDown 12px（.cb-expander-chevron）
展开      ChevronDown 旋转 180°，200ms decelerate-mid
悬停头部  背景 subtle-fill-secondary
内容区    .cb-expander-body，内边距 0 16 16
```

```html
<details class="cb-expander" open>
  <summary>标题<span class="cb-expander-chevron">&#xE70D;</span></summary>
  <div class="cb-expander-body">内容</div>
</details>
```

零 JS：展开状态、键盘、屏幕阅读器播报都由浏览器提供。

## B16 Splitter / 可调整窗格 【Cobalt】

```
可见宽度   1px（.cb-splitter）
命中区     9px（1px 可见线 + ::before 左右各扩 4px，不可见，居中）
颜色       divider-stroke-default
悬停       accent-fill-default，box-shadow 向外 1px 凑成 2px 观感
拖动中     加 .cb-splitter--active 保持强调色
光标       col-resize（在命中区上）
```

```html
<div style="display:flex;height:160px">
  <div style="flex:0 0 320px;min-width:0">左</div>
  <div class="cb-splitter" data-cb-splitter="320" aria-label="调整左窗格宽度"></div>
  <div style="flex:1;min-width:0">右</div>
</div>
```

**宽度为什么用 box-shadow 加粗而不是改 width**：改 width 会让两侧窗格在拖动时
反复 reflow，帧率直接掉；box-shadow 只走绘制。

**需 JS（可选配方）**：用[可调整窗格分隔条](REFERENCE.md#可调整窗格分隔条)配方，或在页面末尾引入
[splitter.js](examples/splitter.js)。只增强 `.cb-splitter[data-cb-splitter]`，两侧是同一单行 flex 容器中的
直接兄弟；一个容器只放一个分隔条，多栏用嵌套 flex。后一个窗格必须已经可伸缩（`flex-grow` /
`flex-shrink` > 0、`min-width:0`、`max-width:none`），否则保持静态。脚本补 `role="separator"`、
`aria-orientation="vertical"`、`aria-valuenow/min/max` 和 Tab 入口；只接管前一个窗格的
`flex` / `min-width` / `max-width` / `box-sizing`，不改写后窗格。拖动、双击复位、方向键 8px /
Shift 32px 以及 `--pane-min` / `--pane-max` 的范围约束都在脚本里。像素宽度不随容器自动重排，
窄屏用媒体查询或布局切换；`data-cb-splitter` 是双击复位的像素宽度（数字或数字+px，省略或非法时保留当前宽度，
有效值夹在 min/max 内），`data-cb-splitter-min` / `max` 可覆盖范围。未加载脚本时保留 1px 外观和 9px 命中区。

## B17 CodeBlock 【Cobalt】

```
圆角 4 · 边框 1px card-stroke-default · 背景 solid-background-tertiary
字号 12 · 行高 20 · 字族 mono
内边距 12
行号 右侧对齐 · 宽 40 · text-fill-tertiary · 不可选中
复制按钮 右上角，悬停显示，28×28 Subtle
语言标签 左上角 Caption 12 text-fill-secondary
横向滚动，不换行
```

**需 JS**：复制按钮要写剪贴板，本库不含 JS。
CSS 只提供按钮本身的 28×28 Subtle 外观和右上角定位。


## B18 KeyValueList 【Cobalt】

```
容器       .cb-kv，顶边 1px divider-stroke-default
行         .cb-kv-item，键列宽 min(140px, 40%)，值列占剩余宽度，最小高度跟随密度
键         .cb-kv-key，Body 14 text-fill-secondary
值         .cb-kv-val，Body 14 text-fill-primary，长标识符和键均可断行，不截断
紧凑       .cb-kv--inline：键值同行，用「 · 」分隔
```

```html
<div class="cb-kv">
  <div class="cb-kv-item"><span class="cb-kv-key">镜像</span><span class="cb-kv-val">ghcr.io/acme/gateway:rev_8f3a91</span></div>
  <div class="cb-kv-item"><span class="cb-kv-key">副本数</span><span class="cb-kv-val">3</span></div>
</div>
```

**未实现**：文档以前写「值可复制：悬停显示 24×24 复制按钮」——
那需要 JS 写剪贴板，本库不含 JS。要复制请应用层自己加按钮。

## B19 Scrim / 遮罩层 【Cobalt】

对话框、抽屉、命令面板共用的浮层容器。WinUI 没有把它单独抽出来，
Cobalt 抽出来是因为三者的遮罩、层级、动画完全一样，重复写三份必然漂移。

```
定位 fixed inset:0 · 层级 z-dialog(300) / drawer(250)
遮罩 smoke-fill-default（rgba(0,0,0,.30)）
内容区 display:grid 居中 · 内边距 24
出现 opacity 150ms easy-ease
```

| 变体 | 内容对齐 | 用途 |
|---|---|---|
| `.cb-scrim` | 居中 | 对话框 |
| `.cb-scrim--drawer` | 贴右、纵向铺满 | 抽屉 |
| `.cb-scrim--palette` | 靠上 12vh | 命令面板 |

**必须用 `[hidden]` 隐藏**（`display:none`），不要用 opacity 或 visibility。
用透明度隐藏的浮层，里面的按钮**仍然能被 Tab 到** —— 这是最常见的假模态 bug。

---

# C. 反馈

## C1 InfoBar 【Fluent】

```
圆角 4 · 内边距 12 16 · 边框 1px system-* 主色
背景 system-* background
图标 16px system-* 主色 · 标题 Body Strong 14/600 · 正文 Body 14
关闭按钮 宽 24，高度跟随 control-height-sm（不低于 24），最右
```

| 变体 | 图标 | 主色 |
|---|---|---|
| Informational | Info `E946` | accent-text-primary |
| Success | CheckMark `E73E` | system-success |
| Warning | Warning `E7BA` | system-caution |
| Error | ErrorBadge `E783` | system-critical |

**关闭需 JS**：见[可关闭的提示条](REFERENCE.md#可关闭的提示条)。消息正文用 `role="status"`，紧急错误才用 `role="alert"`。关闭按钮和操作链接是正文的兄弟元素，不参与播报。静态提示可直接省略按钮；启用配方时初始隐藏按钮，提供一个稳定且可聚焦的外部目标。

## C2 Toast / Snackbar 【Cobalt】

WinUI 只有 InfoBar（常驻），Cobalt 补充瞬时反馈。

```
位置 右下角（默认）· 距边 24 · 宽 360 · 堆叠间距 8
圆角 4 · 亚克力底 · 边框 1px control-stroke-default · shadow-flyout
左侧 3px 状态色竖条
内边距 12 16
标题 Body 14（可选）· 正文 Body 14 / Caption 12
关闭按钮 24×24
最多同时 3 条，超出时最早的自动出队
停留 4s（有操作按钮时 8s）
悬停暂停计时
出现 opacity + translateX(16px→0) 200ms decelerate-mid（从右侧滑入）
退出 opacity + translateX(0→16px) 150ms accelerate-min
移除只靠 transitionend，另有 600ms 超时兜底（过渡不触发时元素会永久留在 DOM）
```

**用 Toast 还是 InfoBar？**
- 结果跨页面 → Toast
- 结果在当前页且需要用户注意 → InfoBar
- 表单局部错误 → 内联提示（都不用）

**需 JS**：「最多 3 条、超出时最早的自动出队」是队列逻辑，必须在应用层。
CSS 只负责堆叠定位和进出动画（`@keyframes` 定义在 components.css 里）。


## C3 ContentDialog 【Fluent】

```
最大宽 548 · 圆角 8 · 内边距 24
背景 solid-background-base · 边框 1px control-stroke-default · shadow-dialog
遮罩 rgba(0,0,0,.30)
标题 Subtitle 20/28 / 600
正文 Body 14/20 · 与标题间距 12
操作区 右对齐 · 间距 8 · 与正文间距 24
  主按钮最右
  危险操作：主按钮用 system-critical 底 + text-on-accent-primary
出现 opacity + scale(0.97→1) 200ms decelerate-mid
Esc = 取消（除非操作不可中断）
焦点落在第一个可聚焦元素（确认输入框优先；无输入框时是第一个按钮）
```

**确认对话框的文案公式**

```
标题  动词 + 对象 + ？         「删除这个部署？」
正文  后果 + 是否可撤销          「该操作会移除 rev_8f3a91，不可撤销。」
按钮  动词，不用"确定"           「删除」/「取消」
```

危险操作升级为**输入确认**：删除整个项目、清空数据、转移所有权时，要求用户输入资源名。

## C4 Drawer / Sheet 【Cobalt】

```
右侧滑出 · 宽 400
圆角 8 0 0 8（贴边侧不圆角）
背景 solid-background-base · shadow-drawer
头部高 56 · 标题 Subtitle 20/600 · 右侧关闭按钮
内容区 padding 24，可滚动
底部操作区 sticky，上边框 1px divider
遮罩 同 Dialog
滑入 translateX(100%→0) 300ms decelerate-mid
滑出 translateX(0→100%) 200ms accelerate-mid
Esc 关闭
```

## C5 ProgressBar / ProgressRing 【Fluent】

```
ProgressBar 高 4 · 圆角 2
  轨道 control-fill-secondary · 填充 accent-fill-default
  不确定态 两段式往复 2s linear

ProgressRing 尺寸 20/32/40 · 描边 2.5
  轨道 control-fill-secondary · 圆弧 accent-fill-default
  旋转 1.5s/圈

Label 可选，在控件右侧，Caption 12 text-fill-secondary
```

**用哪个？**
- 已知总时长/进度 → ProgressBar
- 未知时长、局部区域 → ProgressRing
- 已知布局结构 → Skeleton（优先，减少布局跳动）
- 超过 1s 才显示；< 300ms 不显示（避免闪烁）

## C6 LoadingOverlay 【Cobalt】

```
覆盖目标区域（不是全屏，除非操作影响全局）
背景 solid-background-base @ 60% + backdrop-filter: blur(2px)
居中 ProgressRing 32 + 一行说明文字 Body 14
延迟 300ms 出现，避免闪烁
超过 10s 追加「仍在处理…」+ 取消按钮
```

## C7 InlineValidation 【Cobalt】

```
位置 输入框下方 4px
字号 12 · system-critical
图标 ErrorBadge 12px 在文字前，间距 4
成功态可选：system-success + CheckMark
```

**校验时机**
- 失焦时校验该字段
- 提交时校验全部，滚动到第一个错误并聚焦
- **不要在用户输入过程中实时报错**（除非是异步唯一性检查，且需 500ms 防抖）

**需 JS**：「提交时校验全部、滚动到第一个错误并聚焦」是流程控制。
CSS 只负责错误态的边色和文字色。


## C8 Banner 【Cobalt】

```
全宽 · 高 40 · 无圆角
背景 system-* background · 底边 1px system-* 主色
内容居中或左对齐，Body 14
右侧操作链接（accent-text-primary）
可关闭
```

用于全产品级通知（服务降级、维护公告），**每屏最多一条**。

---

# D. 导航

## D1 NavigationView 【Fluent】

```
展开宽 320 · 收起宽 48
项高 36 · 圆角 4 · 内边距 0 12px 0 14px
图标 16px · 图标与文字间距 12px
默认 文字 text-fill-primary
悬停 背景 subtle-fill-secondary
选中 背景 subtle-fill-secondary + 左侧 3×16 强调色胶囊（圆角 1.5，垂直居中）
分组标题 Caption 12 text-fill-secondary · 上间距 12 · 左内边距 12
头部分隔 1px divider-stroke-default
```

| 区域 | 高度 | 说明 |
|---|---|---|
| 头部（应用名/账户） | 40 | 可点击切换 |
| 主导航 | 自适应 | 滚动 |
| 底部固定 | — | 设置、帮助 |

48px 图标收起态是应用层可选模式，不是自动断点。窄屏可选 `.cb-navview--responsive`：在视口 ≤959px 时把导航放到一行，保留文字与选中胶囊，隐藏分组标题、分隔线和导航头部，在行内横向滚动。外壳需同时改为纵向布局。不要把唯一的操作入口放进会隐藏的头部。

没有 48px 标题栏的外壳：加 `.cb-navview--flush`（`top: 0` / 高 100vh）。
默认的 .cb-navview 假定上方有 48px 标题栏（sticky 到 48px 之下），没有标题栏时
导航会被向下推 48px 并让页面整体可滚。

## D2 Tabs 【Fluent】

```
最小高度跟随 control-height（默认 32）· 圆角 4 4 0 0
未选 透明 · 文字 text-fill-secondary
悬停 背景 subtle-fill-secondary
选中 背景 control-fill-default · 文字 text-fill-primary · 2px 强调色下划线
内容区顶边 1px divider-stroke-default
溢出：标签不换行，标签栏内部横向滚动
```

**切换需 JS**。`.cb-tabs` 中的 `.cb-tab` 用 `button type="button" role="tab"`，容器用带名称的 `role="tablist"`。每个 `aria-controls` 指向 `.cb-tabpanel[role="tabpanel"]` 的唯一 ID，面板用 `aria-labelledby` 指回标签。非活动面板加 `hidden`，即使叠加 `.cb-grid` 或 `.cb-stack` 也不参与布局。

只有选中项 `aria-selected="true" tabindex="0"`，其余为 `false` 和 `-1`。静态内容面板用 `tabindex="0"`，方便按 Tab 进入。示例是固定的横向标签组，不提供新增或关闭动作。复制 [配方](REFERENCE.md#分段控件的键盘导航)，或保留 `data-cb-tabs` 并用 `defer` 加载 [同一脚本](examples/tabs.js)，不要重复绑定。

## D3 CommandBar 【Cobalt】

```
高 40 · 底部 1px divider-stroke-default · 背景 layer-fill-default
按钮 32×32 Subtle · 图标 16px
分隔符 1px divider · 高 20 · 左右外边距 4
溢出：宽度不足时，末尾出现「⋯」按钮，收纳多余项
分组：用分隔符，不用下拉分组
```

## D4 Command Palette 【Cobalt】

```
触发 Ctrl/Cmd + K
面板：宽 640 · 最大高 60vh · 圆角 8 · 亚克力 · shadow-dialog
      水平居中，距顶 15vh
输入框：高 48 · 无边框 · 字号 18 · 左侧 Search 图标 20px
结果区：最大高 400 · 滚动
  分组标题 Caption 12 text-fill-secondary · sticky
  项高 40 · 圆角 4 · 图标 16px + 标题 Body 14 + 右侧快捷键 Caption 12
  悬停 / 键盘选中 背景 subtle-fill-secondary
  匹配片段 字重 600
底部提示条：高 32 · Caption 12 text-fill-secondary · ↑↓ 选择 · ↵ 执行 · Esc 关闭
空结果：显示「没有匹配的命令」
```

> `.cb-search` 只在 `.cb-palette` 内生效（聚焦底边强调色等规则都带 `.cb-palette` 祖先）；
> 页面上普通的搜索框用 `.cb-searchbox`。

必须支持：模糊匹配、拼音首字母、最近使用置顶、`>` 前缀只搜命令、`#` 前缀搜文件。

## D5 StatusBar 【Cobalt】

```
高 24 · 背景 layer-fill-default · 顶边 1px divider-stroke-default
字号 12 · text-fill-secondary
左侧 状态信息 · 右侧 指标
项间距 16 · 项内图标 12px + 文字间距 4
可点击项悬停变 text-fill-primary
```

## D6 Pagination 【Cobalt】

```
按钮 32×32 · 圆角 4 · Subtle 样式
当前页 背景 accent-fill-default · 文字 text-on-accent-primary
省略 显示「…」，不可点击
上一页/下一页 图标按钮，首尾禁用
右侧可选「每页 N 条」ComboBox + 「共 N 条」文字
小于 7 页时全部显示，否则首尾 + 当前 ±1 + 省略号
```

## D7 FilterBar 【Cobalt】

```
高 40 · 底部 1px divider-stroke-default
筛选器：Chip 或 ComboBox，间距 8
左侧 SearchBox（可选）
右侧：「清除全部」Subtle 按钮（仅在有筛选时出现）
已应用筛选项显示为 Chip，可单独删除
筛选生效时在结果区顶部显示「N 个结果 · 已筛选」
```

---

# E. 数据可视化 【Cobalt】

WinUI 没有图表规范，Cobalt 定义基础约束。

## E1 通用框架

```
容器 圆角 4 · 边框 1px card-stroke-default · 内边距 16
标题 Body Strong 14/600 · 副标题 Caption 12 text-fill-secondary
绘图区 左内边距 48（容纳 Y 轴标签）· 下内边距 32（容纳 X 轴标签）· 上/右 8
网格线 1px chart-grid，仅横向（除非散点图）
轴线 1px chart-axis，仅左和底
轴标签 Caption 12 chart-label · 数字右对齐
图例 顶部或底部 · 高 24 · 色块 8×8 圆角 2 + 文字 Caption 12 · 间距 16
Tooltip 同 Cobalt Tooltip，但显示数值时用 tabular-nums
```

## E2 各图表类型

| 类型 | 关键规格 |
|---|---|
| 折线 | 线宽 2 · 圆角连接 · 数据点 4px 圆形（点少时显示）· 悬停显示垂直参考线 1px dashed |
| 面积 | 折线 + 填充同色 12% alpha · 堆叠时各层 20% alpha |
| 柱状 | 柱宽 ≤ 24 · 柱间距 = 柱宽 × 0.4 · 顶部圆角 2（仅顶部）· 负值向下 |
| 堆叠柱 | 段间 1px 背景色分隔 · 总高标签在柱顶 |
| 条形 | 同上，横向，标签在左 |
| 饼图 | **仅用于 ≤ 5 个分类且总和有意义时** · 起始角 12 点方向 · 顺时针 · 扇区间 2px 背景色间隙 |
| 环形 | 内径 = 外径 × 0.6 · 中心可放总数 |
| 散点 | 点 6px 圆形，30% alpha，重叠时加深 · 可选趋势线 1px dashed |
| 热力 | 用连续色阶 · 单元格间 2px 间隙 · 圆角 2 |
| 迷你图 | 高 32 · 无轴无标签 · 线宽 1.5 · 面积填充 10% alpha |
| 仪表 | 仅用于单值达标率 · 弧 180° · 轨道 8px 圆角 4 · 填充 accent |

## E3 图表规则

- 超过 **10 个序列**改用小倍数图或分面，不要继续加色
- **不要用饼图做趋势**，趋势用折线
- Y 轴**默认从 0 开始**（柱状/面积强制）；折线可截断，但必须标注
- 数字单位：超过 4 位用 `k` / `M`，超过 7 位用 `亿` / `万`（中文场景）
- 空数据：显示「暂无数据」文字，不画空坐标系
- 加载：按图表形状显示骨架块
- 颜色不能是唯一区分手段：折线用线型（实/虚/点）辅助，柱状用图案辅助
- 图表必须提供**数据表视图**切换（无障碍要求）

---

# F. 组件通用约定 【Cobalt】

## F1 尺寸档位

所有控件提供三档，映射到密度变量：

| 档位 | 高度 |
|---|---|
| `sm` | `--control-height-sm` |
| `md`（默认） | `--control-height` |
| `lg` | `--control-height-lg` |

## F2 状态完整性

每个可交互组件必须实现：Rest / Hover / Pressed / Focus / Disabled / Loading / Error / Empty / ReadOnly（按需）。

**缺少 Focus 态是常见缺陷。** 用 Tab 键逐个走查。

## F3 间距约定

| 关系 | 间距 |
|---|---|
| 图标与文字 | 8px（compact 6px） |
| 表单标签与输入框 | 4px |
| 输入框与错误信息 | 4px |
| 按钮之间 | 8px |
| 表单字段之间 | 16px |
| 卡片之间 | 16px |
| 区块之间 | 24px |
| 页面区块之间 | 32px |

## F4 文案

- 按钮用**动词**：「保存」「删除」「创建」——不用「确定」「是」
- 破坏性按钮用**具体动作**：「删除项目」比「删除」清楚
- 空状态标题用「还没有 X」，不用「暂无数据」
- 错误信息包含**原因 + 怎么做**，不要只写「操作失败」
- 标题不用句号；正文用完整句子

## F5 无障碍基线

- 所有交互元素可 Tab 到达，顺序符合视觉顺序
- 图标按钮必须有 `aria-label`
- 状态不能只靠颜色，必须配图标或文字
- 对比度：正文 ≥ 4.5:1，大字与图标 ≥ 3:1
- 强制配色：保留系统焦点轮廓；复选、单选交给浏览器绘制，开关靠圆点位置区分状态
- 触屏最小点击区 44×44
- 弹层打开时焦点移入，关闭时返回触发元素
- 弹层打开时背景内容 `aria-hidden`
