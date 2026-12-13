# 组件参考

> 本文件由 `gen_reference.py` 从 `components.css` 和 `preview.html` 自动生成。
> 不要手改 —— 改了会在自检里报错。重新生成：`python cobalt.py ref`

共 **128** 个基础类，**45** 个变体。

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
<div class="cb-calendar">
  <div class="cb-calendar-head">
    <button class="cb-calendar-nav" type="button" aria-label="上个月">
      <span class="fluent-icon">&#xE76B;</span></button>
    <span class="cb-calendar-title">2026 年 12 月</span>
    <button class="cb-calendar-nav" type="button" aria-label="下个月">
      <span class="fluent-icon">&#xE76C;</span></button></div>
  <div class="cb-calendar-weekdays">
    <span>一</span>
    <span>二</span>
    <span>三</span>
    <span>四</span>
    <span>五</span>
    <span>六</span>
    <!-- … -->
```

### `.cb-calendar-day`

变体：`.cb-calendar-day--outside` `.cb-calendar-day--selected` `.cb-calendar-day--today`
状态：disabled / focus / hover

```html
<button class="cb-calendar-day cb-calendar-day--outside" type="button">30</button>
```

### `.cb-calendar-grid`

```html
<div class="cb-calendar-grid">
  <button class="cb-calendar-day cb-calendar-day--outside" type="button">30</button>
  <button class="cb-calendar-day cb-calendar-day--outside" type="button">1</button>
  <button class="cb-calendar-day" type="button">2</button>
  <button class="cb-calendar-day" type="button">3</button>
  <button class="cb-calendar-day" type="button">4</button>
  <button class="cb-calendar-day" type="button">5</button>
  <button class="cb-calendar-day" type="button">6</button>
  <button class="cb-calendar-day" type="button">7</button>
  <button class="cb-calendar-day" type="button">8</button>
  <button class="cb-calendar-day" type="button">9</button>
  <button class="cb-calendar-day cb-calendar-day--today" type="button">10</button>
  <button class="cb-calendar-day" type="button">11</button>
  <button class="cb-calendar-day" type="button">12</button>
  <!-- … -->
```

### `.cb-calendar-head`

```html
<div class="cb-calendar-head">
  <button class="cb-calendar-nav" type="button" aria-label="上个月">
    <span class="fluent-icon">&#xE76B;</span></button>
  <span class="cb-calendar-title">2026 年 12 月</span>
  <button class="cb-calendar-nav" type="button" aria-label="下个月">
    <span class="fluent-icon">&#xE76C;</span></button></div>
```

### `.cb-calendar-nav`

状态：focus / hover

```html
<button class="cb-calendar-nav" type="button" aria-label="上个月">
  <span class="fluent-icon">&#xE76B;</span></button>
```

### `.cb-calendar-title`

```html
<span class="cb-calendar-title">2026 年 12 月</span>
```

### `.cb-calendar-weekdays`

子元素：`.cb-calendar-grid`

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

状态：focus / hover

```html
<label class="cb-checkbox">
  <input type="checkbox" checked> 已选中</label>
```

### `.cb-combobox`

状态：hover

```html
<div class="cb-combobox">生产环境 <span class="fluent-icon">&#xE70D;</span></div>
```

### `.cb-datepicker`

变体：`.cb-datepicker--placeholder`
子元素：`.cb-icon-end`
状态：disabled / focus / hover

```html
<button class="cb-datepicker" type="button">
  <span class="fluent-icon">&#xE787;</span>
  <span>2026-12-13</span>
  <span class="fluent-icon cb-icon-end">&#xE70D;</span></button>
```

### `.cb-numberbox`

子元素：`.cb-unit` `.cb-val`
状态：hover

```html
<div class="cb-numberbox">
  <button>&#xE70E;</button>
  <div class="cb-val">3<span class="cb-unit">副本</span></div>
  <button>&#xE70D;</button></div>
