# 组件参考

> 本文件由 `gen_reference.py` 从 `components.css` 和 `preview.html` 自动生成。
> 不要手改 —— 改了会在自检里报错。重新生成：`python cobalt.py ref`

共 **153** 个基础类，**64** 个变体。

## 索引

**按钮** — [`cb-btn`](#cb-btn)

**输入** — [`cb-calendar`](#cb-calendar) · [`cb-calendar-day`](#cb-calendar-day) ·
  [`cb-calendar-grid`](#cb-calendar-grid) · [`cb-calendar-head`](#cb-calendar-head) ·
  [`cb-calendar-nav`](#cb-calendar-nav) · [`cb-calendar-title`](#cb-calendar-title) ·
  [`cb-calendar-weekdays`](#cb-calendar-weekdays) · [`cb-checkbox`](#cb-checkbox) ·
  [`cb-combobox`](#cb-combobox) · [`cb-datepicker`](#cb-datepicker) ·
  [`cb-numberbox`](#cb-numberbox) · [`cb-radio`](#cb-radio) · [`cb-searchbox`](#cb-searchbox) ·
  [`cb-slider`](#cb-slider) · [`cb-taginput`](#cb-taginput) · [`cb-textbox`](#cb-textbox) ·
  [`cb-toggle`](#cb-toggle)

**容器** — [`cb-card`](#cb-card) · [`cb-card-body`](#cb-card-body) ·
  [`cb-card-head`](#cb-card-head) · [`cb-card-title`](#cb-card-title) ·
  [`cb-chart-card`](#cb-chart-card) · [`cb-dialog`](#cb-dialog) · [`cb-drawer`](#cb-drawer) ·
  [`cb-expander`](#cb-expander) · [`cb-expander-body`](#cb-expander-body) ·
  [`cb-expander-chevron`](#cb-expander-chevron) · [`cb-flyout`](#cb-flyout) ·
  [`cb-flyout-anchor`](#cb-flyout-anchor) · [`cb-scrim`](#cb-scrim) · [`cb-tooltip`](#cb-tooltip) ·
  [`cb-tooltip-anchor`](#cb-tooltip-anchor)

**列表与表格** — [`cb-bulkbar`](#cb-bulkbar) · [`cb-datagrid`](#cb-datagrid) ·
  [`cb-drag-handle`](#cb-drag-handle) · [`cb-dropzone`](#cb-dropzone) ·
  [`cb-dropzone-actions`](#cb-dropzone-actions) · [`cb-dropzone-hint`](#cb-dropzone-hint) ·
  [`cb-dropzone-icon`](#cb-dropzone-icon) · [`cb-dropzone-title`](#cb-dropzone-title) ·
  [`cb-file-item`](#cb-file-item) · [`cb-list-item`](#cb-list-item) ·
  [`cb-listview`](#cb-listview) · [`cb-page-btn`](#cb-page-btn) ·
  [`cb-pagination`](#cb-pagination) · [`cb-pagination-ellipsis`](#cb-pagination-ellipsis) ·
  [`cb-pagination-total`](#cb-pagination-total)

**展示** — [`cb-avatar`](#cb-avatar) · [`cb-avatar-group`](#cb-avatar-group) ·
  [`cb-badge`](#cb-badge) · [`cb-chart-head`](#cb-chart-head) ·
  [`cb-chart-label`](#cb-chart-label) · [`cb-chip`](#cb-chip) · [`cb-count`](#cb-count) ·
  [`cb-delta`](#cb-delta) · [`cb-dot`](#cb-dot) · [`cb-empty`](#cb-empty) · [`cb-kv`](#cb-kv) ·
  [`cb-kv-item`](#cb-kv-item) · [`cb-kv-key`](#cb-kv-key) · [`cb-kv-val`](#cb-kv-val) ·
  [`cb-lbl`](#cb-lbl) · [`cb-progressbar`](#cb-progressbar) · [`cb-rating`](#cb-rating) ·
  [`cb-rating-star`](#cb-rating-star) · [`cb-rating-value`](#cb-rating-value) ·
  [`cb-ring`](#cb-ring) · [`cb-skel-av`](#cb-skel-av) · [`cb-skel-l1`](#cb-skel-l1) ·
  [`cb-skel-l2`](#cb-skel-l2) · [`cb-skel-lines`](#cb-skel-lines) · [`cb-skel-row`](#cb-skel-row) ·
  [`cb-skeleton`](#cb-skeleton) · [`cb-stat`](#cb-stat) · [`cb-status`](#cb-status) ·
  [`cb-step`](#cb-step) · [`cb-steps`](#cb-steps) · [`cb-tag`](#cb-tag) ·
  [`cb-timeline`](#cb-timeline) · [`cb-timeline-time`](#cb-timeline-time) ·
  [`cb-tl-item`](#cb-tl-item) · [`cb-unit`](#cb-unit) · [`cb-val`](#cb-val)

**导航** — [`cb-breadcrumb`](#cb-breadcrumb) · [`cb-breadcrumb-item`](#cb-breadcrumb-item) ·
  [`cb-breadcrumb-sep`](#cb-breadcrumb-sep) · [`cb-menu-item`](#cb-menu-item) ·
  [`cb-menu-sep`](#cb-menu-sep) · [`cb-nav-group`](#cb-nav-group) ·
  [`cb-nav-header`](#cb-nav-header) · [`cb-nav-item`](#cb-nav-item) · [`cb-nav-sep`](#cb-nav-sep) ·
  [`cb-navview`](#cb-navview) · [`cb-palette`](#cb-palette) ·
  [`cb-palette-empty`](#cb-palette-empty) · [`cb-palette-group`](#cb-palette-group) ·
  [`cb-palette-item`](#cb-palette-item) · [`cb-palette-results`](#cb-palette-results) ·
  [`cb-segmented`](#cb-segmented) · [`cb-tab`](#cb-tab) · [`cb-tabpanel`](#cb-tabpanel) ·
  [`cb-tabs`](#cb-tabs)

**反馈** — [`cb-infobar`](#cb-infobar) · [`cb-toast`](#cb-toast) ·
  [`cb-toast-action`](#cb-toast-action) · [`cb-toast-host`](#cb-toast-host)

**树形** — [`cb-tree`](#cb-tree) · [`cb-tree-chevron`](#cb-tree-chevron) ·
  [`cb-tree-count`](#cb-tree-count) · [`cb-tree-indent-1`](#cb-tree-indent-1) ·
  [`cb-tree-indent-2`](#cb-tree-indent-2) · [`cb-tree-item`](#cb-tree-item) ·
  [`cb-tree-summary`](#cb-tree-summary)

**布局** — [`cb-grid`](#cb-grid) · [`cb-page`](#cb-page) · [`cb-page-actions`](#cb-page-actions) ·
  [`cb-page-desc`](#cb-page-desc) · [`cb-page-head`](#cb-page-head) ·
  [`cb-page-title`](#cb-page-title) · [`cb-row`](#cb-row) · [`cb-splitter`](#cb-splitter) ·
  [`cb-stack`](#cb-stack) · [`cb-toolbar`](#cb-toolbar) · [`cb-toolbar-spacer`](#cb-toolbar-spacer)

**通用子元素** — [`cb-accelerator`](#cb-accelerator) · [`cb-actions`](#cb-actions) · [`cb-bg`](#cb-bg) ·
  [`cb-body`](#cb-body) · [`cb-caption`](#cb-caption) · [`cb-close`](#cb-close) ·
  [`cb-code`](#cb-code) · [`cb-confirm-input`](#cb-confirm-input) · [`cb-err`](#cb-err) ·
  [`cb-fg`](#cb-fg) · [`cb-field`](#cb-field) · [`cb-fill`](#cb-fill) · [`cb-foot`](#cb-foot) ·
  [`cb-head`](#cb-head) · [`cb-help`](#cb-help) · [`cb-icon-end`](#cb-icon-end) ·
  [`cb-message`](#cb-message) · [`cb-meta`](#cb-meta) · [`cb-mono`](#cb-mono) ·
  [`cb-name`](#cb-name) · [`cb-num`](#cb-num) · [`cb-search`](#cb-search) · [`cb-sort`](#cb-sort) ·
  [`cb-sort-btn`](#cb-sort-btn) · [`cb-spacer`](#cb-spacer) · [`cb-thumb`](#cb-thumb) ·
  [`cb-title`](#cb-title) · [`cb-track`](#cb-track)

## 按钮

### `.cb-btn`

变体：`.cb-btn--accent` `.cb-btn--danger` `.cb-btn--icon` `.cb-btn--lg` `.cb-btn--sm` `.cb-btn--subtle`
状态：active / disabled / focus / hover

```html
<button class="cb-btn cb-btn--accent">部署</button>
```

## 输入

### `.cb-calendar`

```html
<div class="cb-calendar" id="calendarDemo" role="group" aria-label="选择部署日期" data-cb-calendar="2026-12-13" data-cb-calendar-today="2026-12-10" data-cb-calendar-disabled="2026-12-21 2026-12-22">
  <div class="cb-calendar-head">
    <button class="cb-calendar-nav" type="button" data-cb-calendar-nav="prev" aria-label="上个月">
      <span class="fluent-icon" aria-hidden="true">&#xE76B;</span></button>
    <span class="cb-calendar-title" aria-live="polite">2026 年 12 月</span>
    <button class="cb-calendar-nav" type="button" data-cb-calendar-nav="next" aria-label="下个月">
      <span class="fluent-icon" aria-hidden="true">&#xE76C;</span></button></div>
  <div class="cb-calendar-weekdays">
    <span>一</span>
    <span>二</span>
    <span>三</span>
    <span>四</span>
    <span>五</span>
    <span>六</span>
    <!-- … 中间省略 -->
  </div>
</div>
```

### `.cb-calendar-day`

变体：`.cb-calendar-day--outside` `.cb-calendar-day--selected` `.cb-calendar-day--today`
状态：disabled / focus / hover

```html
<button class="cb-calendar-day cb-calendar-day--outside" type="button" aria-label="2026年11月30日" aria-pressed="false">30</button>
```

### `.cb-calendar-grid`

```html
<div class="cb-calendar-grid">
  <button class="cb-calendar-day cb-calendar-day--outside" type="button" aria-label="2026年11月30日" aria-pressed="false">30</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月1日" aria-pressed="false">1</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月2日" aria-pressed="false">2</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月3日" aria-pressed="false">3</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月4日" aria-pressed="false">4</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月5日" aria-pressed="false">5</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月6日" aria-pressed="false">6</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月7日" aria-pressed="false">7</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月8日" aria-pressed="false">8</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月9日" aria-pressed="false">9</button>
  <button class="cb-calendar-day cb-calendar-day--today" type="button" aria-label="2026年12月10日" aria-current="date" aria-pressed="false">10</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月11日" aria-pressed="false">11</button>
  <button class="cb-calendar-day" type="button" aria-label="2026年12月12日" aria-pressed="false">12</button>
  <!-- … 中间省略 -->
</div>
```

### `.cb-calendar-head`

```html
<div class="cb-calendar-head">
  <button class="cb-calendar-nav" type="button" data-cb-calendar-nav="prev" aria-label="上个月">
    <span class="fluent-icon" aria-hidden="true">&#xE76B;</span></button>
  <span class="cb-calendar-title" aria-live="polite">2026 年 12 月</span>
  <button class="cb-calendar-nav" type="button" data-cb-calendar-nav="next" aria-label="下个月">
    <span class="fluent-icon" aria-hidden="true">&#xE76C;</span></button></div>
```

### `.cb-calendar-nav`

状态：focus / hover

```html
<button class="cb-calendar-nav" type="button" data-cb-calendar-nav="prev" aria-label="上个月">
  <span class="fluent-icon" aria-hidden="true">&#xE76B;</span></button>
```

### `.cb-calendar-title`

```html
<span class="cb-calendar-title" aria-live="polite">2026 年 12 月</span>
```

### `.cb-calendar-weekdays`

```html
<div class="cb-calendar-weekdays">
  <span>一</span>
  <span>二</span>
  <span>三</span>
  <span>四</span>
  <span>五</span>
  <span>六</span>
  <span>日</span></div>
```

### `.cb-checkbox`

变体：`.cb-checkbox--sm`
状态：checked / focus / hover / indeterminate

```html
<label class="cb-checkbox">
  <input type="checkbox" checked> 已选中</label>
```

### `.cb-combobox`

状态：focus / hover

```html
<div class="cb-combobox" role="combobox" tabindex="0" aria-expanded="false" aria-haspopup="listbox" aria-label="环境">生产环境 <span class="fluent-icon" aria-hidden="true">&#xE70D;</span></div>
```

### `.cb-datepicker`

变体：`.cb-datepicker--placeholder`
子元素：`.cb-icon-end`
状态：disabled / focus / hover

```html
<button class="cb-datepicker" type="button">
  <span class="fluent-icon" aria-hidden="true">&#xE787;</span>
  <span>2026-12-13</span>
  <span class="fluent-icon cb-icon-end" aria-hidden="true">&#xE70D;</span></button>
```

### `.cb-numberbox`

子元素：`.cb-unit` `.cb-val`
状态：focus / hover

```html
<div class="cb-numberbox">
  <button aria-label="增加副本数">&#xE70E;</button>
  <div class="cb-val">3<span class="cb-unit">副本</span></div>
  <button aria-label="减少副本数">&#xE70D;</button></div>
```

### `.cb-radio`

状态：checked / focus

```html
<label class="cb-radio">
  <input type="radio" name="r1" checked> 选项 A</label>
```

### `.cb-searchbox`

状态：focus

```html
<div class="cb-searchbox">
  <span class="fluent-icon" aria-hidden="true">&#xE721;</span>
  <input aria-label="搜索部署" placeholder="搜索部署…"></div>
```

### `.cb-slider`

子元素：`.cb-fill` `.cb-thumb` `.cb-track`
状态：active / disabled / focus / hover

```html
<label class="cb-slider">部署比例（%） <input type="range" id="rollout" name="rollout" min="0" max="100" step="1" value="62"></label>
```

### `.cb-taginput`

子元素：`.cb-title`
状态：focus

```html
<div class="cb-taginput">
  <span class="cb-title">production <span class="fluent-icon" aria-hidden="true">&#xE711;</span></span>
  <span class="cb-title">us-east-1 <span class="fluent-icon" aria-hidden="true">&#xE711;</span></span>
  <input aria-label="添加标签" placeholder="添加标签…"></div>
```

### `.cb-textbox`

变体：`.cb-textbox--error` `.cb-textbox--focused`
状态：disabled / focus / hover

```html
<input class="cb-textbox" id="tbDefault" placeholder="请输入名称">
```

### `.cb-toggle`

状态：checked / disabled / focus

```html
<label class="cb-toggle">
  <input type="checkbox" checked> 自动更新</label>
```

## 容器

### `.cb-card`

```html
<div class="cb-card">
  <div class="spec-row">
    <span class="spec-key">Display 68/92</span>
    <span>构建</span></div>
  <div class="spec-row">
    <span class="spec-key">Title Large 40/52</span>
    <span>部署流水线</span></div>
  <div class="spec-row">
    <span class="spec-key">Title 28/36</span>
    <span>最近部署</span></div>
  <div class="spec-row">
    <span class="spec-key">Subtitle 20/28 · 600</span>
    <span>服务健康度</span></div>
  <div class="spec-row">
    <!-- … 中间省略 -->
  </div>
</div>
```

### `.cb-card-body`

```html
<div class="cb-card-body">最近一次构建于 3 分钟前完成，耗时 1.24s，无警告。</div>
```

### `.cb-card-head`

```html
<div class="cb-card-head">
  <span class="fluent-icon" aria-hidden="true">&#xE9D9;</span>
  <span class="cb-card-title">构建状态</span></div>
```

### `.cb-card-title`

```html
<span class="cb-card-title">构建状态</span>
```

### `.cb-chart-card`

```html
<div class="cb-card cb-chart-card">
  <div class="cb-chart-head">
    <span class="cb-title">每日部署</span>
    <span class="cb-chart-label">近 7 天</span></div>
  <div class="bars" role="img" aria-label="近 7 天每日部署柱状图，周四最高">
    <div class="b">
      <div class="bar"></div>
      <div class="bl">一</div></div>
    <div class="b">
      <div class="bar"></div>
      <div class="bl">二</div></div>
    <div class="b">
      <div class="bar"></div>
      <div class="bl">三</div></div>
    <!-- … 中间省略 -->
  </div>
</div>
```

### `.cb-dialog`

子元素：`.cb-actions` `.cb-confirm-input`

```html
<div class="cb-dialog">
  <h3>删除项目 "api-gateway"？</h3>
  <p>这会永久删除 24 个部署记录、3 个环境变量和全部构建历史。此操作不可撤销。</p>
  <div class="cb-confirm-input cb-field">
    <label for="dlgConfirmDemo">请输入 <span class="cb-code">api-gateway</span> 以确认</label>
    <input class="cb-textbox" id="dlgConfirmDemo" placeholder="api-gateway"></div>
  <div class="cb-actions">
    <button class="cb-btn">取消</button>
    <button class="cb-btn cb-btn--danger" disabled>删除项目</button></div></div>
```

### `.cb-drawer`

子元素：`.cb-body` `.cb-close` `.cb-foot` `.cb-head`

```html
<div class="cb-drawer">
  <div class="cb-head">环境变量 <button class="cb-close" aria-label="关闭">&#xE711;</button></div>
  <div class="cb-body"> 环境变量会在容器启动时注入。敏感值建议改用密钥管理，避免明文出现在配置文件中。 </div>
  <div class="cb-foot">
    <button class="cb-btn">取消</button>
    <button class="cb-btn cb-btn--accent">保存</button></div></div>
```

### `.cb-expander`

子元素：`.cb-expander-chevron`
状态：focus / hover

```html
<details class="cb-expander">
  <summary>自绘部件 · 仅展示外观<span class="cb-expander-chevron" aria-hidden="true">&#xE70D;</span></summary>
  <div class="cb-expander-body">
    <div class="cb-slider" role="img" aria-label="部署比例 62%">
      <div class="cb-track"></div>
      <div class="cb-fill"></div>
      <div class="cb-thumb"></div></div></div></details>
```

### `.cb-expander-body`

```html
<div class="cb-expander-body">
  <div class="cb-slider" role="img" aria-label="部署比例 62%">
    <div class="cb-track"></div>
    <div class="cb-fill"></div>
    <div class="cb-thumb"></div></div></div>
```

### `.cb-expander-chevron`

```html
<span class="cb-expander-chevron" aria-hidden="true">&#xE70D;</span>
```

### `.cb-flyout`

完整的触发器、菜单项和键盘行为见[单层操作菜单](#单层操作菜单)。

```html
<div class="cb-flyout" id="flyout" role="menu" aria-labelledby="flyoutBtn" hidden>
  <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">
    <span class="fluent-icon" aria-hidden="true">&#xE8C8;</span>
    <span>复制</span>
    <span class="cb-accelerator">Ctrl+C</span></button>
  <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">
    <span class="fluent-icon" aria-hidden="true">&#xE70F;</span>
    <span>重命名</span>
    <span class="cb-accelerator">F2</span></button>
  <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1" disabled>
    <span class="fluent-icon" aria-hidden="true">&#xE898;</span>导出</button>
  <div class="cb-menu-sep" role="separator"></div>
  <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">
    <span class="fluent-icon" aria-hidden="true">&#xE74D;</span>
    <!-- … 中间省略 -->
  </button>
</div>
```

### `.cb-flyout-anchor`

变体：`.cb-flyout-anchor--end`
子元素：`.cb-flyout`

完整的触发器、菜单项和键盘行为见[单层操作菜单](#单层操作菜单)。

```html
<div class="cb-flyout-anchor" id="flyoutAnchor" data-cb-menu>
  <button class="cb-btn" id="flyoutBtn" type="button" aria-haspopup="menu" aria-controls="flyout" aria-expanded="false" disabled>更多操作</button>
  <div class="cb-flyout" id="flyout" role="menu" aria-labelledby="flyoutBtn" hidden>
    <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">
      <span class="fluent-icon" aria-hidden="true">&#xE8C8;</span>
      <span>复制</span>
      <span class="cb-accelerator">Ctrl+C</span></button>
    <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">
      <span class="fluent-icon" aria-hidden="true">&#xE70F;</span>
      <span>重命名</span>
      <span class="cb-accelerator">F2</span></button>
    <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1" disabled>
      <span class="fluent-icon" aria-hidden="true">&#xE898;</span>导出</button>
    <div class="cb-menu-sep" role="separator"></div>
    <!-- … 中间省略 -->
  </div>
</div>
```

### `.cb-scrim`

变体：`.cb-scrim--drawer` `.cb-scrim--palette`
子元素：`.cb-dialog`

```html
<div class="cb-scrim cb-scrim--palette" id="paletteScrim" hidden>
  <div class="cb-palette" role="dialog" aria-modal="true" aria-label="命令面板">
    <div class="cb-search">
      <span class="fluent-icon" aria-hidden="true">&#xE721;</span>
      <input id="paletteInput" role="combobox" aria-label="搜索命令" aria-controls="paletteResults" aria-expanded="true" aria-autocomplete="list" placeholder="搜索命令…" autocomplete="off" spellcheck="false"></div>
    <div class="cb-palette-results" id="paletteResults" role="listbox" aria-label="命令">
      <div class="cb-palette-group" role="group" aria-label="命令">命令</div>
      <div class="cb-palette-item" role="option" aria-selected="true" data-label="deploy 当前分支">
        <span class="fluent-icon" aria-hidden="true">&#xE768;</span>
        <span>
          <mark>Deploy</mark> 当前分支</span>
        <span class="cb-accelerator">Ctrl+D</span></div>
      <div class="cb-palette-item" role="option" aria-selected="false" data-label="重新 deploy 上次修订">
        <span class="fluent-icon" aria-hidden="true">&#xE72C;</span>
        <!-- … 中间省略 -->
      </div>
    </div>
  </div>
</div>
```

### `.cb-tooltip`

状态：focus / hover

```html
<div class="cb-tooltip" id="tip1" role="tooltip">部署完成后自动切换流量，无需手动操作</div>
```

### `.cb-tooltip-anchor`

变体：`.cb-tooltip-anchor--bottom` `.cb-tooltip-anchor--right`
子元素：`.cb-tooltip`
状态：focus / hover

```html
<div class="cb-tooltip-anchor">
  <button class="cb-btn cb-btn--icon" aria-label="自动切换流量" aria-describedby="tip1">
    <span class="fluent-icon" aria-hidden="true">&#xE946;</span></button>
  <div class="cb-tooltip" id="tip1" role="tooltip">部署完成后自动切换流量，无需手动操作</div></div>
```

## 列表与表格

### `.cb-bulkbar`

子元素：`.cb-spacer`

下方仅展示局部结构。完整表格、半选及取消逻辑见[列表页全貌](#列表页全貌)。

```html
<div class="cb-bulkbar" hidden>
  <span role="status" data-cb-count></span>
  <span class="cb-spacer"></span>
  <button class="cb-btn cb-btn--subtle cb-btn--sm" type="button" data-cb-clear>取消选择</button></div>
```

### `.cb-datagrid`

子元素：`.cb-mono` `.cb-num` `.cb-sort` `.cb-sort-btn`
状态：focus / hover / selected

下方仅展示局部结构。完整表格、半选及取消逻辑见[列表页全貌](#列表页全貌)。

```html
<div class="cb-datagrid" id="serviceGrid" data-cb-selection>
  <div class="cb-bulkbar" hidden>
    <span role="status" data-cb-count></span>
    <span class="cb-spacer"></span>
    <button class="cb-btn cb-btn--subtle cb-btn--sm" type="button" data-cb-clear>取消选择</button></div>
  <table>
    <caption class="sr-only">服务部署记录</caption>
    <thead>
      <tr>
        <th scope="col">
          <label class="cb-checkbox cb-checkbox--sm">
            <input type="checkbox" data-cb-all disabled aria-label="选择本页全部服务"></label></th>
        <th scope="col" aria-sort="ascending" data-col="1">
          <button class="cb-sort-btn" type="button">服务<span class="cb-sort" aria-hidden="true">&#xE70D;</span></button></th>
        <!-- … 中间省略 -->
      </tr>
    </thead>
  </table>
</div>
```

### `.cb-drag-handle`

状态：active / focus / hover

手柄本身不是按钮。完整列表、上移和下移操作见[拖拽排序](#拖拽排序)。

```html
<span class="cb-drag-handle" aria-hidden="true">
  <span class="fluent-icon" aria-hidden="true">&#xE700;</span></span>
```

### `.cb-dropzone`

变体：`.cb-dropzone--active` `.cb-dropzone--disabled`
状态：hover

```html
<div class="cb-dropzone">
  <span class="fluent-icon cb-dropzone-icon" aria-hidden="true">&#xE898;</span>
  <div class="cb-dropzone-title">把文件拖到这里</div>
  <div class="cb-dropzone-hint">支持 .zip .tar.gz，单个不超过 200 MB</div>
  <div class="cb-dropzone-actions">
    <button class="cb-btn cb-btn--sm">选择文件</button></div></div>
```

### `.cb-dropzone-actions`

```html
<div class="cb-dropzone-actions">
  <button class="cb-btn cb-btn--sm">选择文件</button></div>
```

### `.cb-dropzone-hint`

```html
<div class="cb-dropzone-hint">支持 .zip .tar.gz，单个不超过 200 MB</div>
```

### `.cb-dropzone-icon`

```html
<span class="fluent-icon cb-dropzone-icon" aria-hidden="true">&#xE898;</span>
```

### `.cb-dropzone-title`

```html
<div class="cb-dropzone-title">把文件拖到这里</div>
```

### `.cb-file-item`

子元素：`.cb-meta`

```html
<div class="cb-file-item">
  <span class="fluent-icon" aria-hidden="true">&#xE7C3;</span>
  <span>release-2.3.0.zip</span>
  <span class="cb-meta">18.4 MB</span></div>
```

### `.cb-list-item`

变体：`.cb-list-item--dragging` `.cb-list-item--placeholder`
子元素：`.cb-meta` `.cb-name`
状态：current / focus / hover / selected

```html
<li class="cb-list-item" aria-current="true">
  <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
  <span class="cb-name">api-gateway</span>
  <span class="cb-meta">rev_8f3a91</span>
  <span class="cb-status cb-status--ok">运行中</span></li>
```

### `.cb-listview`

```html
<ul class="cb-listview" aria-label="服务状态">
  <li class="cb-list-item" aria-current="true">
    <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
    <span class="cb-name">api-gateway</span>
    <span class="cb-meta">rev_8f3a91</span>
    <span class="cb-status cb-status--ok">运行中</span></li>
  <li class="cb-list-item">
    <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
    <span class="cb-name">auth-service</span>
    <span class="cb-meta">rev_8f3a8c</span>
    <span class="cb-status cb-status--info">部署中</span></li>
  <li class="cb-list-item">
    <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
    <span class="cb-name">billing-worker</span>
    <!-- … 中间省略 -->
  </li>
</ul>
```

### `.cb-page-btn`

变体：`.cb-page-btn--current`
状态：disabled / focus / hover

```html
<button class="cb-page-btn" type="button" disabled aria-label="上一页">&#xE76B;</button>
```

### `.cb-pagination`

```html
<div class="cb-pagination">
  <span class="cb-pagination-total">共 248 条</span>
  <button class="cb-page-btn" type="button" disabled aria-label="上一页">&#xE76B;</button>
  <button class="cb-page-btn cb-page-btn--current" type="button" aria-current="page">1</button>
  <button class="cb-page-btn" type="button">2</button>
  <button class="cb-page-btn" type="button">3</button>
  <span class="cb-pagination-ellipsis">…</span>
  <button class="cb-page-btn" type="button">25</button>
  <button class="cb-page-btn" type="button" aria-label="下一页">&#xE76C;</button></div>
```

### `.cb-pagination-ellipsis`

```html
<span class="cb-pagination-ellipsis">…</span>
```

### `.cb-pagination-total`

```html
<span class="cb-pagination-total">共 248 条</span>
```

## 展示

### `.cb-avatar`

变体：`.cb-avatar--lg` `.cb-avatar--sm` `.cb-avatar--sq`
子元素：`.cb-dot`

```html
<div class="cb-avatar">张</div>
```

### `.cb-avatar-group`

子元素：`.cb-avatar`

```html
<div class="cb-avatar-group">
  <div class="cb-avatar cb-avatar--sm">A</div>
  <div class="cb-avatar cb-avatar--sm">B</div>
  <div class="cb-avatar cb-avatar--sm">C</div>
  <div class="cb-avatar cb-avatar--sm">+5</div></div>
```

### `.cb-badge`

```html
<span class="cb-badge">3</span>
```

### `.cb-chart-head`

子元素：`.cb-chart-label` `.cb-title`

```html
<div class="cb-chart-head">
  <span class="cb-title">每日部署</span>
  <span class="cb-chart-label">近 7 天</span></div>
```

### `.cb-chart-label`

```html
<span class="cb-chart-label">近 7 天</span>
```

### `.cb-chip`

状态：focus / hover / pressed

```html
<button class="cb-chip" aria-pressed="true">
  <span class="fluent-icon" aria-hidden="true">&#xE73E;</span>生产环境</button>
```

### `.cb-count`

```html
<span class="cb-count">24</span>
```

### `.cb-delta`

变体：`.cb-delta--down` `.cb-delta--flat` `.cb-delta--up`

```html
<div class="cb-delta cb-delta--up">&#x25B2; 12.4% 较昨日</div>
```

### `.cb-dot`

```html
<span class="cb-dot" aria-hidden="true"></span>
```

### `.cb-empty`

子元素：`.cb-btn` `.cb-caption` `.cb-title`

```html
<div class="cb-empty">
  <span class="fluent-icon" aria-hidden="true">&#xE8FD;</span>
  <div class="cb-title">还没有部署记录</div>
  <div class="cb-caption">连接你的代码仓库后，每次推送都会自动触发一次部署。</div>
  <button class="cb-btn cb-btn--accent">连接仓库</button></div>
```

### `.cb-kv`

变体：`.cb-kv--inline`

```html
<div class="cb-kv">
  <div class="cb-kv-item">
    <span class="cb-kv-key">镜像</span>
    <span class="cb-kv-val">ghcr.io/acme/gateway:rev_8f3a91</span></div>
  <div class="cb-kv-item">
    <span class="cb-kv-key">副本数</span>
    <span class="cb-kv-val">3</span></div>
  <div class="cb-kv-item">
    <span class="cb-kv-key">更新策略</span>
    <span class="cb-kv-val">RollingUpdate，最大不可用 1</span></div></div>
```

### `.cb-kv-item`

```html
<div class="cb-kv-item">
  <span class="cb-kv-key">镜像</span>
  <span class="cb-kv-val">ghcr.io/acme/gateway:rev_8f3a91</span></div>
```

### `.cb-kv-key`

```html
<span class="cb-kv-key">镜像</span>
```

### `.cb-kv-val`

```html
<span class="cb-kv-val">ghcr.io/acme/gateway:rev_8f3a91</span>
```

### `.cb-lbl`

```html
<div class="cb-lbl">Default</div>
```

### `.cb-progressbar`

变体：`.cb-progressbar--ind`
子元素：`.cb-fill`

```html
<div class="cb-progressbar" role="progressbar" aria-label="部署进度" aria-valuemin="0" aria-valuemax="100" aria-valuenow="64">
  <div class="cb-fill"></div></div>
```

### `.cb-rating`

变体：`.cb-rating--readonly`

```html
<div class="cb-rating" id="ratingDemo" role="radiogroup" aria-label="服务评分" data-cb-rating="4" data-cb-rating-clear>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="1 星">
    <span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="2 星">
    <span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="3 星">
    <span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="true" tabindex="0" aria-label="4 星">
    <span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="5 星">
    <span class="fluent-icon" aria-hidden="true">&#xE734;</span></button>
  <span class="cb-rating-value">4.0</span></div>
```

### `.cb-rating-star`

变体：`.cb-rating-star--on`
状态：disabled / focus / hover

```html
<button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="1 星">
  <span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
```

### `.cb-rating-value`

```html
<span class="cb-rating-value">4.0</span>
```

### `.cb-ring`

子元素：`.cb-bg` `.cb-fg`

```html
<svg class="cb-ring" width="32" height="32" viewBox="0 0 32 32" role="img" aria-label="环形进度 64%">
  <circle class="cb-bg" cx="16" cy="16" r="14"></circle>
  <circle class="cb-fg" cx="16" cy="16" r="14"></circle></svg>
```

### `.cb-skel-av`

```html
<div class="cb-skeleton cb-skel-av"></div>
```

### `.cb-skel-l1`

```html
<div class="cb-skeleton cb-skel-l1"></div>
```

### `.cb-skel-l2`

```html
<div class="cb-skeleton cb-skel-l2"></div>
```

### `.cb-skel-lines`

```html
<div class="cb-skel-lines">
  <div class="cb-skeleton cb-skel-l1"></div>
  <div class="cb-skeleton cb-skel-l2"></div></div>
```

### `.cb-skel-row`

子元素：`.cb-skel-av` `.cb-skel-l1` `.cb-skel-l2` `.cb-skel-lines`

```html
<div class="cb-skel-row">
  <div class="cb-skeleton cb-skel-av"></div>
  <div class="cb-skel-lines">
    <div class="cb-skeleton cb-skel-l1"></div>
    <div class="cb-skeleton cb-skel-l2"></div></div></div>
```

### `.cb-skeleton`

```html
<div class="cb-skeleton cb-skel-av"></div>
```

### `.cb-stat`

子元素：`.cb-delta` `.cb-lbl` `.cb-unit` `.cb-val`

```html
<div class="cb-card cb-stat">
  <div class="cb-lbl">总请求数</div>
  <div class="cb-val">1,284,930</div>
  <div class="cb-delta cb-delta--up">&#x25B2; 12.4% 较昨日</div></div>
```

### `.cb-status`

变体：`.cb-status--err` `.cb-status--idle` `.cb-status--info` `.cb-status--ok` `.cb-status--warn`

```html
<span class="cb-status cb-status--ok">运行中</span>
```

### `.cb-step`

变体：`.cb-step--active` `.cb-step--done`
子元素：`.cb-dot` `.cb-lbl`

```html
<div class="cb-step cb-step--done">
  <div class="cb-dot" aria-hidden="true">&#xE73E;</div>
  <div class="cb-lbl">选择仓库</div></div>
```

### `.cb-steps`

```html
<div class="cb-steps">
  <div class="cb-step cb-step--done">
    <div class="cb-dot" aria-hidden="true">&#xE73E;</div>
    <div class="cb-lbl">选择仓库</div></div>
  <div class="cb-step cb-step--done">
    <div class="cb-dot" aria-hidden="true">&#xE73E;</div>
    <div class="cb-lbl">配置构建</div></div>
  <div class="cb-step cb-step--active">
    <div class="cb-dot" aria-hidden="true">3</div>
    <div class="cb-lbl">设置环境</div></div>
  <div class="cb-step">
    <div class="cb-dot" aria-hidden="true">4</div>
    <div class="cb-lbl">确认部署</div></div></div>
```

### `.cb-tag`

变体：`.cb-tag--err` `.cb-tag--ok` `.cb-tag--warn`

```html
<span class="cb-tag">production</span>
```

### `.cb-timeline`

```html
<div class="cb-timeline">
  <div class="cb-tl-item cb-tl-item--done">
    <span class="cb-title">构建完成</span>
    <span class="cb-timeline-time">3 分钟前</span>
    <div class="cb-caption">耗时 1.24s，无警告</div></div>
  <div class="cb-tl-item cb-tl-item--active">
    <span class="cb-title">部署中</span>
    <span class="cb-timeline-time">刚刚</span>
    <div class="cb-caption">正在切换到 rev_8f3a91</div></div>
  <div class="cb-tl-item">
    <span class="cb-title">健康检查</span>
    <div class="cb-caption">等待部署完成</div></div></div>
```

### `.cb-timeline-time`

```html
<span class="cb-timeline-time">3 分钟前</span>
```

### `.cb-tl-item`

变体：`.cb-tl-item--active` `.cb-tl-item--done`
子元素：`.cb-caption` `.cb-timeline-time` `.cb-title`

```html
<div class="cb-tl-item cb-tl-item--done">
  <span class="cb-title">构建完成</span>
  <span class="cb-timeline-time">3 分钟前</span>
  <div class="cb-caption">耗时 1.24s，无警告</div></div>
```

### `.cb-unit`

```html
<span class="cb-unit">副本</span>
```

### `.cb-val`

```html
<div class="cb-val">3<span class="cb-unit">副本</span></div>
```

## 导航

### `.cb-breadcrumb`

```html
<nav class="cb-breadcrumb" aria-label="面包屑">
  <a class="cb-breadcrumb-item" href="#">全部项目</a>
  <span class="cb-breadcrumb-sep">/</span>
  <a class="cb-breadcrumb-item" href="#">api-gateway</a>
  <span class="cb-breadcrumb-sep">/</span>
  <a class="cb-breadcrumb-item" href="#">部署记录</a>
  <span class="cb-breadcrumb-sep">/</span>
  <span class="cb-breadcrumb-item cb-breadcrumb-item--current" aria-current="page">rev_8f3a91</span></nav>
```

### `.cb-breadcrumb-item`

变体：`.cb-breadcrumb-item--current`
状态：focus / hover

```html
<a class="cb-breadcrumb-item" href="#">全部项目</a>
```

### `.cb-breadcrumb-sep`

```html
<span class="cb-breadcrumb-sep">/</span>
```

### `.cb-menu-item`

子元素：`.cb-accelerator`
状态：disabled / focus / hover

完整的触发器、菜单项和键盘行为见[单层操作菜单](#单层操作菜单)。

```html
<button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">
  <span class="fluent-icon" aria-hidden="true">&#xE8C8;</span>
  <span>复制</span>
  <span class="cb-accelerator">Ctrl+C</span></button>
```

### `.cb-menu-sep`

```html
<div class="cb-menu-sep" role="separator"></div>
```

### `.cb-nav-group`

```html
<div class="cb-nav-group">数据</div>
```

### `.cb-nav-header`

```html
<div class="cb-nav-header">
  <span class="fluent-icon" aria-hidden="true">&#xE8FD;</span>
  <span>示例应用</span></div>
```

### `.cb-nav-item`

子元素：`.cb-count`
状态：current / focus / hover / selected

```html
<a class="cb-nav-item" href="#" aria-current="page">
  <span class="fluent-icon" aria-hidden="true">&#xE80F;</span>
  <span>概览</span></a>
```

### `.cb-nav-sep`

```html
<div class="cb-nav-sep"></div>
```

### `.cb-navview`

变体：`.cb-navview--flush` `.cb-navview--responsive`

```html
<nav class="cb-navview cb-navview--responsive" aria-label="主导航">
  <div class="cb-nav-header">
    <span class="fluent-icon" aria-hidden="true">&#xE8FD;</span>
    <span>示例应用</span></div>
  <a class="cb-nav-item" href="#" aria-current="page">
    <span class="fluent-icon" aria-hidden="true">&#xE80F;</span>
    <span>概览</span></a>
  <a class="cb-nav-item" href="#">
    <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
    <span>部署</span>
    <span class="cb-count">24</span></a>
  <a class="cb-nav-item" href="#">
    <span class="fluent-icon" aria-hidden="true">&#xE8FD;</span>
    <span>日志</span></a>
  <!-- … 中间省略 -->
</nav>
```

### `.cb-palette`

子元素：`.cb-accelerator` `.cb-foot` `.cb-palette-empty` `.cb-palette-group` `.cb-palette-item` `.cb-palette-results` `.cb-search`
状态：focus / selected

```html
<div class="cb-palette" role="dialog" aria-modal="true" aria-label="命令面板">
  <div class="cb-search">
    <span class="fluent-icon" aria-hidden="true">&#xE721;</span>
    <input id="paletteInput" role="combobox" aria-label="搜索命令" aria-controls="paletteResults" aria-expanded="true" aria-autocomplete="list" placeholder="搜索命令…" autocomplete="off" spellcheck="false"></div>
  <div class="cb-palette-results" id="paletteResults" role="listbox" aria-label="命令">
    <div class="cb-palette-group" role="group" aria-label="命令">命令</div>
    <div class="cb-palette-item" role="option" aria-selected="true" data-label="deploy 当前分支">
      <span class="fluent-icon" aria-hidden="true">&#xE768;</span>
      <span>
        <mark>Deploy</mark> 当前分支</span>
      <span class="cb-accelerator">Ctrl+D</span></div>
    <div class="cb-palette-item" role="option" aria-selected="false" data-label="重新 deploy 上次修订">
      <span class="fluent-icon" aria-hidden="true">&#xE72C;</span>
      <span>重新 <mark>deploy</mark> 上次修订</span>
      <!-- … 中间省略 -->
    </div>
  </div>
</div>
```

### `.cb-palette-empty`

```html
<div class="cb-palette-empty" id="paletteEmpty" role="status" hidden>没有匹配的命令</div>
```

### `.cb-palette-group`

```html
<div class="cb-palette-group" role="group" aria-label="命令">命令</div>
```

### `.cb-palette-item`

状态：focus / selected

```html
<div class="cb-palette-item" role="option" aria-selected="true" data-label="deploy 当前分支">
  <span class="fluent-icon" aria-hidden="true">&#xE768;</span>
  <span>
    <mark>Deploy</mark> 当前分支</span>
  <span class="cb-accelerator">Ctrl+D</span></div>
```

### `.cb-palette-results`

```html
<div class="cb-palette-results" id="paletteResults" role="listbox" aria-label="命令">
  <div class="cb-palette-group" role="group" aria-label="命令">命令</div>
  <div class="cb-palette-item" role="option" aria-selected="true" data-label="deploy 当前分支">
    <span class="fluent-icon" aria-hidden="true">&#xE768;</span>
    <span>
      <mark>Deploy</mark> 当前分支</span>
    <span class="cb-accelerator">Ctrl+D</span></div>
  <div class="cb-palette-item" role="option" aria-selected="false" data-label="重新 deploy 上次修订">
    <span class="fluent-icon" aria-hidden="true">&#xE72C;</span>
    <span>重新 <mark>deploy</mark> 上次修订</span>
    <span class="cb-accelerator">Ctrl+Shift+D</span></div>
  <div class="cb-palette-item" role="option" aria-selected="false" data-label="取消进行中的 deploy">
    <span class="fluent-icon" aria-hidden="true">&#xE71A;</span>
    <span>取消进行中的 <mark>deploy</mark></span></div>
  <!-- … 中间省略 -->
</div>
```

### `.cb-segmented`

变体：`.cb-segmented--block` `.cb-segmented--icons` `.cb-segmented--sm`
状态：disabled / focus / hover / pressed / selected

```html
<div class="cb-segmented">
  <button aria-pressed="true">列表</button>
  <button aria-pressed="false">网格</button>
  <button aria-pressed="false">时间线</button></div>
```

### `.cb-tab`

子元素：`.cb-close`
状态：disabled / focus / hover / selected

以下为单个部件。完整的标签与面板关联及交互见[分段控件的键盘导航](#分段控件的键盘导航)。

```html
<button class="cb-tab" type="button" role="tab" id="serviceOverview" aria-controls="serviceSummary" aria-selected="true" tabindex="0">概览</button>
```

### `.cb-tabpanel`

状态：focus

以下为单个部件。完整的标签与面板关联及交互见[分段控件的键盘导航](#分段控件的键盘导航)。

```html
<div class="cb-tabpanel" id="panelList" role="tabpanel" aria-labelledby="viewList" tabindex="0">
  <ul>
    <li>api-gateway · 3 分钟前</li>
    <li>auth-service · 26 分钟前</li></ul></div>
```

### `.cb-tabs`

以下为单个部件。完整的标签与面板关联及交互见[分段控件的键盘导航](#分段控件的键盘导航)。

```html
<div class="cb-tabs" id="serviceTabs" role="tablist" data-cb-tabs aria-label="api-gateway 服务详情">
  <button class="cb-tab" type="button" role="tab" id="serviceOverview" aria-controls="serviceSummary" aria-selected="true" tabindex="0">概览</button>
  <button class="cb-tab" type="button" role="tab" id="serviceConfig" aria-controls="serviceSettings" aria-selected="false" tabindex="-1">配置</button>
  <button class="cb-tab" type="button" role="tab" id="serviceEnv" aria-controls="serviceVariables" aria-selected="false" tabindex="-1">环境变量</button>
  <button class="cb-tab" type="button" role="tab" id="serviceLogs" aria-controls="serviceEvents" aria-selected="false" tabindex="-1">运行日志</button></div>
```

## 反馈

### `.cb-infobar`

变体：`.cb-infobar--err` `.cb-infobar--info` `.cb-infobar--ok` `.cb-infobar--warn`
子元素：`.cb-body` `.cb-close` `.cb-message` `.cb-title`
状态：hover

完整的关闭逻辑和焦点回退目标见[可关闭的提示条](#可关闭的提示条)。

```html
<div class="cb-infobar cb-infobar--info" data-cb-dismiss="restoreNotices">
  <span class="fluent-icon" aria-hidden="true">&#xE946;</span>
  <div class="cb-body" role="status">
    <div class="cb-title">有可用更新</div>
    <div class="cb-message">版本 1.4.0 已发布，包含 12 项修复。</div></div>
  <button class="cb-close" type="button" aria-label="关闭更新提示" hidden>&#xE711;</button></div>
```

### `.cb-toast`

变体：`.cb-toast--err` `.cb-toast--ok`
子元素：`.cb-body` `.cb-close` `.cb-message` `.cb-title` `.cb-toast-action`
状态：focus / hover

```html
<div class="cb-toast cb-toast--ok">
  <div class="cb-body">
    <div class="cb-title">部署成功</div>
    <div class="cb-message">api-gateway 已切换到 rev_8f3a91</div></div></div>
```

### `.cb-toast-action`

```html
<button class="cb-toast-action">查看日志</button>
```

### `.cb-toast-host`

```html
<div class="cb-toast-host">
  <div class="cb-toast cb-toast--ok" role="status" aria-live="polite">
    <div class="cb-body">
      <div class="cb-title">部署成功</div>
      <div class="cb-message">已切换到 rev_8f3a91</div>
    </div>
    <button class="cb-close" aria-label="关闭">&#xE711;</button>
  </div>
</div>
```

## 树形

### `.cb-tree`

```html
<div class="cb-tree">
  <details class="cb-tree-item" open>
    <summary class="cb-tree-summary">
      <span class="cb-tree-chevron" aria-hidden="true">&#xE76C;</span>
      <span class="fluent-icon" aria-hidden="true">&#xE8B7;</span>
      <span class="cb-lbl">services</span>
      <span class="cb-tree-count">4</span></summary>
    <div class="cb-tree-item cb-tree-indent-1" aria-current="true">
      <span class="cb-tree-chevron" aria-hidden="true"></span>
      <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
      <span class="cb-lbl">api-gateway</span></div>
    <details class="cb-tree-item cb-tree-indent-1">
      <summary class="cb-tree-summary">
        <span class="cb-tree-chevron" aria-hidden="true">&#xE76C;</span>
        <!-- … 中间省略 -->
      </summary>
    </details>
  </details>
</div>
```

### `.cb-tree-chevron`

```html
<span class="cb-tree-chevron" aria-hidden="true">&#xE76C;</span>
```

### `.cb-tree-count`

```html
<span class="cb-tree-count">4</span>
```

### `.cb-tree-indent-1`

```html
<div class="cb-tree-item cb-tree-indent-1" aria-current="true">
  <span class="cb-tree-chevron" aria-hidden="true"></span>
  <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
  <span class="cb-lbl">api-gateway</span></div>
```

### `.cb-tree-indent-2`

```html
<div class="cb-tree-item cb-tree-indent-2">
  <span class="cb-tree-chevron" aria-hidden="true"></span>
  <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
  <span class="cb-lbl">deployment.yaml</span></div>
```

### `.cb-tree-item`

子元素：`.cb-lbl` `.cb-tree-chevron` `.cb-tree-count` `.cb-tree-summary`
状态：current / hover / selected

```html
<details class="cb-tree-item" open>
  <summary class="cb-tree-summary">
    <span class="cb-tree-chevron" aria-hidden="true">&#xE76C;</span>
    <span class="fluent-icon" aria-hidden="true">&#xE8B7;</span>
    <span class="cb-lbl">services</span>
    <span class="cb-tree-count">4</span></summary>
  <div class="cb-tree-item cb-tree-indent-1" aria-current="true">
    <span class="cb-tree-chevron" aria-hidden="true"></span>
    <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
    <span class="cb-lbl">api-gateway</span></div>
  <details class="cb-tree-item cb-tree-indent-1">
    <summary class="cb-tree-summary">
      <span class="cb-tree-chevron" aria-hidden="true">&#xE76C;</span>
      <span class="fluent-icon" aria-hidden="true">&#xE8B7;</span>
      <!-- … 中间省略 -->
    </summary>
  </details>
</details>
```

### `.cb-tree-summary`

状态：focus / hover

```html
<summary class="cb-tree-summary">
  <span class="cb-tree-chevron" aria-hidden="true">&#xE76C;</span>
  <span class="fluent-icon" aria-hidden="true">&#xE8B7;</span>
  <span class="cb-lbl">services</span>
  <span class="cb-tree-count">4</span></summary>
```

## 布局

### `.cb-grid`

变体：`.cb-grid--narrow` `.cb-grid--wide`

```html
<div class="cb-grid">
  <div class="cb-card">api-gateway · 3 分钟前</div>
  <div class="cb-card">auth-service · 26 分钟前</div></div>
```

### `.cb-page`

```html
<div class="cb-page">
  <div class="cb-page-head">
    <div>
      <h1 class="cb-page-title">标题</h1>
      <p class="cb-page-desc">一句话说明</p>
    </div>
    <div class="cb-page-actions">
      <button class="cb-btn cb-btn--accent">新建</button>
    </div>
  </div>
  <!-- 内容 -->
</div>
```

### `.cb-page-actions`

```html
<div class="cb-page-actions">
  <button class="cb-btn">取消</button>
  <button class="cb-btn cb-btn--accent">保存</button>
</div>
```

### `.cb-page-desc`

```html
<p class="cb-page-desc">这一页是干什么的</p>
```

### `.cb-page-head`

```html
<div class="cb-page-head">
  <div>
    <h1 class="cb-page-title">标题</h1>
    <p class="cb-page-desc">说明</p>
  </div>
  <div class="cb-page-actions">…</div>
</div>
```

### `.cb-page-title`

```html
<h1 class="cb-page-title">组件预览</h1>
```

### `.cb-row`

变体：`.cb-row--between` `.cb-row--end`

```html
<div class="cb-row mb-5">
  <button class="cb-btn cb-btn--accent">部署</button>
  <button class="cb-btn">预览</button>
  <button class="cb-btn cb-btn--subtle">取消</button>
  <button class="cb-btn cb-btn--danger">回滚</button>
  <button class="cb-btn" disabled>禁用</button></div>
```

### `.cb-splitter`

变体：`.cb-splitter--active`
状态：focus / hover

```html
<div class="cb-splitter" id="splitterDemo" data-cb-splitter="320" aria-label="调整左窗格宽度" title="拖动或使用左右方向键调整宽度"></div>
```

### `.cb-stack`

变体：`.cb-stack--loose` `.cb-stack--tight`

```html
<div class="cb-stack cb-stack--tight">
  <label for="offsetMs">时间偏移（毫秒）</label>
  <input class="cb-slider" type="range" id="offsetMs" name="offsetMs" min="-20" max="20" step="5" value="-5"></div>
```

### `.cb-toolbar`

```html
<div class="cb-toolbar">
  <button class="cb-btn cb-btn--subtle">筛选</button>
  <span class="cb-toolbar-spacer"></span>
  <button class="cb-btn cb-btn--accent">新建</button>
</div>
```

### `.cb-toolbar-spacer`

```html
<span class="cb-toolbar-spacer"></span>
```

## 通用子元素

### `.cb-accelerator`

```html
<span class="cb-accelerator">Ctrl+C</span>
```

### `.cb-actions`

```html
<div class="cb-actions">
  <button class="cb-btn">取消</button>
  <button class="cb-btn cb-btn--danger" disabled>删除项目</button></div>
```

### `.cb-bg`

```html
<circle class="cb-bg" cx="16" cy="16" r="14"></circle>
```

### `.cb-body`

```html
<div class="cb-body" role="status">
  <div class="cb-title">有可用更新</div>
  <div class="cb-message">版本 1.4.0 已发布，包含 12 项修复。</div></div>
```

### `.cb-caption`

```html
<div class="cb-caption">连接你的代码仓库后，每次推送都会自动触发一次部署。</div>
```

### `.cb-close`

状态：focus / hover

```html
<button class="cb-close" type="button" aria-label="关闭更新提示" hidden>&#xE711;</button>
```

### `.cb-code`

```html
<code class="cb-code">rev_8f3a91</code>
```

### `.cb-confirm-input`

```html
<div class="cb-confirm-input cb-field">
  <label for="dlgConfirmDemo">请输入 <span class="cb-code">api-gateway</span> 以确认</label>
  <input class="cb-textbox" id="dlgConfirmDemo" placeholder="api-gateway"></div>
```

### `.cb-err`

```html
<span class="cb-err" id="tbErrorMsg">
  <span class="fluent-icon" aria-hidden="true">&#xE783;</span>该标签在仓库中不存在</span>
```

### `.cb-fg`

```html
<circle class="cb-fg" cx="16" cy="16" r="14"></circle>
```

### `.cb-field`

子元素：`.cb-err` `.cb-help`

```html
<div class="cb-field">
  <label for="tbDefault">默认</label>
  <input class="cb-textbox" id="tbDefault" placeholder="请输入名称"></div>
```

### `.cb-fill`

```html
<div class="cb-fill"></div>
```

### `.cb-foot`

```html
<div class="cb-foot">
  <span>↑↓ 选择</span>
  <span>↵ 执行</span>
  <span>Esc 关闭</span></div>
```

### `.cb-head`

```html
<div class="cb-head">环境变量 <button class="cb-close" aria-label="关闭">&#xE711;</button></div>
```

### `.cb-help`

```html
<span class="cb-help" id="tbHelpMsg">1024–65535 之间的端口</span>
```

### `.cb-icon-end`

```html
<span class="fluent-icon cb-icon-end" aria-hidden="true">&#xE70D;</span>
```

### `.cb-message`

```html
<div class="cb-message">版本 1.4.0 已发布，包含 12 项修复。</div>
```

### `.cb-meta`

```html
<span class="cb-meta">rev_8f3a91</span>
```

### `.cb-mono`

```html
<td class="cb-mono">rev_8f3a91</td>
```

### `.cb-name`

```html
<span class="cb-name">api-gateway</span>
```

### `.cb-num`

```html
<th scope="col" class="cb-num" aria-sort="none" data-col="5">
  <button class="cb-sort-btn" type="button">耗时<span class="cb-sort" aria-hidden="true">&#xE70D;</span></button></th>
```

### `.cb-search`

状态：focus

```html
<div class="cb-search">
  <span class="fluent-icon" aria-hidden="true">&#xE721;</span>
  <input id="paletteInput" role="combobox" aria-label="搜索命令" aria-controls="paletteResults" aria-expanded="true" aria-autocomplete="list" placeholder="搜索命令…" autocomplete="off" spellcheck="false"></div>
```

### `.cb-sort`

```html
<span class="cb-sort" aria-hidden="true">&#xE70D;</span>
```

### `.cb-sort-btn`

状态：focus / hover

```html
<button class="cb-sort-btn" type="button">服务<span class="cb-sort" aria-hidden="true">&#xE70D;</span></button>
```

### `.cb-spacer`

```html
<span class="cb-spacer"></span>
```

### `.cb-thumb`

状态：active / focus / hover

```html
<div class="cb-thumb"></div>
```

### `.cb-title`

```html
<span class="cb-title">production <span class="fluent-icon" aria-hidden="true">&#xE711;</span></span>
```

### `.cb-track`

```html
<div class="cb-track"></div>
```

## 组合配方

> 单个组件好抄，难的是知道怎么拼。下面是高频组合，
> 以及那些「不写下来就一定会做错」的规则。

### 列表页全貌

**什么时候用**：表格页需要标题、工具条、多选批量操作、翻页

用到：`.cb-page` `.cb-page-head` `.cb-page-title` `.cb-page-desc` `.cb-page-actions` `.cb-toolbar` `.cb-toolbar-spacer` `.cb-datagrid` `.cb-bulkbar` `.cb-checkbox` `.cb-checkbox--sm` `.cb-caption` `.cb-page-btn--current` `.cb-btn--accent` `.cb-btn--subtle` `.cb-btn--sm` `.cb-spacer` `.cb-pagination` `.cb-pagination-total` `.cb-page-btn` `.cb-btn` `.cb-num` `.cb-mono`

- 只在有勾选项时显示批量条，保留表头。当前页的可用行决定全选、半选与未选状态。
- 表头用 data-cb-all；行复选框用 data-cb-row，放在 td 的直接子元素 label 内。普通表格不写 aria-selected。
- 需 JS：在文档末尾运行下方代码或通过 defer 加载 examples/table-selection.js，二选一。筛选、翻页和业务操作由应用接管。
- 分页放在表格**下方**，与表格同宽，`cb-pagination-total` 在最左
- 数字列用 `cb-num`（等宽数字），标识符用 `cb-mono`（等宽字体）
- 工具条里的 `cb-toolbar-spacer` 把右侧按钮推到边上

```html
<div class="cb-page">
  <div class="cb-page-head">
    <div>
      <h1 class="cb-page-title">部署记录</h1>
      <p class="cb-page-desc">最近 30 天共 248 次部署</p>
    </div>
    <div class="cb-page-actions">
      <button type="button" class="cb-btn cb-btn--accent">新建部署</button>
    </div>
  </div>

  <div class="cb-toolbar">
    <button type="button" class="cb-btn cb-btn--subtle cb-btn--sm">筛选</button>
    <span class="cb-toolbar-spacer"></span>
    <span class="cb-caption">按时间倒序</span>
  </div>

  <div class="cb-datagrid" data-cb-selection>
    <div class="cb-bulkbar" hidden>
      <span role="status" data-cb-count></span>
      <span class="cb-spacer"></span>
      <button type="button" class="cb-btn cb-btn--subtle cb-btn--sm" data-cb-clear>取消选择</button>
    </div>
    <table>
      <caption class="sr-only">服务部署记录</caption>
      <thead><tr>
        <th scope="col"><label class="cb-checkbox cb-checkbox--sm"><input type="checkbox" data-cb-all disabled aria-label="选择本页全部服务"></label></th>
        <th scope="col">服务</th><th scope="col">版本</th><th scope="col" class="cb-num">耗时</th>
      </tr></thead>
      <tbody>
        <tr>
          <td><label class="cb-checkbox cb-checkbox--sm"><input type="checkbox" data-cb-row checked aria-label="选择 api-gateway"></label></td>
          <td>api-gateway</td><td class="cb-mono">rev_8f3a91</td><td class="cb-num">1.24s</td>
        </tr>
        <tr>
          <td><label class="cb-checkbox cb-checkbox--sm"><input type="checkbox" data-cb-row aria-label="选择 auth-service"></label></td>
          <td>auth-service</td><td class="cb-mono">rev_8f3a8c</td><td class="cb-num">2.10s</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="cb-pagination" style="margin-top: var(--space-3)">
    <span class="cb-pagination-total">共 248 条</span>
    <button class="cb-page-btn cb-page-btn--current" type="button" aria-current="page">1</button>
    <button class="cb-page-btn" type="button">2</button>
    <button class="cb-page-btn" type="button">3</button>
  </div>
</div>
```

交互：

```js
// 可选配方：只处理当前表格中显式标记且可用的行复选框。排序不改变选择。
document.querySelectorAll('.cb-datagrid[data-cb-selection]').forEach(grid => {
  const all = grid.querySelector(':scope > table > thead [data-cb-all]');
  const bar = grid.querySelector(':scope > .cb-bulkbar');
  const count = bar?.querySelector('[data-cb-count]');
  const clear = bar?.querySelector('[data-cb-clear]');
  if (!all || !count || !clear) return;

  const row = 'input[type="checkbox"][data-cb-row]';
  function sync(check) {
    const boxes = grid.querySelectorAll(`:scope > table > tbody > tr > td > label > ${row}`);
    let enabled = 0, selected = 0;
    for (const box of boxes) {
      const active = box.matches(':enabled');
      if (active) {
        enabled++;
        if (check !== undefined) box.checked = check;
        if (box.checked) selected++;
      }
      // 仅派生视觉标记；不为普通 tr 编造选择语义，也不用父选择器。
      box.closest('tr').toggleAttribute('data-cb-checked', active && box.checked);
    }
    all.disabled = !enabled;
    all.checked = selected > 0 && selected === enabled;
    all.indeterminate = selected > 0 && selected < enabled;
    count.textContent = `已选 ${selected} 项`;
    bar.hidden = selected === 0;
  }

  grid.addEventListener('change', event => {
    if (event.target === all) sync(all.checked);
    else if (event.target.matches(row) && event.target.closest('.cb-datagrid') === grid) sync();
  });
  function cancel() {
    const returnFocus = bar.contains(document.activeElement);
    sync(false);
    if (returnFocus) all.focus();
  }
  clear.addEventListener('click', cancel);
  grid.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || event.defaultPrevented || bar.hidden || event.target.closest('.cb-datagrid') !== grid) return;
    if (event.target !== all && !event.target.matches(row) && !bar.contains(event.target)) return;
    event.preventDefault();
    cancel();
  });
  // reset 事件先于浏览器恢复 checked，等重置完成再读取。
  all.form?.addEventListener('reset', () => requestAnimationFrame(() => sync()));
  sync();
});
```

### 危险操作确认

**什么时候用**：删除、回滚、覆盖这类不可撤销的操作

用到：`.cb-dialog` `.cb-title` `.cb-caption` `.cb-confirm-input` `.cb-field` `.cb-textbox` `.cb-code` `.cb-actions` `.cb-btn`

- **必须让用户手动输入资源名才能确认**，不能只点一下按钮 —— 这是防误触的唯一可靠办法
- 确认按钮用 `cb-btn--danger`，并且默认 `disabled`，输对了才启用
- 取消按钮在左、危险按钮在右（`cb-actions` 已按此排序）
- 文案要写清**具体会失去什么**：「24 个部署记录、3 个环境变量」，不是「此操作不可撤销」

```html
<div class="cb-dialog" id="confirmDialog">
  <h3 class="cb-title">删除项目 api-gateway？</h3>
  <p class="cb-caption">这会永久删除 24 个部署记录、3 个环境变量和全部构建历史。</p>
  <div class="cb-confirm-input cb-field">
    <label for="confirmName">请输入 <span class="cb-code">api-gateway</span> 以确认</label>
    <input id="confirmName" class="cb-textbox" placeholder="api-gateway">
  </div>
  <div class="cb-actions">
    <button class="cb-btn">取消</button>
    <button class="cb-btn cb-btn--danger" disabled>删除项目</button>
  </div>
</div>
```

交互：

```js
(() => {
  const dialog = document.getElementById('confirmDialog');
  const input = dialog.querySelector('.cb-textbox');
  const danger = dialog.querySelector('.cb-btn--danger');
  const WANT = 'api-gateway';

  input.addEventListener('input', () => {
    // 精确匹配，不 trim：资源名里的空格也是名字的一部分
    danger.disabled = input.value !== WANT;
  });
})();
```

### 空状态

**什么时候用**：列表、表格、搜索结果为空

用到：`.cb-empty` `.cb-title` `.cb-caption` `.cb-btn`

- 空状态不是错误 —— 不要用红色，也不要用 `cb-infobar`
- 说明文字要告诉用户**下一步做什么**，不是「暂无数据」
- 最多一个主按钮。多个操作会让人犹豫

```html
<div class="cb-empty">
  <span class="fluent-icon" aria-hidden="true">&#xE8FD;</span>
  <div class="cb-title">还没有部署记录</div>
  <div class="cb-caption">连接你的代码仓库后，每次推送都会自动触发一次部署。</div>
  <button class="cb-btn cb-btn--accent">连接仓库</button>
</div>
```

### 加载中的骨架屏

**什么时候用**：首次加载、切换页面，且能预知大概布局

用到：`.cb-skeleton` `.cb-skel-row` `.cb-skel-av` `.cb-skel-lines` `.cb-skel-l1` `.cb-skel-l2`

- 骨架的形状要**贴近真实内容**。布局对不上比不显示还难受
- 超过 3 条时只画 3 条 + 一个 `cb-skel-row`，不要画满整屏
- 已经加载过的区域改用局部 loading，不要整块换成骨架

```html
<div class="cb-skel-row">
  <div class="cb-skeleton cb-skel-av"></div>
  <div class="cb-skel-lines">
    <div class="cb-skeleton cb-skel-l1"></div>
    <div class="cb-skeleton cb-skel-l2"></div>
  </div>
</div>
```

### 文件上传

**什么时候用**：拖放上传、附件、导入

用到：`.cb-dropzone` `.cb-dropzone-icon` `.cb-dropzone-title` `.cb-dropzone-hint` `.cb-dropzone-actions` `.cb-file-item` `.cb-meta` `.cb-btn`

- 拖入时加 `cb-dropzone--active`，边框从虚线变实线并染成强调色 —— 这是唯一的放置反馈
- 限制条件写在 `cb-dropzone-hint` 里（格式、大小），不要等用户传错了才说
- 已上传的文件用 `cb-file-item` 列在下面，大小放右侧 `cb-meta`
- 不支持时用 `--disabled`，并说明原因（「当前环境不允许上传」），不要只是变灰

```html
<div class="cb-dropzone">
  <span class="fluent-icon cb-dropzone-icon">&#xE898;</span>
  <div class="cb-dropzone-title">把文件拖到这里</div>
  <div class="cb-dropzone-hint">支持 .zip .tar.gz，单个不超过 200 MB</div>
  <div class="cb-dropzone-actions">
    <button class="cb-btn cb-btn--sm">选择文件</button>
  </div>
</div>
<div class="cb-file-item" style="margin-top: var(--space-2)">
  <span class="fluent-icon">&#xE7C3;</span><span>release-2.3.0.zip</span><span class="cb-meta">18.4 MB</span>
</div>
```

交互：

```js
(() => {
  const zone = document.querySelector('.cb-dropzone');

  // dragover 必须 preventDefault，否则浏览器会直接打开文件
  ['dragenter', 'dragover'].forEach((ev) => {
    zone.addEventListener(ev, (e) => {
      e.preventDefault();
      zone.classList.add('cb-dropzone--active');
    });
  });

  ['dragleave', 'drop'].forEach((ev) => {
    zone.addEventListener(ev, (e) => {
      e.preventDefault();
      zone.classList.remove('cb-dropzone--active');
    });
  });

  zone.addEventListener('drop', (e) => {
    const files = [...e.dataTransfer.files];
    // 在这里发起上传。不要在这里改 DOM —— 等上传成功再往列表里加条目，
    // 否则失败的文件会永远留在“已上传”里。
    console.log('待上传', files);
  });
})();
```

### 拖拽排序

**什么时候用**：调整固定列表的优先级或执行顺序。可拖手柄，也可点按或用键盘操作上移、下移按钮。

用到：`.cb-listview` `.cb-list-item` `.cb-drag-handle` `.cb-name` `.cb-meta` `.cb-row` `.cb-btn` `.cb-btn--subtle` `.cb-list-item--dragging`

- 需 JS：在页面末尾放一次下方脚本，或用 defer 加载 examples/sortable.js。仅增强标有 data-cb-sortable 的有序列表；不加载时保留原顺序和位次。
- 每个 li 保留手柄、名称和位次三个部件。仅手柄可拖动，经过行时以中线判断前后，只绘制虚线。放下才移动；取消或放回原位不产生变更。
- 脚本创建带项目名的上移、下移按钮。Tab 定位后用 Enter 或空格激活。到达首尾时保留焦点，阻止无效操作；状态区播报项目名和新位次。
- 在列表上监听 cobalt:reorder，event.detail 提供 item 节点和从 0 起算的 from、to。应用自行保存稳定 ID 对应的顺序并处理失败；示例不访问后端。

```html
<ol class="cb-listview" data-cb-sortable aria-label="服务部署顺序">
  <li class="cb-list-item" data-id="gateway">
    <span class="cb-drag-handle" aria-hidden="true"><span class="fluent-icon" aria-hidden="true">&#xE700;</span></span>
    <span class="cb-name">api-gateway</span>
    <span class="cb-meta">第 1 位</span>
  </li>
  <li class="cb-list-item" data-id="auth">
    <span class="cb-drag-handle" aria-hidden="true"><span class="fluent-icon" aria-hidden="true">&#xE700;</span></span>
    <span class="cb-name">auth-service</span>
    <span class="cb-meta">第 2 位</span>
  </li>
  <li class="cb-list-item" data-id="billing">
    <span class="cb-drag-handle" aria-hidden="true"><span class="fluent-icon" aria-hidden="true">&#xE700;</span></span>
    <span class="cb-name">billing-worker</span>
    <span class="cb-meta">第 3 位</span>
  </li>
</ol>
```

交互：

```js
// 可选配方：固定条目的有序列表。没有脚本时仍能阅读原始顺序。
document.querySelectorAll('ol[data-cb-sortable]').forEach(list => {
  // 先检查整组，避免重复加载或某一项结构不完整时出现半成品控件。
  const initial = [...list.children];
  if (!initial.length || list.querySelector('[data-cb-move]') || initial.some(item =>
    !item.matches('li.cb-list-item') || !item.querySelector('.cb-drag-handle') ||
    !item.querySelector('.cb-name') || !item.querySelector('.cb-meta'))) return;

  const status = document.createElement('span');
  status.className = 'sr-only';
  status.setAttribute('role', 'status');
  list.after(status);
  const name = item => item.querySelector('.cb-name').textContent.trim();
  const itemOf = target => {
    const item = target.closest('.cb-list-item');
    return item?.parentElement === list ? item : null;
  };

  initial.forEach((item, index) => {
    item.querySelector('.cb-drag-handle').draggable = true;
    const actions = document.createElement('span');
    actions.className = 'cb-row';
    for (const [direction, label] of [['up', '上移'], ['down', '下移']]) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'cb-btn cb-btn--subtle';
      button.dataset.cbMove = direction;
      button.textContent = label;
      button.setAttribute('aria-label', `${label} ${name(item)}`);
      actions.append(button);
    }
    item.append(actions);
    update(item, index);
  });

  function update(item, index) {
    item.querySelector('.cb-meta').textContent = `第 ${index + 1} 位`;
    // 保留刚到达边界的按钮焦点，防止连续按键时方向反转。
    item.querySelector('[data-cb-move="up"]').setAttribute('aria-disabled', String(index === 0));
    item.querySelector('[data-cb-move="down"]').setAttribute('aria-disabled', String(index === list.children.length - 1));
  }

  function move(item, before, button) {
    if (before === item || before === item.nextElementSibling) return;
    const rows = list.children;
    const from = Array.prototype.indexOf.call(rows, item);
    list.insertBefore(item, before);
    const to = Array.prototype.indexOf.call(rows, item);
    for (let i = Math.min(from, to); i <= Math.max(from, to); i++) update(rows[i], i);
    button?.focus();
    status.textContent = `${name(item)} 已移至第 ${to + 1} 位，共 ${rows.length} 项`;
    list.dispatchEvent(new CustomEvent('cobalt:reorder', { bubbles: true, detail: { item, from, to } }));
  }
  list.addEventListener('click', event => {
    const button = event.target.closest('button[data-cb-move]');
    const item = itemOf(event.target);
    if (!button || !item || button.getAttribute('aria-disabled') === 'true') return;
    const up = button.dataset.cbMove === 'up';
    const neighbor = up ? item.previousElementSibling : item.nextElementSibling;
    if (neighbor) move(item, up ? neighbor : neighbor.nextElementSibling, button);
  });

  let source = null, marked = null;
  function clearMark() {
    marked?.removeAttribute('data-cb-drop');
    marked = null;
  }
  function finish() {
    clearMark();
    source?.classList.remove('cb-list-item--dragging');
    source = null;
  }
  list.addEventListener('dragstart', event => {
    if (!event.target.matches('.cb-drag-handle') || !event.dataTransfer) return;
    source = itemOf(event.target);
    if (!source) return;
    event.dataTransfer.effectAllowed = 'move';
    event.dataTransfer.setData('text/plain', '');
    source.classList.add('cb-list-item--dragging');
  });
  // 经过行时只标记落点，不重排 DOM；取消、拖出或放回原处无需回滚。
  list.addEventListener('dragover', event => {
    if (!source) return;
    const target = itemOf(event.target);
    if (!target || target === source) return clearMark();
    event.preventDefault();
    const rect = target.getBoundingClientRect();
    const side = event.clientY < rect.top + rect.height / 2 ? 'before' : 'after';
    if (marked === target && marked.dataset.cbDrop === side) return;
    clearMark();
    marked = target;
    marked.dataset.cbDrop = side;
  });
  list.addEventListener('dragleave', event => {
    if (marked && !marked.contains(event.relatedTarget)) clearMark();
  });
  list.addEventListener('drop', event => {
    if (!source) return;
    event.preventDefault();
    const item = source, target = marked;
    const after = target?.dataset.cbDrop === 'after';
    finish();
    if (target && target === itemOf(event.target)) move(item, after ? target.nextElementSibling : target);
  });
  list.addEventListener('dragend', finish);
});
```

### 单层操作菜单

**什么时候用**：一个按钮展开一组命令，操作后关闭；不要把普通导航链接改成菜单。

用到：`.cb-flyout-anchor` `.cb-btn` `.cb-flyout` `.cb-menu-item` `.cb-menu-sep`

- 需 JS：用 defer 加载 examples/flyout.js 或复制以下脚本，二选一。按钮与菜单放在同一个 data-cb-menu 容器内。每组使用不同的 ID。
- 触发器初始 disabled，脚本就绪后启用。菜单项是直属的原生 button，操作绑定到各自的 click。没有可用命令时不展开。
- 上下箭头循环，Home / End 到首尾；隐藏项、禁用项和分隔线不参与导航。Enter 或空格执行当前项。
- Esc 和选中后回到触发器；Tab、Shift+Tab、外部点按或程序移焦正常离开，不拦截页面上的方向键。

```html
<div class="cb-flyout-anchor" data-cb-menu>
  <button class="cb-btn" type="button" id="actionsBtn" aria-haspopup="menu" aria-controls="actionsMenu" aria-expanded="false" disabled>更多操作</button>
  <div class="cb-flyout" id="actionsMenu" role="menu" aria-labelledby="actionsBtn" hidden>
    <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">重命名</button>
    <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1" disabled>导出</button>
    <div class="cb-menu-sep" role="separator"></div>
    <button class="cb-menu-item" type="button" role="menuitem" tabindex="-1">归档</button>
  </div>
</div>
```

交互：

```js
// 可选配方：按钮后紧跟单层菜单，按浏览器原有的 Tab 顺序离开。
document.querySelectorAll('.cb-flyout-anchor[data-cb-menu]').forEach(anchor => {
  const button = anchor.querySelector(':scope > button[aria-haspopup="menu"]');
  const menu = anchor.querySelector(':scope > [role="menu"]');
  if (!menu?.id || button?.getAttribute('aria-controls') !== menu.id || anchor.dataset.cbMenu === 'ready') return;
  anchor.dataset.cbMenu = 'ready';

  const blocked = ':disabled, [aria-disabled="true"], [hidden]';
  const usable = item => !item.matches(blocked) && item.getClientRects().length &&
    getComputedStyle(item).visibility === 'visible';
  const choices = () => [...menu.querySelectorAll(':scope > button[role="menuitem"]')].filter(usable);
  function focusItem(target) {
    const current = menu.querySelector('[role="menuitem"][tabindex="0"]');
    if (current && current !== target) current.tabIndex = -1;
    target.tabIndex = 0;
    target.focus();
  }
  function outside(event) {
    if (!anchor.contains(event.target)) close(false);
  }
  function close(restore) {
    if (menu.hidden) return;
    document.removeEventListener('pointerdown', outside, true);
    button.setAttribute('aria-expanded', 'false');
    menu.hidden = true;
    if (restore) button.focus();
  }
  function open(last = false) {
    menu.hidden = false;
    const available = choices();
    if (!available.length) return close(false);
    button.setAttribute('aria-expanded', 'true');
    document.addEventListener('pointerdown', outside, true);
    focusItem(last ? available.at(-1) : available[0]);
  }
  // 指针按下时不让浏览器提前移焦，避免 click 前误关；激活仍由原生 click 处理。
  anchor.addEventListener('pointerdown', event => {
    if (!menu.hidden && event.button === 0) event.preventDefault();
  });
  button.addEventListener('click', () => menu.hidden ? open() : close(true));
  const plain = event => !event.defaultPrevented && !event.isComposing &&
    !event.ctrlKey && !event.altKey && !event.metaKey && !event.shiftKey;
  button.addEventListener('keydown', event => {
    if (!plain(event) || !['ArrowDown', 'ArrowUp'].includes(event.key)) return;
    event.preventDefault();
    open(event.key === 'ArrowUp');
  });
  menu.addEventListener('focusout', event => {
    if (!menu.contains(event.relatedTarget)) close(false);
  });
  menu.addEventListener('keydown', event => {
    if (menu.hidden || !plain(event)) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      event.stopPropagation();
      close(true);
      return;
    }
    // Enter 和空格交给原生按钮，Tab 和 Shift+Tab 不拦截。
    if (!['ArrowDown', 'ArrowUp', 'Home', 'End'].includes(event.key)) return;
    const available = choices();
    if (!available.length) return close(true);
    const index = available.indexOf(document.activeElement);
    const step = event.key === 'ArrowUp' ? -1 : 1;
    const next = event.key === 'Home' ? 0 : event.key === 'End' ? available.length - 1 :
      (index + step + available.length) % available.length;
    event.preventDefault();
    focusItem(available[next]);
  });
  menu.addEventListener('click', event => {
    const item = event.target.closest('[role="menuitem"]');
    if (menu.hidden || item?.parentElement !== menu) return;
    if (!usable(item)) {
      event.preventDefault();
      event.stopImmediatePropagation();
      return;
    }
    close(true);
  }, true);
  button.disabled = false;
});
```

### 可关闭的提示条

**什么时候用**：页面内需要保留消息，直到用户主动关闭。

用到：`.cb-infobar` `.cb-infobar--warn` `.cb-body` `.cb-title` `.cb-message` `.cb-close`

- 需 JS：用 defer 加载 examples/infobar.js 或复制下方代码。关闭按钮初始 hidden；没有脚本时消息仍然可读。
- 把 role=status 放在正文容器，只有需要立即打断的紧急错误才用 role=alert。关闭按钮、详情链接等操作放在正文外。
- data-cb-dismiss 填外部稳定焦点目标的 ID，不带 #。键盘关闭后优先移至连续相邻的下一条或上一条，再回到指定目标。
- 关闭时元素保留在 DOM 中并发出冒泡事件 cobalt:dismiss。是否记住关闭状态由应用决定。

```html
<div class="cb-infobar cb-infobar--warn" data-cb-dismiss="quotaHeading">
  <span class="fluent-icon" aria-hidden="true">&#xE7BA;</span>
  <div class="cb-body" role="status">
    <div class="cb-title">配额接近上限</div>
    <div class="cb-message">本月已使用 87% 的构建分钟数。</div>
  </div>
  <button class="cb-close" type="button" aria-label="关闭配额提示" hidden>&#xE711;</button>
</div>
<h2 id="quotaHeading" tabindex="-1">本月用量</h2>
```

交互：

```js
// 可选配方：关闭按钮不属于播报区域。未加载脚本时只展示消息。
document.querySelectorAll('.cb-infobar[data-cb-dismiss]').forEach(bar => {
  const button = bar.querySelector(':scope > button.cb-close');
  if (!button || !button.hidden) return;
  button.hidden = false;
  button.addEventListener('click', () => {
    if (bar.hidden) return;
    const restore = bar.contains(document.activeElement);
    bar.hidden = true;
    bar.dispatchEvent(new CustomEvent('cobalt:dismiss', { bubbles: true }));
    if (!restore || (document.activeElement !== document.body && !bar.contains(document.activeElement))) return;
    // 仅在同一组中寻找相邻提示，不跨区域抢走焦点。
    for (const direction of ['nextElementSibling', 'previousElementSibling']) {
      for (let el = bar[direction]; el; el = el[direction]) {
        if (!el.matches('.cb-infobar[data-cb-dismiss]')) break;
        const next = el.querySelector(':scope > button.cb-close:enabled:not([hidden])');
        if (next?.getClientRects().length) {
          next.focus();
          if (document.activeElement === next) return;
        }
      }
    }
    document.getElementById(bar.dataset.cbDismiss)?.focus();
  });
});
```

### 分段控件的键盘导航

**什么时候用**：分段控件或横向标签栏切换本地已有的内容面板。没有面板的筛选用 aria-pressed，不套 tablist。

用到：`.cb-segmented` `.cb-tabs` `.cb-tab` `.cb-tabpanel`

- 每个按钮的 `aria-controls` 指向唯一面板，面板的 `aria-labelledby` 指回按钮；同页复制时同时改两端 ID。
- 只有选中标签 `tabindex="0"`。左右键循环，Home / End 跳到首尾，Tab 进入当前面板。禁用项用原生 `disabled`。
- 要换成普通标签栏，把 `.cb-segmented` 改为 `.cb-tabs` 并给每个按钮加 `.cb-tab`。保留 `data-cb-tabs` 和全部关联属性。
- 需 JS：页面末尾放一次下方脚本或通过 defer 加载 examples/tabs.js，二选一。只处理显式标记、结构固定的组。

```html
<div class="cb-segmented" role="tablist" data-cb-tabs aria-label="部署记录视图">
  <button type="button" role="tab" id="listTab" aria-controls="listPanel" aria-selected="true" tabindex="0">列表</button>
  <button type="button" role="tab" id="timeTab" aria-controls="timePanel" aria-selected="false" tabindex="-1">时间线</button>
</div>
<div class="cb-tabpanel" role="tabpanel" id="listPanel" aria-labelledby="listTab" tabindex="0">api-gateway · 正在运行</div>
<div class="cb-tabpanel" role="tabpanel" id="timePanel" aria-labelledby="timeTab" tabindex="0" hidden>14:32 · api-gateway 部署成功</div>
```

交互：

```js
// 可选配方：只接管显式标记的横向标签组。放在页面末尾，或用 defer 引入一次。
document.querySelectorAll('[data-cb-tabs][role="tablist"]').forEach(group => {
  const tabs = [...group.querySelectorAll(':scope > button[role="tab"]')];
  const panels = tabs.map(tab => document.getElementById(tab.getAttribute('aria-controls')));
  const enabled = tab => !tab.matches(':disabled, [hidden], [aria-disabled="true"]');
  const initial = tabs.find(tab => enabled(tab) && tab.getAttribute('aria-selected') === 'true') || tabs.find(enabled);
  // 配错引用时不要把别组的面板隐藏，也不要留下半初始化的键盘行为。
  if (!initial || panels.some((panel, i) => !tabs[i].id || panel?.getAttribute('role') !== 'tabpanel' ||
      panel.getAttribute('aria-labelledby') !== tabs[i].id)) return;

  function select(target) {
    tabs.forEach((tab, i) => {
      const active = tab === target;
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
      panels[i].hidden = !active;
    });
  }

  group.addEventListener('click', event => {
    const tab = event.target.closest('[role="tab"]');
    if (tabs.includes(tab) && enabled(tab)) {
      select(tab);
      tab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }
  });
  group.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey || event.defaultPrevented) return;
    const { key } = event;
    if (!['Home', 'End', 'ArrowLeft', 'ArrowRight'].includes(key)) return;
    const available = tabs.filter(enabled);
    const index = available.indexOf(event.target);
    if (index < 0) return;
    const last = available.length - 1;
    const forward = (key === 'ArrowRight') !== (getComputedStyle(group).direction === 'rtl');
    const next = key === 'Home' ? 0 : key === 'End' ? last :
      (index + (forward ? 1 : -1) + available.length) % available.length;
    event.preventDefault();
    select(available[next]);
    // 部分可见时 focus() 不一定滚动，宽标签的尾部仍可能被截断。
    available[next].focus({ preventScroll: true });
    available[next].scrollIntoView({ block: 'nearest', inline: 'nearest' });
  });
  select(initial);
});
```

### 可交互评分

**什么时候用**：让用户给服务、内容或结果打 1–5 星；只读展示不需要脚本。

用到：`.cb-rating` `.cb-rating-star` `.cb-rating-star--on` `.cb-rating-value`

- 需 JS：在页面末尾运行下方代码，或用 defer 加载 examples/rating.js，二选一。仅增强带 data-cb-rating 的组；初始值必须是 0 到星数之间的整数，只读组不加载脚本。
- 组是带名称的 radiogroup，星是原生按钮上的 radio。只有选中的星 aria-checked=true 且 tabindex=0；值为 0 时第一颗星进入 Tab 顺序，其他星均为 -1。
- 点击或 Enter / 空格选择。左右、上下键按阅读方向循环并立即选择，Home / End 到首尾；不拦截组合键、Shift 或输入法按键。
- 加 data-cb-rating-clear 后，再次点击已选星或按 Delete / Backspace 可清零，0 表示未评分；清零后第一颗星是唯一 Tab 入口。焦点先更新再派发冒泡的 cobalt:rating（detail 为 { value, previousValue, max }），应用可在监听器中接管焦点；应用负责保存。
- 指针移入时只预览到所指星，离开后恢复已选值，不改变 aria 状态。.cb-rating-value 若存在，脚本会同步显示为一位小数。

```html
<div class="cb-rating" role="radiogroup" aria-label="服务评分" data-cb-rating="4" data-cb-rating-clear>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="1 星"><span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="2 星"><span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="3 星"><span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star cb-rating-star--on" type="button" role="radio" aria-checked="true" tabindex="0" aria-label="4 星"><span class="fluent-icon" aria-hidden="true">&#xE735;</span></button>
  <button class="cb-rating-star" type="button" role="radio" aria-checked="false" tabindex="-1" aria-label="5 星"><span class="fluent-icon" aria-hidden="true">&#xE734;</span></button>
  <span class="cb-rating-value">4.0</span>
</div>
```

交互：

```js
// 可选配方：只增强带有 data-cb-rating 的评分组。值变化后由应用保存。
document.querySelectorAll('.cb-rating[data-cb-rating]').forEach(group => {
  const stars = [...group.children].filter(el => el.matches('button.cb-rating-star'));
  const raw = group.getAttribute('data-cb-rating');
  const max = stars.length;
  if (!max || !/^(0|[1-9]\d*)$/.test(raw || '') || Number(raw) > max ||
      group.classList.contains('cb-rating--readonly') || stars.some(star => star.disabled) ||
      group.dataset.cbRatingReady === 'true' ||
      (!group.getAttribute('aria-label') && !group.getAttribute('aria-labelledby')) ||
      stars.some(star => !star.getAttribute('aria-label') && !star.getAttribute('aria-labelledby'))) return;

  group.dataset.cbRatingReady = 'true';
  group.setAttribute('role', 'radiogroup');
  const valueLabel = group.querySelector(':scope > .cb-rating-value');
  const clearable = group.hasAttribute('data-cb-rating-clear');
  let value = Number(raw);
  let preview = -1;
  let tabStop = value > 0 ? value - 1 : 0;

  // fill 可以是临时预览值；选中状态、Tab 入口与事件值始终跟随已提交的 value。
  function paint(fill = value) {
    group.setAttribute('data-cb-rating', String(value));
    stars.forEach((star, i) => {
      const on = i < fill;
      star.classList.toggle('cb-rating-star--on', on);
      star.setAttribute('role', 'radio');
      star.setAttribute('aria-checked', String(i === value - 1));
      star.tabIndex = i === tabStop ? 0 : -1;
      const icon = star.querySelector('.fluent-icon');
      if (icon) icon.textContent = String.fromCodePoint(on ? 0xE735 : 0xE734);
    });
    if (valueLabel) valueLabel.textContent = value.toFixed(1);
  }

  // 焦点先落在目标星，再派发事件：应用监听器可以移动焦点，不被组件事后抢回。
  function focusStar(next) {
    stars[Math.max(0, next - 1)].focus({ preventScroll: true });
  }

  function select(next) {
    if (next === value) return;
    const previousValue = value;
    value = next;
    tabStop = next > 0 ? next - 1 : 0;
    preview = -1;
    paint();
    group.dispatchEvent(new CustomEvent('cobalt:rating', {
      bubbles: true,
      detail: { value, previousValue, max },
    }));
  }

  group.addEventListener('click', event => {
    if (event.defaultPrevented) return;
    const star = event.target.closest('button.cb-rating-star');
    const index = stars.indexOf(star);
    if (index < 0) return;
    const next = clearable && value === index + 1 ? 0 : index + 1;
    focusStar(next);
    select(next);
  });

  group.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.isComposing || event.altKey ||
        event.ctrlKey || event.metaKey || event.shiftKey) return;
    const star = event.target.closest('button.cb-rating-star');
    const index = stars.indexOf(star);
    if (index < 0) return;
    const rtl = getComputedStyle(group).direction === 'rtl';
    const step = event.key === 'ArrowRight' ? (rtl ? -1 : 1) :
      event.key === 'ArrowLeft' ? (rtl ? 1 : -1) :
        event.key === 'ArrowDown' ? 1 : event.key === 'ArrowUp' ? -1 : 0;
    let next;
    if (step) next = ((index + step + max) % max) + 1;
    else if (event.key === 'Home') next = 1;
    else if (event.key === 'End') next = max;
    else if (clearable && (event.key === 'Delete' || event.key === 'Backspace')) next = 0;
    else return;
    event.preventDefault();
    focusStar(next);
    select(next);
  });

  // 指针只预览颜色与字形，不改 aria-checked、Tab 入口或应用状态。
  group.addEventListener('pointermove', event => {
    if (event.pointerType === 'touch') return;
    const star = event.target.closest('button.cb-rating-star');
    const index = stars.indexOf(star);
    if (index === preview) return;
    preview = index;
    paint(preview >= 0 ? preview + 1 : value);
  });
  group.addEventListener('pointerleave', () => {
    if (preview < 0) return;
    preview = -1;
    paint();
  });

  paint();
});
```

### 可交互日历

**什么时候用**：选择部署、截止或发布日期的单月日历；只需要静态展示时不用加载脚本。

用到：`.cb-calendar` `.cb-calendar-head` `.cb-calendar-nav` `.cb-calendar-title` `.cb-calendar-weekdays` `.cb-calendar-grid` `.cb-calendar-day` `.cb-calendar-day--outside` `.cb-calendar-day--today` `.cb-calendar-day--selected`

- 需 JS：在页面末尾运行下方代码，或用 defer 加载 examples/calendar.js，二选一。只增强带 data-cb-calendar 的 .cb-calendar；值为 YYYY-MM-DD，留空表示未选。
- data-cb-calendar-today 覆盖“今天”标记，省略时用本地日期；data-cb-calendar-disabled 用空白分隔禁用日期。初始值非法或落在禁用日期时按未选择处理并清空属性，日历仍会初始化。本配方只增强日历，DatePicker 触发器的弹出、收起和焦点返回由应用管理。
- 月份标题是 aria-live；每个日期按钮有完整年月日，选中用 aria-pressed=true 与 --selected，今天用 aria-current=date 与 --today。点击相邻月日期会切换视图并选中。
- 方向键按天或周移动，Home / End 到本周内首个 / 最后一个可用日（不越出本周），PageUp / PageDown 换月，Shift+PageUp / Shift+PageDown 换年；跳过禁用日期。方向键只移动焦点，Enter 或空格才选择。
- 初始及月份按钮切换后，Tab 停靠点为选中日（没有选中时为今天或本月第一个可用日）；方向键移动后停靠点跟随当前焦点日，其余日期 tabIndex=-1。改选派发冒泡的 cobalt:datechange（value、previousValue），视图变化派发 cobalt:monthchange（year、month，month 为 1–12）；保存由应用负责。

```html
<div class="cb-calendar" id="calendarDemo" role="group" aria-label="选择部署日期" data-cb-calendar="2026-12-13" data-cb-calendar-today="2026-12-10" data-cb-calendar-disabled="2026-12-21 2026-12-22">
  <div class="cb-calendar-head">
    <button class="cb-calendar-nav" type="button" data-cb-calendar-nav="prev" aria-label="上个月"><span class="fluent-icon" aria-hidden="true">&#xE76B;</span></button>
    <span class="cb-calendar-title" aria-live="polite">2026 年 12 月</span>
    <button class="cb-calendar-nav" type="button" data-cb-calendar-nav="next" aria-label="下个月"><span class="fluent-icon" aria-hidden="true">&#xE76C;</span></button>
  </div>
  <div class="cb-calendar-weekdays">
    <span>一</span><span>二</span><span>三</span><span>四</span><span>五</span><span>六</span><span>日</span>
  </div>
  <div class="cb-calendar-grid">
    <button class="cb-calendar-day cb-calendar-day--outside" type="button" aria-label="2026年11月30日" aria-pressed="false">30</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月1日" aria-pressed="false">1</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月2日" aria-pressed="false">2</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月3日" aria-pressed="false">3</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月4日" aria-pressed="false">4</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月5日" aria-pressed="false">5</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月6日" aria-pressed="false">6</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月7日" aria-pressed="false">7</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月8日" aria-pressed="false">8</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月9日" aria-pressed="false">9</button>
    <button class="cb-calendar-day cb-calendar-day--today" type="button" aria-label="2026年12月10日" aria-current="date" aria-pressed="false">10</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月11日" aria-pressed="false">11</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月12日" aria-pressed="false">12</button>
    <button class="cb-calendar-day cb-calendar-day--selected" type="button" aria-label="2026年12月13日" aria-pressed="true">13</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月14日" aria-pressed="false">14</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月15日" aria-pressed="false">15</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月16日" aria-pressed="false">16</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月17日" aria-pressed="false">17</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月18日" aria-pressed="false">18</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月19日" aria-pressed="false">19</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月20日" aria-pressed="false">20</button>
    <button class="cb-calendar-day" type="button" disabled aria-label="2026年12月21日" aria-pressed="false">21</button>
    <button class="cb-calendar-day" type="button" disabled aria-label="2026年12月22日" aria-pressed="false">22</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月23日" aria-pressed="false">23</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月24日" aria-pressed="false">24</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月25日" aria-pressed="false">25</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月26日" aria-pressed="false">26</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月27日" aria-pressed="false">27</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月28日" aria-pressed="false">28</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月29日" aria-pressed="false">29</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月30日" aria-pressed="false">30</button>
    <button class="cb-calendar-day" type="button" aria-label="2026年12月31日" aria-pressed="false">31</button>
    <button class="cb-calendar-day cb-calendar-day--outside" type="button" aria-label="2027年1月1日" aria-pressed="false">1</button>
    <button class="cb-calendar-day cb-calendar-day--outside" type="button" aria-label="2027年1月2日" aria-pressed="false">2</button>
    <button class="cb-calendar-day cb-calendar-day--outside" type="button" aria-label="2027年1月3日" aria-pressed="false">3</button>
  </div>
</div>
```

交互：

```js
// 可选配方：只增强带有 data-cb-calendar 的日历。日期用 YYYY-MM-DD。
document.querySelectorAll('.cb-calendar[data-cb-calendar]').forEach(calendar => {
  const head = calendar.querySelector(':scope > .cb-calendar-head');
  const grid = calendar.querySelector(':scope > .cb-calendar-grid');
  const title = head?.querySelector(':scope > .cb-calendar-title');
  const prev = head?.querySelector(':scope > [data-cb-calendar-nav="prev"]');
  const next = head?.querySelector(':scope > [data-cb-calendar-nav="next"]');
  if (!head || !grid || !title || !prev || !next || calendar.dataset.cbCalendarReady === 'true' ||
      (!calendar.getAttribute('aria-label') && !calendar.getAttribute('aria-labelledby'))) return;

  const DAY = 86400000;
  const pad = n => String(n).padStart(2, '0');
  const iso = (y, m, d) => `${String(y).padStart(4, '0')}-${pad(m)}-${pad(d)}`;
  const parse = value => {
    const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(value || '');
    if (!match) return null;
    const [y, m, d] = match.slice(1).map(Number);
    const time = Date.UTC(y, m - 1, d);
    const date = new Date(time);
    if (y < 1000 || date.getUTCFullYear() !== y || date.getUTCMonth() !== m - 1 || date.getUTCDate() !== d) return null;
    return { y, m, d, time, key: iso(y, m, d) };
  };
  const localToday = () => {
    const now = new Date();
    return iso(now.getFullYear(), now.getMonth() + 1, now.getDate());
  };

  const rawSelected = calendar.getAttribute('data-cb-calendar') || '';
  const selectedStart = parse(rawSelected);
  const today = parse(calendar.getAttribute('data-cb-calendar-today'))?.key || localToday();
  const todayDate = parse(today);
  const disabled = new Set((calendar.getAttribute('data-cb-calendar-disabled') || '')
    .split(/\s+/).filter(Boolean).map(parse).filter(Boolean).map(date => date.key));
  let selected = selectedStart?.key || null;
  if (selected && disabled.has(selected)) selected = null;
  calendar.setAttribute('data-cb-calendar', selected || '');

  const daysInMonth = (y, m) => new Date(Date.UTC(y, m, 0)).getUTCDate();
  const addDays = (key, delta) => {
    const date = new Date(parse(key).time + delta * DAY);
    return iso(date.getUTCFullYear(), date.getUTCMonth() + 1, date.getUTCDate());
  };
  const firstEnabled = (y, m) => {
    for (let d = 1; d <= daysInMonth(y, m); d++) {
      const key = iso(y, m, d);
      if (!disabled.has(key)) return key;
    }
    return null;
  };
  const findEnabled = (key, direction) => {
    let current = key;
    for (let i = 0; i < 366; i++) {
      if (!disabled.has(current)) return current;
      current = addDays(current, direction);
    }
    return null;
  };
  const enabledInMonth = (y, m, day, direction) => {
    const last = daysInMonth(y, m);
    for (let d = day; d >= 1 && d <= last; d += direction) {
      const key = iso(y, m, d);
      if (!disabled.has(key)) return key;
    }
    for (let d = day - direction; d >= 1 && d <= last; d -= direction) {
      const key = iso(y, m, d);
      if (!disabled.has(key)) return key;
    }
    return null;
  };
  const scanEnabled = (startKey, endKey, direction) => {
    for (let key = startKey; direction > 0 ? key <= endKey : key >= endKey; key = addDays(key, direction)) {
      if (!disabled.has(key)) return key;
    }
    return null;
  };

  const start = selectedStart || parse(today);
  let viewYear = start.y;
  let viewMonth = start.m;
  let tabStop = selected || (todayDate.y === viewYear && todayDate.m === viewMonth && !disabled.has(today)
    ? today : firstEnabled(viewYear, viewMonth));

  const emit = (type, detail) => calendar.dispatchEvent(new CustomEvent(type, { bubbles: true, detail }));
  const focusDay = key => {
    const button = [...grid.children].find(day => day.dataset.cbDate === key);
    if (button && !button.disabled) button.focus({ preventScroll: true });
  };
  const setTabStop = key => {
    tabStop = key;
    for (const button of grid.children) {
      button.tabIndex = button.dataset.cbDate === key && !button.disabled ? 0 : -1;
    }
  };

  function render() {
    title.textContent = `${viewYear} 年 ${viewMonth} 月`;
    const first = Date.UTC(viewYear, viewMonth - 1, 1);
    const offset = (new Date(first).getUTCDay() + 6) % 7;
    const total = Math.ceil((offset + daysInMonth(viewYear, viewMonth)) / 7) * 7;
    const fragment = document.createDocumentFragment();
    for (let i = 0; i < total; i++) {
      const date = new Date(first + (i - offset) * DAY);
      const y = date.getUTCFullYear(), m = date.getUTCMonth() + 1, d = date.getUTCDate();
      const key = iso(y, m, d);
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'cb-calendar-day' +
        (m !== viewMonth ? ' cb-calendar-day--outside' : '') +
        (key === today ? ' cb-calendar-day--today' : '') +
        (key === selected ? ' cb-calendar-day--selected' : '');
      button.dataset.cbDate = key;
      button.textContent = String(d);
      button.setAttribute('aria-label', `${y}年${m}月${d}日`);
      button.setAttribute('aria-pressed', String(key === selected));
      if (key === today) button.setAttribute('aria-current', 'date');
      if (disabled.has(key)) button.disabled = true;
      button.tabIndex = key === tabStop && !button.disabled ? 0 : -1;
      fragment.appendChild(button);
    }
    grid.replaceChildren(fragment);
  }

  function showMonth(year, month) {
    const date = new Date(Date.UTC(year, month - 1, 1));
    const y = date.getUTCFullYear(), m = date.getUTCMonth() + 1;
    const selectedDate = parse(selected);
    const target = selectedDate && selectedDate.y === y && selectedDate.m === m
      ? selected
      : (todayDate.y === y && todayDate.m === m && !disabled.has(today) ? today : firstEnabled(y, m));
    const changed = y !== viewYear || m !== viewMonth;
    viewYear = y;
    viewMonth = m;
    tabStop = target;
    render();
    if (changed) emit('cobalt:monthchange', { year: y, month: m });
  }

  function chooseDate(key) {
    const date = parse(key);
    if (!date || disabled.has(key)) return;
    const previousValue = selected;
    const changedMonth = date.y !== viewYear || date.m !== viewMonth;
    const changedValue = selected !== key;
    viewYear = date.y;
    viewMonth = date.m;
    tabStop = key;
    if (changedValue) {
      selected = key;
      calendar.setAttribute('data-cb-calendar', key);
    }
    render();
    focusDay(key);
    if (changedMonth) emit('cobalt:monthchange', { year: viewYear, month: viewMonth });
    if (changedValue) emit('cobalt:datechange', { value: key, previousValue });
  }

  prev.addEventListener('click', () => showMonth(viewYear, viewMonth - 1));
  next.addEventListener('click', () => showMonth(viewYear, viewMonth + 1));
  grid.addEventListener('click', event => {
    if (event.defaultPrevented) return;
    const button = event.target.closest('button.cb-calendar-day');
    if (button && button.parentElement === grid && !button.disabled) chooseDate(button.dataset.cbDate);
  });
  grid.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.isComposing || event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.shiftKey && event.key !== 'PageUp' && event.key !== 'PageDown') return;
    const button = event.target.closest('button.cb-calendar-day');
    if (!button || button.parentElement !== grid) return;
    const current = parse(button.dataset.cbDate);
    if (!current) return;
    let target = null;
    if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(event.key)) {
      const rtl = getComputedStyle(grid).direction === 'rtl';
      const delta = event.key === 'ArrowUp' ? -7 : event.key === 'ArrowDown' ? 7 :
        event.key === 'ArrowLeft' ? (rtl ? 1 : -1) : (rtl ? -1 : 1);
      target = findEnabled(addDays(current.key, delta), delta < 0 ? -1 : 1);
    } else if (event.key === 'Home' || event.key === 'End') {
      const weekday = (new Date(current.time).getUTCDay() + 6) % 7;
      const weekStart = addDays(current.key, -weekday);
      const weekEnd = addDays(current.key, 6 - weekday);
      target = event.key === 'Home'
        ? scanEnabled(weekStart, weekEnd, 1)
        : scanEnabled(weekEnd, weekStart, -1);
    } else if (event.key === 'PageUp' || event.key === 'PageDown') {
      const months = (event.key === 'PageDown' ? 1 : -1) * (event.shiftKey ? 12 : 1);
      const date = new Date(Date.UTC(current.y, current.m - 1 + months, 1));
      const y = date.getUTCFullYear(), m = date.getUTCMonth() + 1;
      target = enabledInMonth(y, m, Math.min(current.d, daysInMonth(y, m)), months > 0 ? 1 : -1);
    } else return;
    if (!target) return;
    event.preventDefault();
    const nextDate = parse(target);
    if (nextDate.y !== viewYear || nextDate.m !== viewMonth) {
      viewYear = nextDate.y;
      viewMonth = nextDate.m;
      tabStop = target;
      render();
      focusDay(target);
      emit('cobalt:monthchange', { year: viewYear, month: viewMonth });
    } else {
      setTabStop(target);
      focusDay(target);
    }
  });

  calendar.setAttribute('role', 'group');
  if (!title.hasAttribute('aria-live')) title.setAttribute('aria-live', 'polite');
  calendar.dataset.cbCalendarReady = 'true';
  render();
});
```

### 可调整窗格分隔条

**什么时候用**：左右两栏需要用户调整宽度时；只做视觉分隔不需要脚本。

用到：`.cb-splitter` `.cb-splitter--active`

- 需 JS：用 defer 加载 examples/splitter.js 或复制下方代码，二选一。只增强带 data-cb-splitter 的 .cb-splitter；两侧直接兄弟，同一单行 flex 容器只放一个分隔条（多栏用嵌套 flex）。
- 后一个窗格必须已经可伸缩：flex-grow / flex-shrink 大于 0、min-width:0、max-width:none，否则脚本保持静态。脚本只接管前一个窗格的 flex / min-width / max-width / box-sizing，不改写后窗格。
- data-cb-splitter 是双击复位的像素宽度（数字或数字+px）；省略或非法时保留当前宽度并把 min/max 范围扩到包含它。data-cb-splitter-min / max 覆盖 --pane-min / --pane-max（默认 240 / 480）。
- 脚本补 role=separator、aria-orientation=vertical、aria-valuenow/min/max 与 tabindex。左右方向键按阅读方向调整 8px，Shift 加方向键调整 32px；到达边界不派发事件。像素宽度不随容器自动重排，窄屏用媒体查询或布局切换。
- 拖动时临时加 cb-splitter--active，松开且宽度有变才派发冒泡的 cobalt:resize（detail 为 { width, previousWidth, min, max }）；键盘和双击也派发。取消或失焦会恢复原宽。未加载脚本时只保留 1px 外观和 9px 命中区。

```html
<div style="display:flex;height:160px;border:1px solid var(--card-stroke-default);border-radius:var(--corner-control);overflow:hidden">
  <div style="flex:0 0 320px;min-width:0;padding:12px">左窗格</div>
  <div class="cb-splitter" data-cb-splitter="320" aria-label="调整左窗格宽度"></div>
  <div style="flex:1;min-width:0;padding:12px">右窗格</div>
</div>
```

交互：

```js
// 可选配方：只增强带 data-cb-splitter 的分隔条。
// 约定：同一 flex 容器只放一个分隔条；前一个兄弟是受控窗格，后一个兄弟必须已经可伸缩
// （flex-grow > 0、flex-shrink > 0、min-width:0、max-width:none）。
// 不满足约定时保持静态，不修改任何窗格。
document.querySelectorAll('.cb-splitter[data-cb-splitter]').forEach(splitter => {
  if (splitter.dataset.cbSplitterReady === 'true') return;
  if (!splitter.getAttribute('aria-label') && !splitter.getAttribute('aria-labelledby')) return;

  const parent = splitter.parentElement;
  const start = splitter.previousElementSibling;
  const end = splitter.nextElementSibling;
  if (!parent || !start || !end) return;

  // 一个容器里出现多个可拖动分隔条时，简单的两栏算法无法同时维护三栏；留给嵌套 flex。
  const splitters = Array.from(parent.children).filter(child =>
    child.matches('.cb-splitter[data-cb-splitter]'));
  if (splitters.length !== 1) return;

  const parentStyle = getComputedStyle(parent);
  const flexDirection = parentStyle.flexDirection;
  if (!/^(inline-)?flex$/.test(parentStyle.display) ||
      (flexDirection !== 'row' && flexDirection !== 'row-reverse') ||
      parentStyle.flexWrap !== 'nowrap') return;

  // 只接管 start 的尺寸；end 必须由页面自己声明为可伸缩，避免把固定宽度的右栏悄悄改掉。
  const endStyle = getComputedStyle(end);
  if (!(Number.parseFloat(endStyle.flexGrow) > 0) ||
      !(Number.parseFloat(endStyle.flexShrink) > 0) ||
      endStyle.minWidth !== '0px' || endStyle.maxWidth !== 'none') return;

  const numberOr = (value, fallback) => {
    const parsed = Number.parseFloat(value);
    return Number.isFinite(parsed) ? parsed : fallback;
  };
  const strictNumber = value => {
    if (typeof value !== 'string' || value.trim() === '') return null;
    const match = /^\d+(?:\.\d+)?(?:px)?$/i.exec(value.trim());
    if (!match) return null;
    const parsed = Number.parseFloat(match[0]);
    return Number.isFinite(parsed) ? parsed : null;
  };

  const style = getComputedStyle(splitter);
  let min = Math.max(0, strictNumber(splitter.dataset.cbSplitterMin) ??
    numberOr(style.getPropertyValue('--pane-min'), 240));
  let max = Math.max(0, strictNumber(splitter.dataset.cbSplitterMax) ??
    numberOr(style.getPropertyValue('--pane-max'), 480));
  if (min > max) [min, max] = [max, min];

  const startStyle = getComputedStyle(start);
  const measured = start.getBoundingClientRect().width;
  const basis = numberOr(startStyle.flexBasis, 0);
  const cssWidth = numberOr(startStyle.width, 0);
  // 隐藏的窗格测不到 rect 宽度，退回 flex-basis / width，避免首次打开时把它改成 320。
  const currentWidth = Math.round(measured > 0 ? measured : (basis > 0 ? basis : (cssWidth > 0 ? cssWidth : 0)));
  const requested = strictNumber(splitter.dataset.cbSplitter);
  let defaultWidth;
  if (requested !== null) {
    defaultWidth = Math.round(Math.min(max, Math.max(min, requested)));
  } else if (currentWidth > 0) {
    // 省略或非法值：保留页面当前宽度；若它超出配置范围，扩展范围来包含它，而不是在加载时跳变。
    defaultWidth = currentWidth;
    min = Math.min(min, currentWidth);
    max = Math.max(max, currentWidth);
  } else {
    defaultWidth = Math.round(Math.min(max, Math.max(min, 320)));
  }

  splitter.dataset.cbSplitterReady = 'true';
  splitter.setAttribute('role', 'separator');
  splitter.setAttribute('aria-orientation', 'vertical');
  splitter.setAttribute('aria-valuemin', String(min));
  splitter.setAttribute('aria-valuemax', String(max));
  splitter.tabIndex = 0;

  // start 的尺寸完全由脚本维护，确保 aria-valuenow 与实际宽度一致。
  start.style.boxSizing = 'border-box';
  start.style.minWidth = '0';
  start.style.maxWidth = 'none';

  // 每次事件读取方向：运行期切 dir 后不需要重新初始化。
  const startOnRight = () => {
    const current = getComputedStyle(parent);
    return (current.direction === 'rtl') !== (current.flexDirection === 'row-reverse');
  };
  let width = defaultWidth;
  let drag = null;

  const paint = () => {
    start.style.flex = `0 0 ${width}px`;
    splitter.setAttribute('aria-valuenow', String(width));
  };
  const emit = previous => {
    splitter.dispatchEvent(new CustomEvent('cobalt:resize', {
      bubbles: true,
      detail: { width, previousWidth: previous, min, max },
    }));
  };
  const resize = next => {
    if (!Number.isFinite(next)) return false;
    const target = Math.round(Math.min(max, Math.max(min, next)));
    if (target === width) return false;
    width = target;
    paint();
    return true;
  };

  splitter.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.isComposing || event.altKey ||
        event.ctrlKey || event.metaKey || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    const step = (event.key === 'ArrowRight' ? 1 : -1) *
      (startOnRight() ? -1 : 1) * (event.shiftKey ? 32 : 8);
    event.preventDefault();
    const previous = width;
    if (resize(width + step)) emit(previous);
  });

  splitter.addEventListener('dblclick', event => {
    if (event.defaultPrevented) return;
    event.preventDefault();
    const previous = width;
    if (resize(defaultWidth)) emit(previous);
  });

  const move = event => {
    if (!drag || event.pointerId !== drag.id) return;
    const delta = (event.clientX - drag.x) * (drag.rtl ? -1 : 1);
    resize(drag.width + delta);
  };
  const finish = (event, commit) => {
    if (!drag || (event.pointerId !== undefined && event.pointerId !== drag.id)) return;
    const { id, width: previous, userSelect } = drag;
    const changed = width !== previous;
    drag = null;
    if (!commit) {
      width = previous;
      paint();
    }
    splitter.classList.remove('cb-splitter--active');
    document.body.style.userSelect = userSelect;
    window.removeEventListener('pointermove', move);
    window.removeEventListener('pointerup', onUp);
    window.removeEventListener('pointercancel', onCancel);
    window.removeEventListener('blur', onCancel);
    try {
      splitter.releasePointerCapture(id);
    } catch {
      // 合成事件或浏览器已释放捕获时无需处理。
    }
    if (commit && changed) emit(previous);
  };
  const onUp = event => finish(event, true);
  const onCancel = event => finish(event, false);
  const onLostCapture = event => {
    if (drag && event.pointerId === drag.id) finish(event, false);
  };

  splitter.addEventListener('pointerdown', event => {
    if (event.button !== 0 || drag) return;
    splitter.focus({ preventScroll: true });
    drag = {
      id: event.pointerId,
      x: event.clientX,
      width,
      rtl: startOnRight(),
      userSelect: document.body.style.userSelect,
    };
    splitter.classList.add('cb-splitter--active');
    document.body.style.userSelect = 'none';
    try {
      splitter.setPointerCapture(event.pointerId);
    } catch {
      // 合成事件没有活跃指针；window 监听仍能完成拖动。
    }
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', onUp);
    window.addEventListener('pointercancel', onCancel);
    window.addEventListener('blur', onCancel);
  });
  splitter.addEventListener('lostpointercapture', onLostCapture);

  paint();
});
```

### 模态对话框与抽屉

**什么时候用**：需要用户先处理完再回来的操作：确认删除、编辑详情、查看大图

用到：`.cb-scrim` `.cb-dialog` `.cb-drawer` `.cb-btn`

- 浮层容器用 `.cb-scrim`，抽屉再加 `.cb-scrim--drawer`。**两者的 JS 完全一样**，只是容器类不同
- **必须用 `[hidden]` 而不是 opacity/visibility 隐藏**：`display:none` 才会让浮层里的元素脱离 Tab 顺序。用透明度隐藏的浮层仍然能被 Tab 到 —— 那是最常见的假模态 bug
- `role="dialog"` + `aria-modal="true"` + `aria-labelledby` 指向标题。三个都要，少一个读屏软件就不知道这是个对话框
- **焦点陷阱**：Tab 到最后一个元素时回到第一个，Shift+Tab 到第一个时跳到最后一个。不做这件事，按几次 Tab 就跑到背后的页面上了
- **关闭后焦点要回到触发按钮**。注意 `document.activeElement` 可能是 `body`（程序化 click 不会聚焦按钮），要兜底
- Esc 关闭要在 `document` 上监听，不能在面板上 —— 焦点可能落在任何一个子元素里
- 点遮罩关闭时判断 `e.target === scrim`，否则点面板内部也会关

```html
<!-- 触发按钮 -->
<button class="cb-btn cb-btn--accent" id="openDlg">删除项目</button>
<button class="cb-btn" id="openDrawer">打开抽屉</button>

<!-- 浮层：默认 hidden -->
<div class="cb-scrim" id="dlg" hidden>
  <div class="cb-dialog" role="dialog" aria-modal="true" aria-labelledby="dlgTitle">
    <h3 id="dlgTitle">删除项目 "api-gateway"？</h3>
    <p>这会永久删除 24 个部署记录。此操作不可撤销。</p>
    <div class="cb-actions">
      <button class="cb-btn" data-close>取消</button>
      <button class="cb-btn cb-btn--danger" data-close>删除项目</button>
    </div>
  </div>
</div>

<!-- 抽屉：同一套代码，换个容器类 -->
<div class="cb-scrim cb-scrim--drawer" id="drawer" hidden>
  <div class="cb-drawer" role="dialog" aria-modal="true" aria-label="环境变量">
    <div class="cb-head">环境变量 <button class="cb-close" data-close aria-label="关闭">&#xE711;</button></div>
    <div class="cb-body">…</div>
  </div>
</div>
```

交互：

```js
(() => {
  // 弹层打开时把背景真的关掉：inert 拦 Tab，aria-hidden 让读屏读不到
  function inertOutside(scrim, on) {
    let node = scrim;
    while (node && node.parentElement && node.parentElement !== document.documentElement) {
      const parent = node.parentElement;
      for (const el of parent.children) {
        if (el === node || el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue;
        // toast 是 live region，不能被 inert / aria-hidden 闷掉
        if (el.classList.contains('cb-toast-host')) continue;
        el.toggleAttribute('inert', on);
        if (on) el.setAttribute('aria-hidden', 'true'); else el.removeAttribute('aria-hidden');
      }
      node = parent;
    }
  }

  // 一个函数同时管对话框和抽屉 —— 它们的交互行为完全一样
  const FOCUSABLE = 'button:not([disabled]), [href], input:not([disabled]), ' +
    'select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])';

  function makeModal(openBtn, scrim) {
    const panel = scrim.querySelector('[role="dialog"]');
    let lastFocus = null;

    // 只算真正可见的可聚焦元素（display:none 的拿不到 offsetParent）
    const focusables = () => [...panel.querySelectorAll(FOCUSABLE)]
      .filter((el) => el.offsetParent !== null);

    function close() {
      scrim.hidden = true;
      inertOutside(scrim, false);
      document.removeEventListener('keydown', onKey);
      // 焦点回到打开它的那个按钮；如果那个按钮已经不在了（删除成功后），
      // 不要硬 focus —— 交给调用方指定的稳定控件（见「输入确认删除」配方）
      if (lastFocus && lastFocus.isConnected) lastFocus.focus();
    }

    function onKey(e) {
      if (e.key === 'Escape') { e.preventDefault(); close(); return; }
      if (e.key !== 'Tab') return;
      // 焦点陷阱：不拦 Tab 的话，按几次就跑到遮罩背后的页面上了
      const items = focusables();
      if (!items.length) return;
      const first = items[0], last = items[items.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault(); last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault(); first.focus();
      }
    }

    function open() {
      // 兜底：程序化 click() 不会让按钮获得焦点，此时 activeElement 是 body。
      lastFocus = (document.activeElement && document.activeElement !== document.body)
        ? document.activeElement
        : openBtn;
      scrim.hidden = false;
      inertOutside(scrim, true);
      document.addEventListener('keydown', onKey);
      const items = focusables();
      if (items.length) items[0].focus();
    }

    openBtn.addEventListener('click', open);
    // 点遮罩空白处关闭；点面板内部不关
    scrim.addEventListener('mousedown', (e) => { if (e.target === scrim) close(); });
    scrim.querySelectorAll('[data-close]').forEach((b) => b.addEventListener('click', close));
    return { open, close };
  }

  makeModal(document.getElementById('openDlg'), document.getElementById('dlg'));
  makeModal(document.getElementById('openDrawer'), document.getElementById('drawer'));
})();
```

### 表格排序

**什么时候用**：任何带数字列或时间列的表格 —— 用户第一反应就是点表头

用到：`.cb-datagrid` `.cb-sort` `.cb-sort-btn` `.cb-num`

- 表头里放 `<button class="cb-sort-btn">` —— 裸 `<th>` 键盘不可达，鼠标能点、Tab 键够不着，这是最常见的「假可排序」
- `aria-sort` 只写在**可排序**的列上，值只能是 `ascending` / `descending` / `none`。不可排序的列别写，否则读屏软件会把它念成可排序
- **必须把显示文本转成可比较的值**：字符串比较会让 `"12.40s" < "3.81s"`，`"1,284,930"` 也会排错
- **空值永远沉底**，正序反序都不该把「暂无数据」顶到最上面
- 同一时刻只能有一列是 `ascending`/`descending`，否则读屏软件会念出两个排序列
- 初始排序必须和 `aria-sort` 声明的状态一致 —— 否则第一次点击的行为会反直觉
- 数字列记得加 `cb-num`（右对齐），否则小数点对不齐

```html
<div class="cb-datagrid">
  <table>
    <thead>
      <tr>
        <th aria-sort="ascending" data-col="1">
          <button class="cb-sort-btn" type="button">服务<span class="cb-sort">&#xE70D;</span></button>
        </th>
        <th>状态</th>
        <th class="cb-num" aria-sort="none" data-col="3">
          <button class="cb-sort-btn" type="button">耗时<span class="cb-sort">&#xE70D;</span></button>
        </th>
      </tr>
    </thead>
    <tbody>
      <tr><td>api-gateway</td><td>运行中</td><td class="cb-num">1.24s</td></tr>
      <tr><td>billing-worker</td><td>降级</td><td class="cb-num">3.81s</td></tr>
      <tr><td>auth-service</td><td>部署中</td><td class="cb-num">—</td></tr>
    </tbody>
  </table>
</div>
```

交互：

```js
(() => {
  const grid = document.querySelector('.cb-datagrid table');
  const tbody = grid.tBodies[0];

  // 把显示文本转成可比较的值。
  // 不这么做的话 "12.40s" < "3.81s"（字符串比较），"1,284,930" 也排不对。
  function valueOf(td) {
    const t = td.textContent.trim();
    if (t === '' || t === '—') return null;      // 空值单独处理
    if (t.endsWith('%')) return parseFloat(t) / 100;
    if (t.endsWith('s')) return parseFloat(t);
    const n = Number(t.replace(/,/g, ''));        // 去掉千分位
    return Number.isNaN(n) ? t.toLowerCase() : n; // 纯文本按下标比较
  }

  function sortBy(col, dir) {
    const rows = [...tbody.rows];
    const sign = dir === 'descending' ? -1 : 1;
    rows.sort((a, b) => {
      const va = valueOf(a.cells[col]);
      const vb = valueOf(b.cells[col]);
      // 空值永远沉底 —— 正序反序都不该把「暂无数据」顶到最上面
      if (va === null && vb === null) return 0;
      if (va === null) return 1;
      if (vb === null) return -1;
      if (typeof va === 'number' && typeof vb === 'number') return (va - vb) * sign;
      return String(va).localeCompare(String(vb)) * sign;
    });
    rows.forEach((r) => tbody.appendChild(r));
  }

  grid.querySelectorAll('th[data-col]').forEach((th) => {
    th.querySelector('.cb-sort-btn').addEventListener('click', () => {
      // 三态：none → ascending → descending → ascending …
      const cur = th.getAttribute('aria-sort');
      const next = cur === 'ascending' ? 'descending' : 'ascending';
      // 同一时刻只有一列有排序状态，否则读屏软件会念出两个排序列
      grid.querySelectorAll('th[data-col]').forEach((o) => {
        if (o !== th) o.setAttribute('aria-sort', 'none');
      });
      th.setAttribute('aria-sort', next);
      sortBy(Number(th.dataset.col), next);
    });
  });

  // 初始排序要和 aria-sort 声明的状态一致，否则第一次点击的行为会反直觉
  sortBy(1, 'ascending');
})();
```

### 命令面板

**什么时候用**：命令多到侧边栏放不下，或者熟练用户想不离开键盘就完成操作

用到：`.cb-scrim` `.cb-palette` `.cb-search` `.cb-palette-item` `.cb-palette-empty`

- `Ctrl/Cmd + K` 全局唤起。**监听在 `document` 上**，否则焦点在输入框里时按不出来
- 打开后立刻 `input.focus()` —— 用户按快捷键就是为了直接打字，不该再点一下
- **过滤要按「可见项」移动**：方向键落到被隐藏的项上，用户会觉得键盘失灵了
- **搜索用 `data-label` 而不是 `textContent`**：`textContent` 会把快捷键、图标字符也拼进来，搜 `ctrl` 会命中一堆无关项
- 分组标题要跟着藏。只剩一个「文件」标题、下面空无一物，看着像坏了
- 没有结果时显示 `.cb-palette-empty`，不要留一片空白
- `role="listbox"` + 每项 `role="option"` + `aria-selected` —— 三个都要，否则读屏软件不知道这是可选列表
- 关闭后焦点回到打开它的按钮

```html
<button class="cb-btn cb-btn--accent" id="openPalette">打开命令面板</button>

<div class="cb-scrim cb-scrim--palette" id="paletteScrim" hidden>
  <div class="cb-palette" role="dialog" aria-modal="true" aria-label="命令面板">
    <div class="cb-search">
      <span class="fluent-icon">&#xE721;</span>
      <input id="paletteInput" role="combobox" aria-label="搜索命令" aria-controls="paletteResults" aria-expanded="true" aria-autocomplete="list" placeholder="搜索命令…" autocomplete="off">
    </div>
    <div class="cb-palette-results" id="paletteResults" role="listbox" aria-label="命令">
      <div class="cb-palette-group" role="group" aria-label="命令">命令</div>
      <div class="cb-palette-item" role="option" aria-selected="true" data-label="deploy 当前分支">
        <span class="fluent-icon">&#xE768;</span><span>Deploy 当前分支</span>
        <span class="cb-accelerator">Ctrl+D</span>
      </div>
      <div class="cb-palette-item" role="option" aria-selected="false" data-label="打开日志">
        <span class="fluent-icon">&#xE9F9;</span><span>打开日志</span>
      </div>
    </div>
    <div class="cb-palette-empty" id="paletteEmpty" role="status" hidden>没有匹配的命令</div>
    <div class="cb-foot"><span>↑↓ 选择</span><span>↵ 执行</span><span>Esc 关闭</span></div>
  </div>
</div>
```

交互：

```js
(() => {
  const scrim = document.getElementById('paletteScrim');
  const input = document.getElementById('paletteInput');
  const results = document.getElementById('paletteResults');
  const empty = document.getElementById('paletteEmpty');
  const openBtn = document.getElementById('openPalette');

  const items = () => [...results.querySelectorAll('.cb-palette-item')];
  // 过滤时要按「可见项」移动，否则方向键会落到被隐藏的项上
  const visible = () => items().filter((el) => !el.hidden);
  let lastFocus = null;

  function select(el) {
    items().forEach((i) => i.setAttribute('aria-selected', String(i === el)));
    // 焦点留在输入框，当前项靠 aria-activedescendant 告诉读屏软件
    if (el) {
      if (!el.id) el.id = 'palette-item-' + items().indexOf(el);
      input.setAttribute('aria-activedescendant', el.id);
      el.scrollIntoView({ block: 'nearest' });
    } else {
      input.removeAttribute('aria-activedescendant');
    }
  }

  // 分组标题跟着藏：只留一个「文件」标题、下面空无一物，很怪
  function syncGroups() {
    const kids = [...results.children];
    kids.forEach((el, i) => {
      if (!el.classList.contains('cb-palette-group')) return;
      let has = false;
      for (let k = i + 1; k < kids.length; k++) {
        const s = kids[k];
        if (s.classList.contains('cb-palette-group')) break;
        if (s.classList.contains('cb-palette-item') && !s.hidden) { has = true; break; }
      }
      el.hidden = !has;
    });
  }

  function filter(q) {
    const needle = q.trim().toLowerCase();
    items().forEach((el) => {
      // data-label 是给搜索用的「纯文本」——直接拿 textContent 会把
      // 快捷键、图标字符也拼进来，搜 "ctrl" 会命中一堆无关项
      const label = (el.dataset.label || el.textContent || '').toLowerCase();
      el.hidden = !!needle && !label.includes(needle);
    });
    syncGroups();
    const list = visible();
    empty.hidden = list.length > 0;
    select(list[0] || null);
  }

  // 弹层打开时把背景真的关掉：inert 拦 Tab，aria-hidden 让读屏读不到
  function inertOutside(scrim, on) {
    let node = scrim;
    while (node && node.parentElement && node.parentElement !== document.documentElement) {
      const parent = node.parentElement;
      for (const el of parent.children) {
        if (el === node || el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue;
        // toast 是 live region，不能被 inert / aria-hidden 闷掉
        if (el.classList.contains('cb-toast-host')) continue;
        el.toggleAttribute('inert', on);
        if (on) el.setAttribute('aria-hidden', 'true'); else el.removeAttribute('aria-hidden');
      }
      node = parent;
    }
  }

  function open() {
    // 兜底：程序化 click 不会聚焦按钮
    lastFocus = (document.activeElement && document.activeElement !== document.body)
      ? document.activeElement : openBtn;
    scrim.hidden = false;
    inertOutside(scrim, true);
    input.value = '';
    filter('');
    input.focus();          // 打开就聚焦输入框，用户可以直接打字
    document.addEventListener('keydown', onKey);
  }

  function close() {
    scrim.hidden = true;
    inertOutside(scrim, false);
    document.removeEventListener('keydown', onKey);
    if (lastFocus) lastFocus.focus();
  }

  function onKey(e) {
    const list = visible();
    const i = list.findIndex((el) => el.getAttribute('aria-selected') === 'true');
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    if (e.key === 'ArrowDown') { e.preventDefault(); select(list[(i + 1) % list.length] || null); return; }
    if (e.key === 'ArrowUp') { e.preventDefault(); select(list[(i - 1 + list.length) % list.length] || null); return; }
    if (e.key === 'Tab') {
      // aria-modal 不拦 Tab —— 不拦的话焦点会跑到遮罩后面
      const f = [...scrim.querySelectorAll('input, button, [href], [tabindex]:not([tabindex="-1"])')]
        .filter((el) => !el.disabled && el.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      return;
    }
    if (e.key === 'Enter') {
      e.preventDefault();
      const cur = list[i];
      if (!cur) return;
      run(cur);
      close();
    }
  }

  function run(item) {
    // 这里接你自己的动作
    console.log('执行：', item.dataset.label);
  }

  input.addEventListener('input', () => filter(input.value));
  openBtn.addEventListener('click', open);
  scrim.addEventListener('mousedown', (e) => { if (e.target === scrim) close(); });
  items().forEach((el) => el.addEventListener('click', () => { select(el); run(el); close(); }));

  // Ctrl / Cmd + K 全局唤起
  document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) {
      e.preventDefault();
      scrim.hidden ? open() : close();
    }
  });
})();
```

### 输入确认删除（完整闭环）

**什么时候用**：删除、回滚、覆盖这类不可撤销的操作，且要求用户亲手输入资源名确认

用到：`.cb-page-title` `.cb-btn` `.cb-btn--danger` `.cb-scrim` `.cb-dialog` `.cb-title` `.cb-caption` `.cb-confirm-input` `.cb-field` `.cb-code` `.cb-textbox` `.cb-actions`

- 这是能直接抄的完整闭环：触发 → 输入确认 → 危险按钮启用 → 删除 → 焦点处理
- **必须输入资源名才能确认**，且精确匹配（不 trim）；打开时清空输入框并禁用危险按钮
- 确认后如果触发按钮所在的行被删了，焦点交给一个稳定控件（页面标题 `tabindex="-1"`）—— 否则 `focus()` 会落在 `body` 上
- Esc / 点遮罩 / 取消都会关闭并让焦点回到触发按钮

```html
<h1 class="cb-page-title" id="pageTitle" tabindex="-1">服务</h1>

<button class="cb-btn cb-btn--danger" id="deleteServer" data-name="api-gateway">删除 api-gateway</button>

<div class="cb-scrim" id="confirmScrim" hidden>
  <div class="cb-dialog" role="dialog" aria-modal="true" aria-labelledby="confirmTitle">
    <h3 id="confirmTitle" class="cb-title">删除 api-gateway？</h3>
    <p class="cb-caption">这会永久删除 24 个部署记录。此操作不可撤销。</p>
    <div class="cb-confirm-input cb-field">
      <label for="confirmName">请输入 <span class="cb-code">api-gateway</span> 以确认</label>
      <input id="confirmName" class="cb-textbox" placeholder="api-gateway" autocomplete="off">
    </div>
    <div class="cb-actions">
      <button class="cb-btn" data-close>取消</button>
      <button class="cb-btn cb-btn--danger" id="confirmOk" disabled>删除 api-gateway</button>
    </div>
  </div>
</div>
```

交互：

```js
(() => {
  const scrim = document.getElementById('confirmScrim');
  const trigger = document.getElementById('deleteServer');
  const input = document.getElementById('confirmName');
  const ok = document.getElementById('confirmOk');
  const pageTitle = document.getElementById('pageTitle');
  const WANT = trigger.dataset.name;
  let lastFocus = null;

  // 打开时令背景 inert（Tab 到不了）+ aria-hidden（读屏读不到）
  function inertOutside(on) {
    let node = scrim;
    while (node && node.parentElement && node.parentElement !== document.documentElement) {
      const parent = node.parentElement;
      for (const el of parent.children) {
        if (el === node || el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue;
        // toast 是 live region，不能被 inert / aria-hidden 闷掉
        if (el.classList.contains('cb-toast-host')) continue;
        el.toggleAttribute('inert', on);
        if (on) el.setAttribute('aria-hidden', 'true'); else el.removeAttribute('aria-hidden');
      }
      node = parent;
    }
  }

  function open() {
    lastFocus = document.activeElement && document.activeElement !== document.body
      ? document.activeElement : trigger;
    input.value = '';
    ok.disabled = true;
    scrim.hidden = false;
    inertOutside(true);
    input.focus();
  }

  function close() {
    scrim.hidden = true;
    inertOutside(false);
    // 触发按钮还在就回到它；那一行被删了的话，焦点交给稳定控件（页面标题）
    const back = lastFocus && lastFocus.isConnected ? lastFocus : pageTitle;
    if (back) back.focus();
  }

  trigger.addEventListener('click', open);
  input.addEventListener('input', () => { ok.disabled = input.value !== WANT; });
  scrim.addEventListener('mousedown', (e) => { if (e.target === scrim) close(); });
  scrim.querySelectorAll('[data-close]').forEach((b) => b.addEventListener('click', close));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !scrim.hidden) { e.preventDefault(); close(); }
  });

  ok.addEventListener('click', () => {
    const row = trigger.closest('tr');   // 真实页面里：删掉这一行
    if (row) row.remove();
    close();                              // 行没了 → 焦点会落到 pageTitle
    if (window.Cobalt && Cobalt.toast) Cobalt.toast({ variant: 'success', title: '已删除', message: WANT });
  });
})();
```

