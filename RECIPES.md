# Cobalt · 结构与交互模板

> **组件长什么样，全在 `components.css` 里，本文不定义任何样式。**
>
> 本文只讲**三件组件库管不了的事**：
> 1. 页面该有哪些区块、HTML 怎么组织
> 2. 状态怎么切（加载/空/错误/数据）
> 3. 交互逻辑（校验时机、破坏性操作分级、Toast、撤销）
>
> 需要样式时 → 查 `components.css` 的类名，**不要在这里找 CSS**。

用法：找到最接近你任务的模板 → 复制 HTML 结构 → 套上组件类 → 接上 JS → 改业务逻辑。

引入方式（任何技术栈都一样）：

```html
<link rel="stylesheet" href="/cobalt/tokens.css">
<link rel="stylesheet" href="/cobalt/components.css">
```

**这就是全部。** 这两个文件已经包含所有组件的完整外观。

---

## 状态管理：四态是硬要求

AI 最常只写「数据态」。**数据来自异步请求**的列表页必须实现四种状态，且**尺寸一致**
（否则切换时会跳版）。数据写死在 HTML 里的静态页不需要 loading / error，只要空态。

| 状态 | 用什么组件 | 要点 |
|---|---|---|
| 加载 | `.cb-skeleton` + 骨架行 | 尺寸必须与真实内容一致 |
| 空 | `.cb-empty` | 文案区分「还没数据」和「筛选无结果」 |
| 错误 | `.cb-empty` + 错误图标 | 必须含「原因 + 怎么办」 |
| 数据 | `.cb-listview` / `.cb-datagrid` | — |

切换逻辑见下方「状态切换 JS」。

> **`.cb-datagrid` 的空态要保留表头**：把 `.cb-empty` 放进 `<tbody>` 的一个
> `<td colspan="N">` 里（COMPONENTS.md B3 的规格）。整块替换的 `.cb-empty` 适用于
> `.cb-listview` 这类普通列表。

---

## 页面骨架（所有页面都从这里开始）

```html
<!doctype html>
<html lang="zh-CN" data-density="default">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>页面标题</title>
<link rel="stylesheet" href="/cobalt/tokens.css">
<link rel="stylesheet" href="/cobalt/components.css">
<script>
  // 防闪烁：必须在 CSS 之后、body 之前执行。
  // 服务端渲染时直接输出属性，不需要这段脚本。
  (function () {
    var t = localStorage.getItem('cobalt-theme') || 'system';
    var d = localStorage.getItem('cobalt-density') || 'default';
    if (t !== 'system') document.documentElement.setAttribute('data-theme', t);
    document.documentElement.setAttribute('data-density', d);
  })();
</script>
</head>
<body>
  <!-- 内容 -->
</body>
</html>
```

### 标准内容结构

```html
<main class="cb-page">

  <!-- 1. 页面头：标题 + 主操作 -->
  <header class="cb-page-head">
    <div>
      <h1 class="cb-page-title">部署记录</h1>
      <p class="cb-page-desc">查看和管理所有服务的部署历史。</p>
    </div>
    <div class="cb-page-actions">
      <button class="cb-btn cb-btn--accent">
        <span class="fluent-icon">&#xE710;</span>新建部署
      </button>
    </div>
  </header>

  <!-- 2. 工具栏：搜索 + 筛选 + 视图切换 -->
  <div class="cb-toolbar">
    <div class="cb-searchbox">
      <span class="fluent-icon">&#xE721;</span>
      <input placeholder="搜索服务…" aria-label="搜索服务">
    </div>
    <button class="cb-chip" aria-pressed="true">生产环境</button>
    <button class="cb-chip">预发环境</button>
    <span class="cb-toolbar-spacer"></span>
    <div class="cb-segmented" role="group" aria-label="显示方式">
      <button type="button" aria-pressed="true">列表</button>
      <button type="button" aria-pressed="false">网格</button>
    </div>
  </div>

  <!-- 3. 主体：按状态切换 -->
  <section class="cb-body" aria-busy="false">
    <!-- 加载 / 空 / 错误 / 数据 四选一 -->
  </section>

</main>
```