```

### `.cb-radio`

状态：focus

```html
<label class="cb-radio">
  <input type="radio" name="r1" checked> 选项 A</label>
```

### `.cb-searchbox`

```html
<div class="cb-searchbox">
  <span class="fluent-icon">&#xE721;</span>
  <input placeholder="搜索部署…"></div>
```

### `.cb-slider`

子元素：`.cb-fill` `.cb-thumb` `.cb-track`

```html
<div class="cb-slider">
  <div class="cb-track"></div>
  <div class="cb-fill"></div>
  <div class="cb-thumb"></div></div>
```

### `.cb-taginput`

子元素：`.cb-title`

```html
<div class="cb-taginput">
  <span class="cb-title">production <span class="fluent-icon">&#xE711;</span></span>
  <span class="cb-title">us-east-1 <span class="fluent-icon">&#xE711;</span></span>
  <input placeholder="添加标签…"></div>
```

### `.cb-textbox`

变体：`.cb-textbox--error` `.cb-textbox--focused`
子元素：`.cb-textbox`
状态：disabled / focus / hover

```html
<input class="cb-textbox" placeholder="请输入名称">
```

### `.cb-toggle`

状态：focus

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
    <!-- … -->
```

### `.cb-card-body`

```html
<div class="cb-card-body">最近一次构建于 3 分钟前完成，耗时 1.24s，无警告。</div>
```

### `.cb-card-head`

```html
<div class="cb-card-head">
  <span class="fluent-icon">&#xE9D9;</span>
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
  <div class="bars">
    <div class="b">
      <div class="bar"></div>
      <div class="bl">一</div></div>
    <div class="b">
      <div class="bar"></div>
      <div class="bl">二</div></div>
    <div class="b">
      <div class="bar"></div>
      <div class="bl">三</div></div>
    <!-- … -->
```

### `.cb-dialog`

子元素：`.cb-actions` `.cb-confirm-input`

```html
<div class="cb-dialog">
  <h3>删除项目 "api-gateway"？</h3>
  <p>这会永久删除 24 个部署记录、3 个环境变量和全部构建历史。此操作不可撤销。</p>
  <div class="cb-confirm-input cb-field">
    <label>请输入 <span class="cb-code">api-gateway</span> 以确认</label>
    <input class="cb-textbox" placeholder="api-gateway"></div>
  <div class="cb-actions">
    <button class="cb-btn">取消</button>
    <button class="cb-btn cb-btn--danger" disabled>删除项目</button></div></div>
```

### `.cb-drawer`

子元素：`.cb-body` `.cb-close` `.cb-foot` `.cb-head`

```html
<div class="cb-drawer">
  <div class="cb-head">环境变量 <button class="cb-close">&#xE711;</button></div>
  <div class="cb-body"> 环境变量会在容器启动时注入。敏感值建议改用密钥管理，避免明文出现在配置文件中。 </div>
  <div class="cb-foot">
    <button class="cb-btn">取消</button>
    <button class="cb-btn cb-btn--accent">保存</button></div></div>
```

### `.cb-flyout`

```html
<div class="cb-flyout">
  <div class="cb-menu-item">
    <span class="fluent-icon">&#xE8C8;</span>复制<span class="cb-accelerator">Ctrl+C</span></div>
  <div class="cb-menu-item">
    <span class="fluent-icon">&#xE70F;</span>重命名<span class="cb-accelerator">F2</span></div>
  <div class="cb-menu-item">
    <span class="fluent-icon">&#xE898;</span>导出</div>
  <div class="cb-menu-sep"></div>
  <div class="cb-menu-item">
    <span class="fluent-icon">&#xE74D;</span>删除<span class="cb-accelerator">Del</span></div></div>
```

### `.cb-tooltip`

```html
<div class="cb-tooltip">部署完成后会自动切换流量，无需手动操作。</div>
```

## 列表与表格

### `.cb-bulkbar`

子元素：`.cb-spacer`

```html
<div class="cb-bulkbar">
  <span>已选 2 项</span>
  <span class="cb-spacer"></span>
  <button class="cb-btn cb-btn--subtle cb-btn--sm">重新部署</button>
  <button class="cb-btn cb-btn--subtle cb-btn--sm">导出</button>
  <button class="cb-btn cb-btn--subtle cb-btn--sm">取消选择</button></div>
```

### `.cb-datagrid`

子元素：`.cb-datagrid` `.cb-mono` `.cb-num` `.cb-sort`
状态：hover / selected

```html
<div class="cb-datagrid">
  <div class="cb-bulkbar">
    <span>已选 2 项</span>
    <span class="cb-spacer"></span>
    <button class="cb-btn cb-btn--subtle cb-btn--sm">重新部署</button>
    <button class="cb-btn cb-btn--subtle cb-btn--sm">导出</button>
    <button class="cb-btn cb-btn--subtle cb-btn--sm">取消选择</button></div>
  <table>
    <thead>
      <tr>
        <th>
          <input type="checkbox" checked></th>
        <th>服务 <span class="cb-sort">&#xE70D;</span></th>
        <th>修订</th>
        <!-- … -->
```

### `.cb-list-item`

子元素：`.cb-meta` `.cb-name`
状态：hover / selected

```html
<div class="cb-list-item" aria-selected="true">
  <span class="fluent-icon">&#xE8A5;</span>
  <span class="cb-name">api-gateway</span>
  <span class="cb-meta">rev_8f3a91</span>
  <span class="cb-status cb-status--ok">运行中</span></div>
```

### `.cb-listview`

```html
<div class="cb-listview">
  <div class="cb-list-item" aria-selected="true">
    <span class="fluent-icon">&#xE8A5;</span>
    <span class="cb-name">api-gateway</span>
    <span class="cb-meta">rev_8f3a91</span>
    <span class="cb-status cb-status--ok">运行中</span></div>
  <div class="cb-list-item">
    <span class="fluent-icon">&#xE8A5;</span>
    <span class="cb-name">auth-service</span>
    <span class="cb-meta">rev_8f3a8c</span>
    <span class="cb-status cb-status--info">部署中</span></div>
  <div class="cb-list-item">
    <span class="fluent-icon">&#xE8A5;</span>
    <span class="cb-name">billing-worker</span>
    <!-- … -->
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
  <button class="cb-page-btn cb-page-btn--current" type="button">1</button>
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

状态：hover

```html
<button class="cb-chip" aria-pressed="true">
  <span class="fluent-icon">&#xE73E;</span>生产环境</button>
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
<span class="cb-dot"></span>
```

### `.cb-empty`

子元素：`.cb-btn` `.cb-caption` `.cb-title`

```html
<div class="cb-empty">
  <span class="fluent-icon">&#xE8FD;</span>
  <div class="cb-title">还没有部署记录</div>
  <div class="cb-caption">连接你的代码仓库后，每次推送都会自动触发一次部署。</div>
  <button class="cb-btn cb-btn--accent">连接仓库</button></div>
```

### `.cb-lbl`

```html
<div class="cb-lbl">Default</div>
```

### `.cb-progressbar`

变体：`.cb-progressbar--ind`
子元素：`.cb-fill`

```html
<div class="cb-progressbar">
  <div class="cb-fill"></div></div>
```

### `.cb-ring`

子元素：`.cb-bg` `.cb-fg`

```html
<svg class="cb-ring" width="32" height="32" viewBox="0 0 32 32">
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
  <div class="cb-dot">&#xE73E;</div>
  <div class="cb-lbl">选择仓库</div></div>