---

上面的按钮只改变同一组数据的显示方式，由应用更新 `aria-pressed`。如果每项分别对应一个内容面板，改用 [分段控件的键盘导航](REFERENCE.md#分段控件的键盘导航) 配方。普通标签栏与分段标签可共用一份 [可选脚本](examples/tabs.js)，每页只加载一次，静态 CSS 不负责切换。

评分组需要选择、键盘与清除时，用 [可交互评分](REFERENCE.md#可交互评分) 配方，或 `defer` 加载 [rating.js](examples/rating.js)。只增强显式带 `data-cb-rating` 的 `.cb-rating`；值变化监听 `cobalt:rating`，由应用保存。未加载脚本时仍是可读的静态评分。

日期需要切月、选日和键盘导航时，用 [可交互日历](REFERENCE.md#可交互日历) 配方，或 `defer` 加载 [calendar.js](examples/calendar.js)。脚本只增强带 `data-cb-calendar` 的 `.cb-calendar`；值变化监听 `cobalt:datechange`，月份切换监听 `cobalt:monthchange`。DatePicker 触发器如何弹出和归还焦点仍由应用管理。

两栏需要用户调整宽度时，用 [可调整窗格分隔条](REFERENCE.md#可调整窗格分隔条) 配方，或 `defer` 加载 [splitter.js](examples/splitter.js)。脚本只增强带 `data-cb-splitter`、同一单行 flex 容器唯一分隔条、后窗格已可伸缩的两栏结构；不满足时保持静态。拖动结束和键盘调整监听 `cobalt:resize`。

## 模板 A · CRUD 列表页（最常用）

四态齐全：**加载 / 空 / 错误 / 数据**。这是 AI 最常漏的地方。

```html
<section class="cb-body">

  <!-- 加载态：骨架屏，尺寸必须与真实内容一致 -->
  <div class="cb-listview" data-state="loading" hidden>
    <div class="cb-skel-row">
      <div class="cb-skeleton cb-skel-av"></div>
      <div class="cb-skel-lines">
        <div class="cb-skeleton cb-skel-l1"></div>
        <div class="cb-skeleton cb-skel-l2"></div>
      </div>
    </div>
    <!-- 重复 5 行 -->
  </div>

  <!-- 空态：文案必须区分类型 -->
  <div class="cb-empty" data-state="empty" hidden>
    <span class="fluent-icon">&#xE8FD;</span>
    <p class="cb-title">还没有部署记录</p>
    <p class="cb-caption">连接你的代码仓库后，每次推送都会自动触发一次部署。</p>
    <button class="cb-btn cb-btn--accent">连接仓库</button>
  </div>

  <!-- 错误态 -->
  <div class="cb-empty" data-state="error" hidden>
    <span class="fluent-icon">&#xE783;</span>
    <p class="cb-title">无法加载部署记录</p>
    <p class="cb-caption">服务器返回 503。请稍后重试，若持续失败请联系管理员。</p>
    <button class="cb-btn">重试</button>
  </div>

  <!-- 数据态 -->
  <ul class="cb-listview" data-state="ready" hidden>
    <li class="cb-list-item" aria-current="true">
      <span class="fluent-icon" aria-hidden="true">&#xE8A5;</span>
      <span class="cb-name">api-gateway</span>
      <span class="cb-meta">rev_8f3a91</span>
      <span class="cb-status cb-status--ok">运行中</span>
      <button type="button" class="cb-btn cb-btn--subtle cb-btn--icon" aria-label="更多操作">
        <span class="fluent-icon" aria-hidden="true">&#xE712;</span>
      </button>
    </li>
  </ul>

</section>
```

### 状态切换的 JS（照抄）

```js
function setState(state) {
  document.querySelectorAll('[data-state]').forEach(el => {
    el.hidden = el.dataset.state !== state;
  });
  const body = document.querySelector('.cb-body');
  if (body) body.setAttribute('aria-busy', state === 'loading');
}

// 关键：加载指示器延迟 300ms，避免闪烁
async function load() {
  const timer = setTimeout(() => setState('loading'), 300);
  try {
    const res = await fetch('/api/deployments');
    if (!res.ok) throw new Error(res.status);
    const data = await res.json();
    clearTimeout(timer);
    setState(data.length ? 'ready' : 'empty');
  } catch (err) {
    clearTimeout(timer);
    setState('error');
  }
}
```

---

## 模板 B · 表单页

```html
<form class="cb-stack" id="deployForm" novalidate>

  <div class="cb-field">
    <label for="name">服务名 <span aria-hidden="true">*</span></label>
    <input id="name" class="cb-textbox" name="name" required
           aria-describedby="name-help" aria-invalid="false">
    <p id="name-help" class="cb-help">仅允许小写字母与连字符</p>
    <!-- 错误信息放在这里，初始隐藏 -->
    <p class="cb-err" hidden>
      <span class="fluent-icon">&#xE783;</span><span data-err-text></span>
    </p>
  </div>

  <div class="cb-field">
    <label for="port">端口</label>
    <input id="port" class="cb-textbox" name="port" type="number"
           inputmode="numeric" placeholder="8080">
    <!-- 校验逻辑会给任何 .cb-textbox 找 p.cb-err —— 每个字段都要有 -->
    <p class="cb-err" hidden>
      <span class="fluent-icon">&#xE783;</span><span data-err-text></span>
    </p>
  </div>

  <div class="cb-field">
    <label for="env">环境</label>
    <select id="env" class="cb-textbox" name="env">
      <option value="prod">生产环境</option>
      <option value="stage">预发环境</option>
    </select>
    <p class="cb-err" hidden>
      <span class="fluent-icon">&#xE783;</span><span data-err-text></span>
    </p>
  </div>

  <div class="cb-row">
    <button type="button" class="cb-btn">取消</button>
    <button type="submit" class="cb-btn cb-btn--accent">保存</button>
  </div>

</form>
```

### 校验逻辑（照抄，注意时机）

```js
const form = document.getElementById('deployForm');

// 只在失焦时校验 —— 不要边打字边报错
form.querySelectorAll('.cb-textbox').forEach(input => {
  input.addEventListener('blur', () => validateField(input));
  // 修正后立即清除错误，不等再次失焦
  input.addEventListener('input', () => {
    if (input.getAttribute('aria-invalid') === 'true') validateField(input);
  });
});

function validateField(input) {
  const field = input.closest('.cb-field');
  // 字段可能没有错误容器（比如自建的 cb-textbox）—— 不能假设它一定在
  const errEl = field && field.querySelector('p.cb-err');
  const errText = errEl && errEl.querySelector('[data-err-text]');

  let msg = '';
  if (input.required && !input.value.trim()) {
    msg = '这一项是必填的';
  } else if (input.name === 'port' && input.value) {
    const n = Number(input.value);
    if (!Number.isInteger(n) || n < 1024 || n > 65535) {
      msg = '端口必须是 1024–65535 之间的数字';
    }
  }

  if (msg) {
    if (errText) errText.textContent = msg;
    if (errEl) errEl.hidden = false;
    input.setAttribute('aria-invalid', 'true');
    input.classList.add('cb-textbox--error');
  } else {
    if (errEl) errEl.hidden = true;
    input.setAttribute('aria-invalid', 'false');
    input.classList.remove('cb-textbox--error');
  }
  return !msg;
}

// 提交时校验全部，滚动到第一个错误
form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const inputs = [...form.querySelectorAll('.cb-textbox')];
  const invalid = inputs.filter(i => !validateField(i));
  if (invalid.length) {
    invalid[0].scrollIntoView({ block: 'center', behavior: 'smooth' });
    invalid[0].focus();
    return;
  }

  const btn = form.querySelector('[type="submit"]');
  btn.disabled = true;
  btn.setAttribute('aria-busy', 'true');

  try {
    const res = await fetch('/api/deployments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(Object.fromEntries(new FormData(form)))
    });
    if (!res.ok) throw new Error(await res.text());
    window.Cobalt.toast({ variant: 'success', title: '部署已创建' });
  } catch (err) {
    window.Cobalt.toast({
      variant: 'error',
      title: '创建失败',
      message: err.message,
      action: { label: '重试', onClick: () => form.requestSubmit() }
    });
  } finally {
    btn.disabled = false;
    btn.removeAttribute('aria-busy');
  }
});
```

---

## 模板 C · 破坏性操作对话框

三级判定，**不要一律用「确定要删除吗？」**：

| 级别 | 场景 | 做法 |
|---|---|---|
| L1 可撤销 | 删除单条 | 直接执行 + Toast 带「撤销」（5s） |
| L2 需确认 | 批量删除 | 二次确认对话框 |
| L3 输入确认 | 删项目 / 清空数据 | 要求输入资源名 |

> **完整可抄的 JS 闭环**（触发 → 输入确认 → 危险按钮启用 → 删除 → 焦点处理）见
> `REFERENCE.md` 的「输入确认删除（完整闭环）」配方 —— 下面只给判定与 HTML 结构。

```html
<div class="cb-scrim" hidden>
  <div class="cb-dialog" role="dialog" aria-modal="true" aria-labelledby="dlg-title">
    <h3 id="dlg-title">删除项目 “api-gateway”？</h3>
    <p>
      这会永久删除 24 个部署记录、3 个环境变量和全部构建历史。此操作不可撤销。
    </p>

    <!-- L3：输入确认 -->
    <div class="cb-field cb-confirm-input">
      <label for="confirm">请输入 <code class="cb-code">api-gateway</code> 以确认</label>
      <input id="confirm" class="cb-textbox" autocomplete="off" spellcheck="false">
    </div>

    <div class="cb-actions">
      <button class="cb-btn" data-action="cancel">取消</button>
      <button class="cb-btn cb-btn--danger" data-action="confirm" disabled>删除项目</button>
    </div>
  </div>
</div>
```

---

### 有序列表：改变执行顺序

复制[拖拽排序](REFERENCE.md#拖拽排序)中的 `ol`，再用 `defer` 加载 [sortable.js](examples/sortable.js) 一次。脚本增强页面上已存在的固定列表，生成上移和下移按钮。保存时使用业务 ID，不要把当前位次当作 ID。

```js
document.querySelector('ol[data-cb-sortable]').addEventListener('cobalt:reorder', event => {
  const { item, from, to } = event.detail;
  const ids = Array.from(event.currentTarget.children, row => row.dataset.id);
  // 在这里把 ids 交给应用保存；from 和 to 从 0 开始，界面位次从 1 开始。
  console.log(item.dataset.id, from, to, ids);
});
```

取消拖动或放回原位不会触发事件。演示只改变当前页面；持久化、失败提示和回滚由应用负责。

## 模板 D · 数据表格

行和表头使用原生复选框。选中行标记跟随 `checked`，不在普通 `tr` 上维护第二套状态。表头半选、计数和取消需 JS：用 `defer` 加载 [table-selection.js](examples/table-selection.js) 一次，或复制[列表页全貌](REFERENCE.md#列表页全貌)里的脚本。行复选框请保留 `td > label > input` 结构。

```html
<div class="cb-datagrid" data-cb-selection>
  <!-- 保留表头，全选和取消始终可达 -->
  <div class="cb-bulkbar" hidden>
    <span role="status" data-cb-count></span>
    <span class="cb-toolbar-spacer"></span>
    <button type="button" class="cb-btn cb-btn--subtle cb-btn--sm" data-cb-clear>取消选择</button>
  </div>

  <table>
    <caption class="sr-only">部署记录</caption>
    <thead>
      <tr>
        <th scope="col">
          <label class="cb-checkbox cb-checkbox--sm"><input type="checkbox" data-cb-all disabled aria-label="选择本页全部服务"></label>
        </th>
        <th scope="col">服务</th>
        <th scope="col">状态</th>
        <th scope="col" class="cb-num">请求数</th>
        <th scope="col" class="cb-num">错误率</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><label class="cb-checkbox cb-checkbox--sm"><input type="checkbox" data-cb-row checked aria-label="选择 api-gateway"></label></td>
        <td>api-gateway</td>
        <td><span class="cb-status cb-status--ok">运行中</span></td>
        <td class="cb-num">1,284,930</td>
        <td class="cb-num">0.02%</td>
      </tr>
    </tbody>
  </table>
</div>
```

---

### 操作菜单与常驻提示条

- [单层操作菜单](REFERENCE.md#单层操作菜单)：用 `defer` 加载 [flyout.js](examples/flyout.js)，只增强 `data-cb-menu` 标记的组。把业务动作绑定到原生菜单按钮的 `click`，不要再给 Enter 和空格各绑一次。
- [可关闭的提示条](REFERENCE.md#可关闭的提示条)：用 `defer` 加载 [infobar.js](examples/infobar.js)。`data-cb-dismiss` 指向条外的稳定焦点目标；若需要重新显示，令对应提示条的 `hidden` 为 `false`。普通消息无需抢占式播报。

两个配方均可单独使用。引用文件和复制参考中的脚本二选一，不重复安装。

## 模板 E · Toast（瞬时反馈）

```js
window.Cobalt = window.Cobalt || {};

// 变体映射。CSS 里只有 .cb-toast--ok 和 .cb-toast--err ——
// 默认的 info 不需要修饰类（左边框本来就是 --system-attention）。
// 不要写成字符串直接拼接：那样会得到 "cb-toast" 加变体名的怪类名，
// 而那个类并不存在，样式静默失效。
const TOAST_VARIANT = { success: 'ok', ok: 'ok', error: 'err', err: 'err', info: '' };

Cobalt.toast = function ({ variant = 'info', title, message, action, duration } = {}) {
  // 缓存的宿主节点可能已经被移除（比如页面切换、测试清理）——
  // 那时再往里 appendChild 只会插进一个游离节点，toast 永远不显示。
  // 所以每次都要确认它还在文档里。
  const host = (Cobalt._toastHost && Cobalt._toastHost.isConnected)
    ? Cobalt._toastHost
    : (Cobalt._toastHost = (() => {
    const el = document.createElement('div');
    el.className = 'cb-toast-host';
    el.setAttribute('role', 'region');
    el.setAttribute('aria-label', '通知');
    document.body.appendChild(el);
    return (Cobalt._toastHost = el);
  })());

  const mod = TOAST_VARIANT[variant] ?? '';
  const el = document.createElement('div');
  el.className = 'cb-toast' + (mod ? ` cb-toast--${mod}` : '');
  el.setAttribute('role', variant === 'error' ? 'alert' : 'status');
  el.setAttribute('aria-live', variant === 'error' ? 'assertive' : 'polite');

  const body = document.createElement('div');
  body.className = 'cb-body';
  if (title) {
    const t = document.createElement('p');
    t.className = 'cb-title';
    t.textContent = title;
    body.appendChild(t);
  }
  if (message) {
    const m = document.createElement('p');
    m.className = 'cb-message';
    m.textContent = message;
    body.appendChild(m);
  }
  if (action) {
    const a = document.createElement('button');
    a.className = 'cb-toast-action';
    a.type = 'button';
    a.textContent = action.label;
    a.addEventListener('click', () => { action.onClick(); dismiss(); });
    body.appendChild(a);
  }
  el.appendChild(body);

  const close = document.createElement('button');
  close.className = 'cb-close';
  close.type = 'button';
  close.setAttribute('aria-label', '关闭通知');
  close.innerHTML = '<span class="fluent-icon">&#xE711;</span>';
  close.addEventListener('click', () => dismiss());
  el.appendChild(close);

  host.appendChild(el);

  // 最多同时 3 条，超出丢弃最旧的
  while (host.children.length > 3) host.firstElementChild.remove();

  // 有操作按钮时停留更久；鼠标悬停时暂停（用剩余时间续上，不是重新计时）
  let remaining = duration ?? (action ? 8000 : 4000);
  let startedAt = Date.now();
  let timer = setTimeout(dismiss, remaining);

  el.addEventListener('mouseenter', () => {
    clearTimeout(timer);
    remaining = Math.max(0, remaining - (Date.now() - startedAt));
  });
  el.addEventListener('mouseleave', () => {
    startedAt = Date.now();
    timer = setTimeout(dismiss, remaining);
  });

  function dismiss() {
    clearTimeout(timer);
    if (!el.isConnected) return;
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
      el.remove();
      return;
    }
    el.style.transition = 'opacity var(--duration-fast) var(--curve-accelerate-min),' +
                          'transform var(--duration-fast) var(--curve-accelerate-min)';
    el.style.opacity = '0';
    el.style.transform = 'translateX(16px)';
    // 兜底：transitionend 在某些情况下不会触发（元素在后台、动画被禁用、
    // 或者 transition 属性没生效）。只靠它就等于把元素永久留在 DOM 里。
    el.addEventListener('transitionend', () => el.remove(), { once: true });
    setTimeout(() => el.remove(), 600);
  }

  return { dismiss, el };
};
```

---

## 组件 CSS（不用抄，直接引）

上面各模板引用到的按钮、输入框、状态点等基础类，**外观全部在 `components.css` 里** ——
模板只负责结构和交互，不重复写组件样式。

```
<link rel="stylesheet" href="tokens.css">       <!-- 变量 -->
<link rel="stylesheet" href="components.css">   <!-- 组件外观 -->
```

> 这一节以前放的是 545 行重复的组件 CSS。删掉的原因见 `CONTRIBUTING.md` 铁律二：
> 两套定义必然漂移。

---

## 自检清单（交付前逐项过）

```
[ ] python cobalt.py lint <你的目录>    → 0 error
    （没有 Python 就人工过 AI-CONTRACT.md §6 的清单）
[ ] Tab 键走一遍，焦点环处处可见
[ ] 切 data-density="compact" 不破版
[ ] 切 data-theme="dark" 正常
[ ] 缩放到 200% 不破版
[ ] 空 / 加载 / 错误三态都实现且尺寸一致
[ ] 所有数字右对齐 + tabular-nums
[ ] 按钮用动词，没有「确定」
[ ] 错误信息含「原因 + 怎么办」
[ ] 图标按钮都有 aria-label
```

---

## 常见错误对照

| AI 的默认输出 | Cobalt 的正确写法 |
|---|---|
| `background: #3b82f6` | `background: var(--accent-fill-default)` |
| `font-semibold` on button | `font-weight: var(--font-weight-regular)`（400） |
| `border-radius: 8px` on button | `var(--corner-control)`（4px） |
| `transition: all .2s` | `transition: background-color var(--duration-faster) var(--curve-easy-ease)` |
| `input:focus { outline: none; border-color: blue }` | `input:focus { outline: none; border-bottom-color: var(--accent-fill-default); background: var(--control-fill-input-active) }` |
| `box-shadow: 0 1px 2px rgba(0,0,0,.1)` | `var(--shadow-card)`（两段式） |
| `height: 32px` | `height: var(--control-height)` |
| `<button>确定</button>` | `<button>保存</button>` |
| 选中项 `background: #e5f0ff` | `var(--subtle-fill-secondary)` + 左侧 3×16 强调色胶囊 |
| 状态用彩色胶囊标签 | 8px 方块色点 + 文字 |