```

### `.cb-steps`

```html
<div class="cb-steps">
  <div class="cb-step cb-step--done">
    <div class="cb-dot">&#xE73E;</div>
    <div class="cb-lbl">选择仓库</div></div>
  <div class="cb-step cb-step--done">
    <div class="cb-dot">&#xE73E;</div>
    <div class="cb-lbl">配置构建</div></div>
  <div class="cb-step cb-step--active">
    <div class="cb-dot">3</div>
    <div class="cb-lbl">设置环境</div></div>
  <div class="cb-step">
    <div class="cb-dot">4</div>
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
状态：hover

```html
<div class="cb-menu-item">
  <span class="fluent-icon">&#xE8C8;</span>复制<span class="cb-accelerator">Ctrl+C</span></div>
```

### `.cb-menu-sep`

```html
<div class="cb-menu-sep"></div>
```

### `.cb-nav-group`

```html
<div class="cb-nav-group">数据</div>
```

### `.cb-nav-header`

```html
<div class="cb-nav-header">
  <span class="fluent-icon">&#xE8FD;</span>
  <span>示例应用</span></div>
```

### `.cb-nav-item`

子元素：`.cb-count`
状态：hover / selected

```html
<a class="cb-nav-item" aria-selected="true">
  <span class="fluent-icon">&#xE80F;</span>
  <span>概览</span></a>
```

### `.cb-nav-sep`

```html
<div class="cb-nav-sep"></div>
```

### `.cb-navview`

```html
<nav class="cb-navview">
  <div class="cb-nav-header">
    <span class="fluent-icon">&#xE8FD;</span>
    <span>示例应用</span></div>
  <a class="cb-nav-item" aria-selected="true">
    <span class="fluent-icon">&#xE80F;</span>
    <span>概览</span></a>
  <a class="cb-nav-item">
    <span class="fluent-icon">&#xE8A5;</span>
    <span>部署</span>
    <span class="cb-count">24</span></a>
  <a class="cb-nav-item">
    <span class="fluent-icon">&#xE8FD;</span>
    <span>日志</span></a>
  <!-- … -->
```

### `.cb-palette`

子元素：`.cb-accelerator` `.cb-foot` `.cb-palette-group` `.cb-palette-item` `.cb-palette-results` `.cb-search`
状态：selected

```html
<div class="cb-palette">
  <div class="cb-search">
    <span class="fluent-icon">&#xE721;</span>
    <input value="deploy" readonly></div>
  <div class="cb-palette-results">
    <div class="cb-palette-group">命令</div>
    <div class="cb-palette-item" aria-selected="true">
      <span class="fluent-icon">&#xE768;</span>
      <span>
        <mark>Deploy</mark> 当前分支</span>
      <span class="cb-accelerator">Ctrl+D</span></div>
    <div class="cb-palette-item">
      <span class="fluent-icon">&#xE72C;</span>
      <span>重新 <mark>deploy</mark> 上次修订</span>
      <!-- … -->
```

### `.cb-palette-group`

```html
<div class="cb-palette-group">命令</div>
```

### `.cb-palette-item`

状态：selected

```html
<div class="cb-palette-item" aria-selected="true">
  <span class="fluent-icon">&#xE768;</span>
  <span>
    <mark>Deploy</mark> 当前分支</span>
  <span class="cb-accelerator">Ctrl+D</span></div>
```

### `.cb-palette-results`

```html
<div class="cb-palette-results">
  <div class="cb-palette-group">命令</div>
  <div class="cb-palette-item" aria-selected="true">
    <span class="fluent-icon">&#xE768;</span>
    <span>
      <mark>Deploy</mark> 当前分支</span>
    <span class="cb-accelerator">Ctrl+D</span></div>
  <div class="cb-palette-item">
    <span class="fluent-icon">&#xE72C;</span>
    <span>重新 <mark>deploy</mark> 上次修订</span>
    <span class="cb-accelerator">Ctrl+Shift+D</span></div>
  <div class="cb-palette-item">
    <span class="fluent-icon">&#xE71A;</span>
    <span>取消进行中的 <mark>deploy</mark></span></div>
  <!-- … -->
```

### `.cb-segmented`

状态：selected

```html
<div class="cb-segmented">
  <button aria-selected="true">列表</button>
  <button>网格</button>
  <button>时间线</button></div>
```

### `.cb-tab`

子元素：`.cb-close`
状态：hover / selected

```html
<button class="cb-tab" aria-selected="true">概览 <span class="cb-close">&#xE711;</span></button>
```

### `.cb-tabs`

```html
<div class="cb-tabs">
  <button class="cb-tab" aria-selected="true">概览 <span class="cb-close">&#xE711;</span></button>
  <button class="cb-tab">配置 <span class="cb-close">&#xE711;</span></button>
  <button class="cb-tab">环境变量 <span class="cb-close">&#xE711;</span></button>
  <button class="cb-tab">日志 <span class="cb-close">&#xE711;</span></button>
  <button class="cb-tab">
    <span class="fluent-icon">&#xE710;</span></button></div>
```

## 反馈

### `.cb-infobar`

变体：`.cb-infobar--err` `.cb-infobar--info` `.cb-infobar--ok` `.cb-infobar--warn`
子元素：`.cb-body` `.cb-close` `.cb-message` `.cb-title`
状态：hover

```html
<div class="cb-infobar cb-infobar--info">
  <span class="fluent-icon">&#xE946;</span>
  <div class="cb-body">
    <div class="cb-title">有可用更新</div>
    <div class="cb-message">版本 1.4.0 已发布，包含 12 项修复。</div></div>
  <button class="cb-close">&#xE711;</button></div>
```

### `.cb-toast`

变体：`.cb-toast--err` `.cb-toast--ok`
子元素：`.cb-message` `.cb-title` `.cb-toast-action`

```html
<div class="cb-toast cb-toast--ok">
  <div>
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
  <div class="cb-toast cb-toast--ok">
    <div>
      <div class="cb-title">部署成功</div>
      <div class="cb-message">已切换到 rev_8f3a91</div>
    </div>
    <button class="cb-close">&#xE711;</button>
  </div>
</div>
```

## 树形

### `.cb-tree`

```html
<div class="cb-tree">
  <div class="cb-tree-item">
    <span class="cb-tree-chevron">&#xE70D;</span>
    <span class="fluent-icon">&#xE8B7;</span>
    <span class="cb-lbl">services</span>
    <span class="cb-tree-count">4</span></div>
  <div class="cb-tree-item cb-tree-indent-1" aria-selected="true">
    <span class="cb-tree-chevron">&#xE76C;</span>
    <span class="fluent-icon">&#xE8A5;</span>
    <span class="cb-lbl">api-gateway</span></div>
  <div class="cb-tree-item cb-tree-indent-2">
    <span class="cb-tree-chevron"></span>
    <span class="fluent-icon">&#xE8A5;</span>
    <span class="cb-lbl">deployment.yaml</span></div>
  <!-- … -->
```

### `.cb-tree-chevron`

```html
<span class="cb-tree-chevron">&#xE70D;</span>
```

### `.cb-tree-count`

```html
<span class="cb-tree-count">4</span>
```

### `.cb-tree-indent-1`

```html
<div class="cb-tree-item cb-tree-indent-1" aria-selected="true">
  <span class="cb-tree-chevron">&#xE76C;</span>
  <span class="fluent-icon">&#xE8A5;</span>
  <span class="cb-lbl">api-gateway</span></div>
```

### `.cb-tree-indent-2`

```html
<div class="cb-tree-item cb-tree-indent-2">
  <span class="cb-tree-chevron"></span>
  <span class="fluent-icon">&#xE8A5;</span>
  <span class="cb-lbl">deployment.yaml</span></div>
```

### `.cb-tree-item`

子元素：`.cb-lbl` `.cb-tree-chevron` `.cb-tree-count`
状态：hover / selected

```html
<div class="cb-tree-item">
  <span class="cb-tree-chevron">&#xE70D;</span>
  <span class="fluent-icon">&#xE8B7;</span>
  <span class="cb-lbl">services</span>
  <span class="cb-tree-count">4</span></div>
```

## 布局

### `.cb-grid`

变体：`.cb-grid--narrow` `.cb-grid--wide`

```html
<div class="cb-grid">
  <div class="cb-card cb-stat">
    <div class="cb-lbl">总请求数</div>
    <div class="cb-val">1,284,930</div>
    <div class="cb-delta cb-delta--up">&#x25B2; 12.4% 较昨日</div></div>
  <div class="cb-card cb-stat">
    <div class="cb-lbl">平均延迟</div>
    <div class="cb-val">248<span class="cb-unit">ms</span></div>
    <div class="cb-delta cb-delta--down">&#x25BC; 8.1% 较昨日</div></div>
  <div class="cb-card cb-stat">
    <div class="cb-lbl">错误率</div>
    <div class="cb-val">0.02<span class="cb-unit">%</span></div>
    <div class="cb-delta cb-delta--up">&#x25BC; 0.03pp 较昨日</div></div>
  <div class="cb-card cb-stat">
    <!-- … -->
```

### `.cb-page`

```html
<div class="cb-page">
  <div class="cb-page-head">
    <h1 class="cb-page-title">标题</h1>
    <p class="cb-page-desc">一句话说明</p>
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
  <h1 class="cb-page-title">标题</h1>
  <p class="cb-page-desc">说明</p>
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

### `.cb-stack`

变体：`.cb-stack--loose` `.cb-stack--tight`

```html
<div class="cb-stack">
  <div class="cb-card">…</div>
  <div class="cb-card">…</div>
</div>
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
<div class="cb-body">
  <div class="cb-title">有可用更新</div>
  <div class="cb-message">版本 1.4.0 已发布，包含 12 项修复。</div></div>
```

### `.cb-caption`

```html
<div class="cb-caption">连接你的代码仓库后，每次推送都会自动触发一次部署。</div>
```

### `.cb-close`

状态：hover

```html
<button class="cb-close">&#xE711;</button>
```

### `.cb-code`

```html
<code class="cb-code">rev_8f3a91</code>
```

### `.cb-confirm-input`

```html
<div class="cb-confirm-input cb-field">
  <label>请输入 <span class="cb-code">api-gateway</span> 以确认</label>
  <input class="cb-textbox" placeholder="api-gateway"></div>
```

### `.cb-err`

```html
<span class="cb-err">
  <span class="fluent-icon">&#xE783;</span>该标签在仓库中不存在</span>
```

### `.cb-fg`

```html
<circle class="cb-fg" cx="16" cy="16" r="14"></circle>
```

### `.cb-field`

子元素：`.cb-err` `.cb-help`

```html
<div class="cb-field">
  <label>默认</label>
  <input class="cb-textbox" placeholder="请输入名称"></div>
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
<div class="cb-head">环境变量 <button class="cb-close">&#xE711;</button></div>
```

### `.cb-help`

```html
<span class="cb-help">1024–65535 之间的端口</span>
```

### `.cb-icon-end`

```html
<span class="fluent-icon cb-icon-end">&#xE70D;</span>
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
<th class="cb-num">耗时</th>
```

### `.cb-search`

```html
<div class="cb-search">
  <span class="fluent-icon">&#xE721;</span>
  <input value="deploy" readonly></div>
```

### `.cb-sort`

```html
<span class="cb-sort">&#xE70D;</span>
```

### `.cb-spacer`

```html
<span class="cb-spacer"></span>
```

### `.cb-thumb`

```html
<div class="cb-thumb"></div>
```

### `.cb-title`

```html
<span class="cb-title">production <span class="fluent-icon">&#xE711;</span></span>
```

### `.cb-track`

```html
<div class="cb-track"></div>
```

