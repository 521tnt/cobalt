/* Cobalt · 行为审计
 *
 * 和 audit_render.js 的分工：
 *   audit_render.js   查「长什么样」—— 读 getComputedStyle
 *   audit_behavior.js 查「动起来对不对」—— 真的派发事件、真的断言结果
 *
 * 为什么需要它：
 *   配方里的 JS 之前只做了语法检查（node --check）。语法正确 ≠ 逻辑正确。
 *   这里把每段配方代码真的跑一遍，验证它确实做到了它声称的事。
 *
 * 用法：在 preview.html 里执行本文件。输出 PASS n 或失败详情。
 */
(async function () {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const fails = [];
  // 页面里没有这个组件 → 跳过，不算失败。
  // 这样同一个脚本可以拿去测任何用了 Cobalt 的页面，而不只是 preview.html。
  const skips = [];
  let n = 0;
  const ok = (name) => { n++; };
  const skip = (name) => { skips.push(name); };
  const bad = (name, detail) => { n++; fails.push(`${name}${detail ? ' — ' + detail : ''}`); };
  const eq = (name, actual, want) => {
    n++;
    // DOM 元素序列化后往往都是 {}，校验焦点必须比较节点本身。
    if (actual instanceof Node || want instanceof Node) {
      const describe = el => el?.outerHTML?.split('>')[0].slice(0, 100) || String(el);
      if (actual !== want) fails.push(`${name}: 实际 ${describe(actual)}，期望 ${describe(want)}`);
      return;
    }
    if (JSON.stringify(actual) !== JSON.stringify(want)) {
      fails.push(`${name}: 实际 ${JSON.stringify(actual)}，期望 ${JSON.stringify(want)}`);
    }
  };

  // ---------- 1. 文件拖放区 ----------
  {
    const zone = document.querySelector('.cb-dropzone');
    if (!zone) skip('拖放区');
    else {
      ok();
      // 和 REFERENCE.md「文件上传」配方一致
      ['dragenter', 'dragover'].forEach((ev) =>
        zone.addEventListener(ev, (e) => {
          e.preventDefault();
          zone.classList.add('cb-dropzone--active');
        }));
      ['dragleave', 'drop'].forEach((ev) =>
        zone.addEventListener(ev, (e) => {
          e.preventDefault();
          zone.classList.remove('cb-dropzone--active');
        }));
      const fire = (t) => zone.dispatchEvent(new Event(t, { bubbles: true, cancelable: true }));
      zone.classList.remove('cb-dropzone--active');
      fire('dragenter'); await Promise.resolve();
      eq('拖入时高亮', zone.classList.contains('cb-dropzone--active'), true);
      fire('dragleave'); await Promise.resolve();
      eq('拖离时取消高亮', zone.classList.contains('cb-dropzone--active'), false);
    }
  }

  // ---------- 2. 危险操作确认 ----------
  {
    const dlg = document.querySelector('.cb-dialog');
    const input = dlg && dlg.querySelector('.cb-textbox');
    const danger = dlg && dlg.querySelector('.cb-btn--danger');
    if (!input || !danger) skip('确认对话框');
    else {
      ok();
      const WANT = 'api-gateway';
      input.addEventListener('input', () => { danger.disabled = input.value !== WANT; });
      const type = (v) => { input.value = v; input.dispatchEvent(new Event('input', { bubbles: true })); };
      type('api'); eq('输一半不能点', danger.disabled, true);
      type('api-gateway '); eq('尾随空格不能点（不 trim）', danger.disabled, true);
      type('api-gateway'); eq('输对可以点', danger.disabled, false);
      type(''); eq('清空又变回禁用', danger.disabled, true);
    }
  }

  // ---------- 3. 只测标记过的示例表格，不替页面写选择逻辑 ----------
  {
    const grid = document.querySelector('#serviceGrid[data-cb-selection]');
    if (!grid) skip('批量操作条示例');
    else {
      const bulk = grid.querySelector('.cb-bulkbar');
      const count = grid.querySelector('[data-cb-count]');
      const clear = grid.querySelector('[data-cb-clear]');
      const all = grid.querySelector('[data-cb-all]');
      const boxes = [...grid.querySelectorAll('[data-cb-row]')];
      const original = boxes.map(box => box.checked);
      const previous = document.activeElement;
      const check = (label, selected, mixed, full) => {
        eq(`${label} 计数与勾选一致`, [count.textContent, boxes.filter(b => b.checked).length], [`已选 ${selected} 项`, selected]);
        eq(`${label} 表头状态`, [all.indeterminate, all.checked], [mixed, full]);
        eq(`${label} 批量条参与布局`, !!bulk.getClientRects().length, selected > 0);
      };
      try {
        eq('表头可操作', all.disabled, false);
        clear.click();
        check('清空', 0, false, false);
        boxes[0].click();
        check('单选', 1, true, false);
        const mixedMark = getComputedStyle(all, '::after');
        eq('半选用原生绘制或横杠', getComputedStyle(all).appearance !== 'none' ||
          (mixedMark.content !== 'none' && mixedMark.height === '2px' && mixedMark.width === '10px'), true);
        all.click();
        check('从半选到全选', boxes.length, false, true);
        all.click();
        check('再点表头', 0, false, false);
        boxes.at(-1).disabled = true;
        all.click();
        check('排除禁用项', boxes.length - 1, false, true);
        eq('禁用行不变', boxes.at(-1).checked, false);
        clear.focus();
        clear.click();
        eq('取消后焦点回到表头', document.activeElement, all);
      } finally {
        boxes.at(-1).disabled = false;
        boxes.forEach((box, i) => { box.checked = original[i]; });
        boxes[0].dispatchEvent(new Event('change', { bubbles: true }));
        previous?.focus({ preventScroll: true });
      }
    }
  }

  // ---------- 4. 拖拽排序 ----------
  {
    const list = document.getElementById('sortableDemo');
    if (!list) skip('拖拽演示列表');
    else {
      const items = [...list.children];
      const order = () => [...list.children].map(el => items.indexOf(el));
      const [first, second, last] = items;
      const handle = last.querySelector('.cb-drag-handle');
      const up = second.querySelector('[data-cb-move="up"]');
      const down = second.querySelector('[data-cb-move="down"]');
      const status = list.nextElementSibling;
      const original = status.textContent;
      const previous = document.activeElement;
      const moves = [];
      const record = ({ detail }) => moves.push([items.indexOf(detail.item), detail.from, detail.to]);
      const dt = new DataTransfer();
      const drag = (target, type, y = 0) => target.dispatchEvent(new DragEvent(type, {
        bubbles: true, cancelable: true, dataTransfer: dt, clientY: y,
      }));
      const positions = () => [...list.querySelectorAll('.cb-meta')].map(m => m.textContent);
      list.addEventListener('cobalt:reorder', record);
      try {
        eq('排序列表保留原生结构', list.matches('ol') && items.every(el => el.matches('li')), true);
        eq('只从手柄开始拖动', handle.draggable && !last.draggable, true);
        eq('外来拖动不被接管', drag(first, 'dragover'), true);
        drag(handle, 'dragstart');
        eq('拖动中有抬起样式', last.classList.contains('cb-list-item--dragging'), true);
        drag(first, 'dragover', first.getBoundingClientRect().top + 2);
        eq('上沿显示前插标记', first.dataset.cbDrop, 'before');
        eq('经过其他行不改变顺序', order(), [0, 1, 2]);
        drag(handle, 'dragend');
        eq('取消后原顺序不变', order(), [0, 1, 2]);
        eq('取消后不留拖动状态', !!list.querySelector('[data-cb-drop], .cb-list-item--dragging'), false);
        eq('取消不触发持久化事件', moves.length, 0);
        drag(handle, 'dragstart');
        drag(first, 'dragover', first.getBoundingClientRect().top + 2);
        drag(first, 'drop');
        drag(handle, 'dragend');
        eq('放到首行之前', order(), [2, 0, 1]);
        eq('更新实际位次', positions(), ['第 1 位', '第 2 位', '第 3 位']);
        eq('移动结果有状态播报', status.matches('[role="status"]') && status.textContent.includes('第 1 位'), true);
        drag(handle, 'dragstart');
        drag(second, 'dragover', second.getBoundingClientRect().bottom - 2);
        eq('下沿显示后插标记', second.dataset.cbDrop, 'after');
        drag(second, 'drop');
        drag(handle, 'dragend');
        eq('放到末行后精确还原', order(), [0, 1, 2]);
        eq('移动事件与顺序一致', moves, [[2, 2, 0], [2, 0, 2]]);
        eq('上移按钮包含项目名', up.ariaLabel, `上移 ${second.querySelector('.cb-name').textContent.trim()}`);
        up.click();
        eq('点击上移', order(), [1, 0, 2]);
        eq('到达边界仍保留焦点', document.activeElement, up);
        eq('首行上移不可用', up.getAttribute('aria-disabled'), 'true');
        up.click();
        eq('边界按键不多发事件', moves.length, 3);
        down.click();
        eq('点击下移后精确还原', order(), [0, 1, 2]);
        eq('恢复中间项按钮状态', [up.ariaDisabled, down.ariaDisabled], ['false', 'false']);
      } finally {
        list.removeEventListener('cobalt:reorder', record);
        status.textContent = original;
        previous?.focus({ preventScroll: true });
      }
    }
  }

  // ---------- 5. 标签与分段控件：选中、焦点、面板必须同步 ----------
  {
    const groups = [...document.querySelectorAll('[data-cb-tabs]')];
    if (!groups.length) skip('标签面板');
    const previous = document.activeElement;
    for (const group of groups) {
      const label = group.ariaLabel || group.id;
      const tabs = [...group.querySelectorAll(':scope > [role="tab"]')];
      const panels = tabs.map(t => document.getElementById(t.getAttribute('aria-controls')));
      const available = tabs.filter(t => !t.matches(':disabled, [hidden], [aria-disabled="true"]'));
      const selected = () => tabs.find(t => t.ariaSelected === 'true');
      const initial = selected();
      if (!group.matches('[role="tablist"]') || !available.includes(initial) || !group.ariaLabel ||
          panels.some((p, i) => !p?.matches('[role="tabpanel"]') || !tabs[i].id ||
            p.getAttribute('aria-labelledby') !== tabs[i].id || !p.textContent.trim())) {
        bad(`${label} 标签和面板应有名称、选中项和双向引用`);
        continue;
      }
      const others = groups.filter(g => g !== group);
      const otherSelection = () => others.map(g => g.querySelector('[aria-selected="true"]')?.id);
      const before = otherSelection();
      const check = (step, target) => {
        eq(`${label} ${step} 选中及唯一 Tab 入口`, tabs.every(t =>
          t.ariaSelected === String(t === target) && t.tabIndex === (t === target ? 0 : -1)), true);
        eq(`${label} ${step} 只有对应面板参与布局`, panels.every((p, i) =>
          p.hidden === (tabs[i] !== target) && !!p.getClientRects().length === (tabs[i] === target)), true);
      };
      const press = (key, target) => {
        document.activeElement.dispatchEvent(new KeyboardEvent('keydown', { key, bubbles: true, cancelable: true }));
        eq(`${label} ${key} 焦点`, document.activeElement, target);
        check(key, target);
      };
      const first = available[0], last = available.at(-1);
      const next = group.matches(':dir(rtl)') ? 'ArrowLeft' : 'ArrowRight';
      const prev = next === 'ArrowLeft' ? 'ArrowRight' : 'ArrowLeft';
      try {
        check('初始', initial);
        initial.focus({ preventScroll: true });
        press('End', last);
        press(next, first);
        press(prev, last);
        press('Home', first);
        press(next, available[1] || first);
        const style = getComputedStyle(document.activeElement);
        eq(`${label} 焦点可见`, style.boxShadow !== 'none' || style.outlineStyle !== 'none', true);
        last.click();
        check('点击', last);
        eq(`${label} 其他组未切换`, otherSelection(), before);
      } finally {
        initial.click();
        previous?.focus({ preventScroll: true });
      }
    }
  }

  // ---------- 6. 模态对话框与抽屉 ----------
  modalSection: {
    // 这节后面有多处直接读 document.getElementById('dlgScrim')，
    // 页面里没有就整节跳过 —— 否则会 getComputedStyle(null) 抛异常，
    // 把整轮审计带崩（而且崩得静默）。
    if (!document.getElementById('dlgScrim') && !document.getElementById('drawerScrim')) {
      skip('模态对话框与抽屉');
      break modalSection;
    }
    // 动画会让元素在测量时还没到位 —— 全程关掉
    const st = document.createElement('style');
    st.textContent = '*, *::before, *::after { animation: none !important; transition: none !important; }';
    document.head.appendChild(st);

    const FOCUSABLE = 'button:not([disabled]), [href], input:not([disabled]), ' +
      'select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])';
    const esc = () => document.dispatchEvent(
      new KeyboardEvent('keydown', { key: 'Escape', bubbles: true, cancelable: true }));
    const tab = (shift) => document.dispatchEvent(
      new KeyboardEvent('keydown', { key: 'Tab', shiftKey: !!shift, bubbles: true, cancelable: true }));

    for (const [openId, scrimId, label] of [
      ['openDlg', 'dlgScrim', '对话框'],
      ['openDrawer', 'drawerScrim', '抽屉'],
    ]) {
      const btn = document.getElementById(openId);
      const scrim = document.getElementById(scrimId);
      if (!btn || !scrim) { skip(`${label}`); continue; }
      ok();
      const panel = scrim.querySelector('[role="dialog"]');

      eq(`${label} 初始隐藏`, scrim.hidden, true);

      btn.focus();
      btn.click();
      await Promise.resolve();
      eq(`${label} 打开后可见`, scrim.hidden, false);
      eq(`${label} 焦点进入面板`, panel.contains(document.activeElement), true);
      // 隐藏的浮层必须真的 display:none，否则里面的按钮还能被 Tab 到
      eq(`${label} 打开后是 display:grid`, getComputedStyle(scrim).display, 'grid');

      // 背景必须被 inert + aria-hidden 关掉（PATTERNS 4.4）
      const bgSec = [...document.querySelectorAll('main > *')].find((el) => !el.contains(scrim));
      eq(`${label} 打开后背景 inert`, !!(bgSec && bgSec.inert), true);
      eq(`${label} 打开后背景 aria-hidden`,
        !!(bgSec && bgSec.getAttribute('aria-hidden') === 'true'), true);

      // toast 宿主是 live region：弹层打开时不能被 inert / aria-hidden 闷掉（a11y 审计第 4 条）
      if (window.Cobalt && typeof Cobalt.toast === 'function') {
        Cobalt.toast({ variant: 'info', title: '测试', message: '弹层打开期间的通知', duration: 60000 });
        const th = document.querySelector('.cb-toast-host');
        eq(`${label} 打开时 toast 宿主不被 inert`,
          !!(th && th.inert === false && th.getAttribute('aria-hidden') !== 'true'), true);
        if (th) th.querySelectorAll('.cb-toast').forEach((n) => n.remove());
      }

      // 焦点陷阱：Tab 从最后一个回到第一个，Shift+Tab 从第一个跳到最后
      const items = [...panel.querySelectorAll(FOCUSABLE)].filter((e) => e.offsetParent !== null);
      if (items.length < 2) bad(`${label} 可聚焦元素不足`, String(items.length));
      else {
        ok();
        items[items.length - 1].focus();
        tab(false);
        await Promise.resolve();
        eq(`${label} Tab 从末尾回到开头`, document.activeElement, items[0]);
        items[0].focus();
        tab(true);
        await Promise.resolve();
        eq(`${label} Shift+Tab 从开头跳到最后`, document.activeElement, items[items.length - 1]);
      }

      esc();
      await Promise.resolve();
      eq(`${label} Esc 关闭`, scrim.hidden, true);
      eq(`${label} 焦点回到触发按钮`, document.activeElement, btn);
      eq(`${label} 关闭后背景 inert 恢复`, document.querySelectorAll('[inert]').length, 0);
    }

    // 关闭后必须是 display:none —— 这是「假模态」的判定点
    if (document.getElementById('dlgScrim')) {
      eq('对话框隐藏后 display:none', getComputedStyle(document.getElementById('dlgScrim')).display, 'none');
    }

    // 危险操作确认在对话框里也要生效
    const dl = document.getElementById('openDlg');
    const ds = document.getElementById('dlgScrim');
    const dInput = document.getElementById('dlgInput');
    const dOk = document.getElementById('dlgOk');
    if (dl && ds && dInput && dOk) {
      ok();
      dl.click();
      await Promise.resolve();
      eq('对话框里确认按钮初始禁用', dOk.disabled, true);
      dInput.value = 'api-gatewayx';
      dInput.dispatchEvent(new Event('input', { bubbles: true }));
      eq('输错仍然禁用', dOk.disabled, true);
      dInput.value = 'api-gateway';
      dInput.dispatchEvent(new Event('input', { bubbles: true }));
      eq('输对启用', dOk.disabled, false);
      dInput.value = '';
      dInput.dispatchEvent(new Event('input', { bubbles: true }));
      eq('清空又禁用', dOk.disabled, true);
      esc();
      await Promise.resolve();
    }

    // 叠层：对话框开着时打开命令面板再关掉，对话框的背景 inert 不能被一起清掉
    if (dl && ds && window.__cobaltPalette) {
      dl.click(); await Promise.resolve();
      document.getElementById('openPalette').click(); await Promise.resolve();
      window.__cobaltPalette.close(); await Promise.resolve();
      eq('关掉上层后下层的 inert 仍在', document.querySelectorAll('[inert]').length > 0, true);
      esc(); await Promise.resolve();
      eq('两层都关后 inert 归零', document.querySelectorAll('[inert]').length, 0);
    }

    st.remove();
  }

  // ---------- 7. Toast ----------
  {
    const has = window.Cobalt && typeof Cobalt.toast === 'function';
    if (!has) skip('Toast helper ');
    else {
      ok();
      const host = () => document.querySelector('.cb-toast-host');
      const clear = () => { const h = host(); if (h) h.innerHTML = ''; };

      clear();
      const a = Cobalt.toast({ variant: 'success', title: 'A', duration: 60000 });
      eq('success 映射到 cb-toast--ok', a.el.className, 'cb-toast cb-toast--ok');
      const b = Cobalt.toast({ variant: 'error', title: 'B', duration: 60000 });
      eq('error 映射到 cb-toast--err', b.el.className, 'cb-toast cb-toast--err');
      const c = Cobalt.toast({ variant: 'info', title: 'C', duration: 60000 });
      eq('info 不加修饰类', c.el.className, 'cb-toast');

      // 类名必须真实存在于样式表，否则样式静默失效
      const probe = document.createElement('div');
      probe.className = 'cb-toast--ok';
      document.body.appendChild(probe);
      const styled = getComputedStyle(probe).borderLeftColor;
      probe.remove();
      eq('cb-toast--ok 有真实样式', styled !== 'rgba(0, 0, 0, 0)' && styled !== 'transparent', true);

      eq('宿主容器只有一个', document.querySelectorAll('.cb-toast-host').length, 1);

      // 关闭按钮要真的能关。
      // 注意：headless / CI 环境常把 prefers-reduced-motion 报成 reduce，
      // 这时组件是「直接移除」而不是「渐隐后移除」—— 两条路径都对，
      // 断言必须同时容纳，否则本地绿、CI 红（真的踩过）。
      const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
      a.dismiss();
      await Promise.resolve();
      if (reduced) {
        eq('减少动效时直接移除（不走渐变）', a.el.isConnected, false);
      } else {
        eq('dismiss 后透明度归零', a.el.style.opacity, '0');
      }

      // 最多同时 3 条
      clear();
      for (let i = 1; i <= 5; i++) Cobalt.toast({ variant: 'success', title: '第' + i + '条', duration: 60000 });
      eq('最多同时 3 条', host().children.length, 3);
      eq('丢弃的是最旧的', host().firstElementChild.querySelector('.cb-title').textContent, '第3条');

      // 关闭按钮存在且可点击
      const first = host().firstElementChild;
      const closeBtn = first.querySelector('.cb-close');
      eq('每条都有关闭按钮', !!closeBtn, true);
      if (closeBtn) {
        const before = host().children.length;
        closeBtn.click();
        await Promise.resolve();
        if (reduced) {
          eq('减少动效时点关闭直接移除', first.isConnected, false);
        } else {
          eq('点关闭后立即开始消失', first.style.opacity, '0');
          eq('条数没变（过渡结束后才移除）', host().children.length, before);
        }
        // 两种模式下都必须保证「最终从 DOM 里消失」——
        // 元素永久留在 DOM 是这个组件最需要防的失效（600ms 兜时就是为它写的）
        let gone = false;
        for (let i = 0; i < 40; i++) {
          if (!host().contains(first)) { gone = true; break; }
          await new Promise((r) => setTimeout(r, 25));
        }
        eq('最终一定从 DOM 移除（含兜时）', gone, true);
      }

      clear();
      if (host()) host().remove();
    }
  }

  // ---------- 8. Tooltip 与 Flyout ----------
  {
    // Tooltip：纯 CSS，hover / focus-within 触发
    const ta = document.querySelector('.cb-tooltip-anchor');
    const tip = ta && ta.querySelector('.cb-tooltip');
    if (!tip) skip('Tooltip ');
    else {
      ok();
      const btn = ta.querySelector('button');
      btn.blur();
      eq('Tooltip 默认不可见', getComputedStyle(tip).visibility, 'hidden');
      btn.focus();
      await Promise.resolve();
      eq('聚焦时可见', getComputedStyle(tip).visibility, 'visible');
      btn.blur();
      await Promise.resolve();
      eq('失焦后隐藏', getComputedStyle(tip).visibility, 'hidden');
      // role=tooltip 必须存在，读屏软件才知道这是提示
      eq('role=tooltip', tip.getAttribute('role'), 'tooltip');
    }

    // 从真实控件检查行为，不依赖页面暴露的全局 helper。
    const btn = document.querySelector('#flyoutAnchor[data-cb-menu] #flyoutBtn');
    if (!btn) skip('菜单示例');
    else {
      const panel = document.getElementById(btn.getAttribute('aria-controls'));
      const other = document.getElementById('flyoutEndBtn');
      const otherPanel = document.getElementById(other.getAttribute('aria-controls'));
      const result = document.getElementById('menuResult');
      const saved = result.textContent;
      const items = [...panel.querySelectorAll('[role="menuitem"]')];
      const key = (key, options = {}) => document.activeElement.dispatchEvent(
        new KeyboardEvent('keydown', { key, ...options, bubbles: true, cancelable: true }));
      const down = el => el.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true }));
      eq('Flyout 初始隐藏', panel.hidden, true);
      eq('菜单与触发按钮互相引用', panel.getAttribute('aria-labelledby'), btn.id);
      eq('菜单项使用原生非提交按钮', items.every(el => el.matches('button[type="button"]')), true);
      btn.focus();
      btn.click();
      eq('点击后打开', panel.hidden, false);
      eq('aria-expanded=true', btn.getAttribute('aria-expanded'), 'true');
      eq('打开后焦点在第一项', document.activeElement, items[0]);
      eq('菜单只有一个 Tab 入口', items.filter(el => el.tabIndex === 0).length, 1);
      eq('不拦截组合键', key('ArrowDown', { ctrlKey: true }), true);
      eq('不拦截输入法按键', key('ArrowDown', { isComposing: true }), true);
      key('ArrowDown');
      eq('ArrowDown 到第二项', document.activeElement, items[1]);
      eq('焦点入口跟随', items.map(el => el.tabIndex), [-1, 0, -1, -1]);
      key('ArrowDown');
      eq('跳过禁用项和分隔线', document.activeElement, items.at(-1));
      key('ArrowDown');
      eq('末尾向下循环到第一项', document.activeElement, items[0]);
      key('ArrowUp');
      eq('开头向上循环到最后一项', document.activeElement, items.at(-1));
      key('Home');
      eq('Home 到第一项', document.activeElement, items[0]);
      items[1].hidden = true;
      key('ArrowDown');
      eq('隐藏项退出布局与方向键顺序', !items[1].getClientRects().length && document.activeElement === items.at(-1), true);
      items[1].hidden = false;
      key('Escape');
      eq('Esc 关闭', panel.hidden, true);
      eq('Esc 后 aria-expanded=false', btn.getAttribute('aria-expanded'), 'false');
      eq('Esc 后焦点回到按钮', document.activeElement, btn);
      key('ArrowUp');
      eq('触发按钮上箭头从末项打开', document.activeElement, items.at(-1));
      items[1].querySelector('.fluent-icon').click();
      eq('点图标只选中对应命令', result.textContent, '已选择：重命名');
      eq('点菜单项关闭并返回触发按钮', panel.hidden && document.activeElement === btn, true);
      btn.click();
      down(items[0]);
      eq('点菜单内部不关', panel.hidden, false);
      down(document.body);
      eq('点外部关闭', panel.hidden, true);
      btn.click();
      other.click();
      eq('打开第二组会收起第一组', panel.hidden && !otherPanel.hidden, true);
      btn.focus();
      eq('程序化移出后关闭且不抢回焦点', otherPanel.hidden && document.activeElement === btn, true);
      eq('关闭后不拦截页面方向键', key('End'), true);
      eq('隐藏后 display:none', getComputedStyle(panel).display, 'none');
      const enabled = items.filter(item => !item.disabled);
      try {
        for (const item of enabled) item.disabled = true;
        btn.click();
        eq('没有可用命令时不打开', panel.hidden && btn.ariaExpanded === 'false' && document.activeElement === btn, true);
      } finally {
        for (const item of enabled) item.disabled = false;
      }
      btn.click();
      items[1].setAttribute('aria-disabled', 'true');
      items[1].click();
      eq('ARIA 禁用项不激活', !panel.hidden && document.activeElement === items[0], true);
      items[1].removeAttribute('aria-disabled');
      key('Escape');
      result.textContent = saved;
    }
  }

  // ---------- 9. 表格排序 ----------
  {
    const table = document.querySelector('.cb-datagrid table');
    if (!table) skip('表格');
    else tableSection: {
      ok();
      const tbody = table.tBodies[0];
      const col = (i) => [...tbody.rows].map((r) => r.cells[i].textContent.trim());
      const th = (i) => table.querySelector(`th[data-col="${i}"]`);

      // 表头必须是按钮 —— 裸 th 键盘不可达
      const thBtn = th(5) && th(5).querySelector('.cb-sort-btn');
      // 别的页面也可能有 .cb-datagrid，但列结构完全不同。
      // 不判断就会对 null 调 .click()，整个审计崩掉 —— 而崩掉是静默的。
      if (!thBtn || !th(1)) { skip('表格排序（列结构不匹配）'); break tableSection; }
      eq('表头是 button（键盘可达）', thBtn && thBtn.tagName, 'BUTTON');
      eq('按钮可 Tab 到达', thBtn && thBtn.tabIndex >= 0, true);

      // 初始状态：按服务名升序，且 DOM 顺序与 aria-sort 一致
      eq('初始 aria-sort', th(1).getAttribute('aria-sort'), 'ascending');
      const names = col(1);
      const selectedRows = () => [...tbody.querySelectorAll('[data-cb-row]:checked')].map(box => box.ariaLabel).sort();
      const selectedBefore = selectedRows();
      eq('初始顺序已按名称升序', names.join(',') === [...names].sort().join(','), true);

      // 数字列升序：空值沉底
      thBtn.click();
      await Promise.resolve();
      eq('点击后变升序', th(5).getAttribute('aria-sort'), 'ascending');
      const asc = col(5);
      eq('升序第一个是 1.24s', asc[0], '1.24s');
      eq('升序空值沉底', asc[asc.length - 1], '—');

      // 再点变降序，空值仍沉淀
      thBtn.click();
      await Promise.resolve();
      eq('再点变降序', th(5).getAttribute('aria-sort'), 'descending');
      const desc = col(5);
      eq('降序第一个是 12.40s', desc[0], '12.40s');
      eq('降序空值仍然沉底', desc[desc.length - 1], '—');
      if (tbody.querySelector('[data-cb-row]')) eq('排序保留勾选的服务', selectedRows(), selectedBefore);

      // 同一时刻只有一列处于排序状态
      eq('只有一列有排序状态',
        [...table.querySelectorAll('th[data-col]')]
          .filter((x) => x.getAttribute('aria-sort') !== 'none').length, 1);
      eq('服务列的 aria-sort 已被复位', th(1).getAttribute('aria-sort'), 'none');

      // 百分比与千分位都要解析对，否则排序会把 100% 排在 0.02% 前面
      th(7).querySelector('.cb-sort-btn').click();
      await Promise.resolve();
      eq('百分号列升序', col(7)[0], '0.02%');
      th(7).querySelector('.cb-sort-btn').click();
      await Promise.resolve();
      eq('百分号列降序', col(7)[0], '100%');

      th(6).querySelector('.cb-sort-btn').click();
      await Promise.resolve();
      const reqAsc = col(6);
      eq('千分位升序第一个是 0', reqAsc[0], '0');

      // 收尾：恢复按名称升序，免得影响后续手动检查
      th(1).querySelector('.cb-sort-btn').click();
      await Promise.resolve();
    }
  }

  // ---------- 10. 命令面板 ----------
  {
    const pal = window.__cobaltPalette;
    if (!pal) skip('命令面板 helper ');
    else {
      ok();
      const scrim = document.getElementById('paletteScrim');
      const input = document.getElementById('paletteInput');
      const empty = document.getElementById('paletteEmpty');
      const openBtn = document.getElementById('openPalette');
      const sel = () => pal.visible()
        .findIndex((e) => e.getAttribute('aria-selected') === 'true');
      const key = (k) => document.dispatchEvent(
        new KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true }));
      const kv = (k, mods) => document.dispatchEvent(
        new KeyboardEvent('keydown', Object.assign({ key: k, bubbles: true, cancelable: true }, mods)));
      const type = (v) => { input.value = v; input.dispatchEvent(new Event('input', { bubbles: true })); };

      eq('初始隐藏', scrim.hidden, true);

      // 快捷键应回到原操作位置，点击入口则应回到入口按钮。
      const origin = document.activeElement === document.body ? openBtn : document.activeElement;
      kv('k', { ctrlKey: true });
      await Promise.resolve();
      eq('Ctrl+K 打开', scrim.hidden, false);
      eq('焦点在输入框', document.activeElement, input);
      eq('初始全部可见', pal.visible().length, 6);
      eq('初始选中第一项', sel(), 0);

      type('deploy');
      await Promise.resolve();
      eq('输入即过滤', pal.visible().length, 4);
      eq('过滤后选中第一项', sel(), 0);
      // [hidden] 的 UA display:none 会被 .cb-palette-item 的 display:flex 盖掉 →
      // 过滤掉的项还在画面和 AX 树里（a11y 审计第 1 条）。必须量真实盒模型。
      const shownItems = [...scrim.querySelectorAll('.cb-palette-item')].filter((el) => el.offsetParent !== null).length;
      eq('过滤后真正可见的项 = 4', shownItems, 4);

      key('ArrowDown'); await Promise.resolve();
      eq('ArrowDown 下移', sel(), 1);
      key('ArrowUp'); await Promise.resolve();
      eq('ArrowUp 上移', sel(), 0);

      // 过滤到没有结果
      type('zzzz');
      await Promise.resolve();
      eq('无结果时列表为空', pal.visible().length, 0);
      eq('无结果时有提示', empty.hidden, false);
      eq('无结果时过滤项真的不可见（display:none）',
        [...scrim.querySelectorAll('.cb-palette-item')].filter((el) => el.offsetParent !== null).length, 0);

      // 恢复
      type('');
      await Promise.resolve();
      eq('清空搜索后全部回来', pal.visible().length, 6);
      eq('无结果提示隐藏', empty.hidden, true);

      key('Escape'); await Promise.resolve();
      eq('Esc 关闭', scrim.hidden, true);
      eq('快捷键打开后 Esc 返回原焦点', document.activeElement, origin);

      // Tab 陷阱：命令面板是 aria-modal，Tab 不该跑到遮罩后面
      openBtn.focus();
      openBtn.click();
      await Promise.resolve();
      eq('打开后焦点在输入框', document.activeElement, input);
      key('Tab'); await Promise.resolve();
      eq('Tab 后焦点仍在面板内', scrim.contains(document.activeElement), true);
      key('Escape'); await Promise.resolve();
      eq('Tab 测试后 Esc 关闭', scrim.hidden, true);
      eq('点击打开后 Esc 返回触发按钮', document.activeElement, openBtn);

      // Enter 执行：应当关闭面板并产生一条 toast
      openBtn.focus();
      openBtn.click();
      await Promise.resolve();
      type('日志');
      await Promise.resolve();
      eq('中文关键词能匹配', pal.visible().length, 1);
      const before = document.querySelectorAll('.cb-toast-host .cb-toast').length;
      key('Enter'); await Promise.resolve();
      eq('Enter 执行后关闭', scrim.hidden, true);
      eq('Enter 产生一条 toast',
        document.querySelectorAll('.cb-toast-host .cb-toast').length, before + 1);

      // 点击条目 = Enter：执行并关闭
      openBtn.focus();
      openBtn.click();
      await Promise.resolve();
      const clickBefore = document.querySelectorAll('.cb-toast-host .cb-toast').length;
      pal.visible()[0].click();
      await Promise.resolve();
      eq('点击条目后关闭', scrim.hidden, true);
      eq('点击条目产生一条 toast',
        document.querySelectorAll('.cb-toast-host .cb-toast').length, clickBefore + 1);

      // 收尾：清掉测试过程中产生的 toast
      const host = document.querySelector('.cb-toast-host');
      if (host) host.remove();
    }
  }

  // ---------- 12. TreeView 展开 / 折叠 ----------
  {
    const tree = document.querySelector('.cb-tree');
    const branches = tree ? [...tree.querySelectorAll('details.cb-tree-item')] : [];
    if (!tree) skip('TreeView（页面里没有）');
    else if (!branches.length) skip('TreeView 分支（没有 <details> 结构）');
    else {
      // 过渡会让读数停在起始值 —— 全程关掉，别靠等
      const kill = document.createElement('style');
      kill.textContent = '.cb-tree-chevron{transition:none !important}';
      document.head.appendChild(kill);
      const d = branches[0];
      const wasOpen = d.open;
      const previous = document.activeElement;
      try {
        const chev = d.querySelector('.cb-tree-summary .cb-tree-chevron');
        const rot = () => {
          const m = getComputedStyle(chev).transform;
          if (m === 'none') return 0;
          const n = m.match(/matrix\(([^)]+)\)/);
          if (!n) return 0;
          const parts = n[1].split(',').map(Number);
          return Math.round(Math.atan2(parts[1], parts[0]) * 180 / Math.PI);
        };

        ok();
        eq('分支是 <details>', d.tagName, 'DETAILS');
        eq('标题行是 <summary>', !!d.querySelector('.cb-tree-summary'), true);
        const sum = d.querySelector('.cb-tree-summary');
        sum.focus({ preventScroll: true });
        eq('summary 可被键盘聚焦', document.activeElement, sum);

        d.open = true;
        void d.offsetHeight;
        const hOpen = d.getBoundingClientRect().height;
        eq('展开时箭头旋转 90°', rot(), 90);

        d.open = false;
        void d.offsetHeight;
        const hClosed = d.getBoundingClientRect().height;
        eq('折叠时箭头回到 0°', rot(), 0);
        eq('折叠后高度小于展开', hClosed < hOpen, true);
        eq('折叠后只剩标题', Math.round(hClosed), Math.round(sum.getBoundingClientRect().height));

        // 点 <summary> 必须真的切换 —— 这是整棵树的交互入口
        d.open = false;
        void d.offsetHeight;
        sum.click();
        await Promise.resolve();
        eq('点击 summary 后展开', d.open, true);
        sum.click();
        await Promise.resolve();
        eq('再点一次折叠', d.open, false);
      } finally {
        d.open = wasOpen;
        previous?.focus({ preventScroll: true });
        kill.remove();
      }
    }
  }

  // ---------- 11. 组件目录（预览页导航） ----------
  {
    const toc = window.__cobaltToc;
    if (!toc) skip('组件目录');
    else {
      ok();
      const heads = document.querySelectorAll('main h2');
      eq('目录条目数等于章节数', toc.count, heads.length);
      eq('初始隐藏', toc.panel.hidden, true);

      toc.btn.click();
      await Promise.resolve();
      eq('点击后打开', toc.panel.hidden, false);
      eq('aria-expanded=true', toc.btn.getAttribute('aria-expanded'), 'true');
      eq('焦点在第一个条目', document.activeElement, toc.panel.querySelector('a'));

      document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true, cancelable: true }));
      await Promise.resolve();
      eq('Esc 关闭', toc.panel.hidden, true);
      eq('Esc 后焦点回到按钮', document.activeElement, toc.btn);

      // 点条目要真的滚到那一节，并且关掉面板
      toc.btn.click();
      await Promise.resolve();
      const links = [...toc.panel.querySelectorAll('a')];
      const target = links.find((a) => a.textContent.trim() === 'DataGrid') || links[3];
      const before = window.scrollY;
      target.click();
      await Promise.resolve();
      const y = window.scrollY;
      const sec = document.getElementById(target.getAttribute('href').slice(1));
      eq('点击条目后关闭面板', toc.panel.hidden, true);
      eq('点击条目后发生滚动', y !== before, true);
      const tb = document.querySelector('.titlebar');
      const tbBottom = tb ? tb.getBoundingClientRect().bottom : 0;
      eq('目标章节在标题栏下方', Math.abs(sec.getBoundingClientRect().top - tbBottom) < 3, true);
      const hit = document.elementFromPoint(
        sec.getBoundingClientRect().left + 8, sec.getBoundingClientRect().top + 6);
      eq('目标章节没有被标题栏遮住', !!(hit && hit.closest('h2') === sec), true);
      eq('点击条目后焦点回到按钮', document.activeElement, toc.btn);
      // 地址栏要跟着走 —— 否则当前章节不可分享、刷新回到顶部
      eq('点击后地址栏锚点更新', location.hash,
        '#' + target.getAttribute('href').slice(1));

      // 收尾：滚回顶部，避免影响后面的手动检查
      window.scrollTo(0, 0);
    }
  }

  // ---------- 13. 原生滑块：只在演示表单上测，不能重置使用者的表单 ----------
  {
    const form = document.querySelector('form#rangeDemo[data-cobalt-range-demo]');
    if (!form) skip('滑块演示表单');
    else {
      const { rollout, offsetMs, limit } = form.elements;
      const sliders = [rollout, offsetMs, limit];
      const readings = () => [...form.querySelectorAll('output')].map(o => o.value);
      const saved = sliders.map(el => el.value);
      const sync = el => el.dispatchEvent(new Event('input', { bubbles: true }));
      try {
        eq('三个带可见标签的原生滑块', sliders.every(el => el.type === 'range' && !!el.labels[0]?.textContent.trim()), true);
        eq('禁用滑块不参与提交', new FormData(form).has('limit'), false);
        form.reset();
        eq('初始读数', readings(), ['62', '-5']);
        rollout.stepUp();
        sync(rollout);
        eq('按步长递增，另一滑块不变', readings(), ['63', '-5']);
        offsetMs.stepDown();
        sync(offsetMs);
        eq('负值按自定义步长递减', readings(), ['63', '-10']);
        eq('表单提交当前值', Object.fromEntries(new FormData(form)), { rollout: '63', offsetMs: '-10' });
        rollout.value = '101';
        eq('上限钳制', rollout.valueAsNumber, 100);
        offsetMs.value = '-21';
        eq('下限钳制', offsetMs.valueAsNumber, -20);
        offsetMs.value = '9';
        eq('对齐步长', offsetMs.valueAsNumber, 10);
        form.querySelector('button[type="reset"]').click();
        eq('重置恢复表单值', sliders.map(el => el.value), ['62', '-5', '4']);
        eq('重置恢复读数', readings(), ['62', '-5']);
      } finally {
        sliders.forEach((el, i) => { el.value = saved[i]; if (!el.disabled) sync(el); });
      }
    }
  }

  // ---------- 14. 可交互评分：单选、键盘、悬停预览与清除 ----------
  {
    const group = document.getElementById('ratingDemo');
    if (!group) skip('评分交互');
    else {
      const stars = [...group.querySelectorAll(':scope > button.cb-rating-star')];
      const label = group.querySelector(':scope > .cb-rating-value');
      const original = Number(group.getAttribute('data-cb-rating'));
      const previous = document.activeElement;
      const changes = [];
      const onRating = event => changes.push(event.detail);
      const value = () => Number(group.getAttribute('data-cb-rating'));
      const filled = () => stars.map(star => star.classList.contains('cb-rating-star--on'));
      const checked = () => stars.map(star => star.getAttribute('aria-checked'));
      const tabs = () => stars.map(star => star.tabIndex);
      const key = (name, extra = {}) => stars.find(star => star === document.activeElement)
        ?.dispatchEvent(new KeyboardEvent('keydown', { key: name, bubbles: true, cancelable: true, ...extra }));
      group.addEventListener('cobalt:rating', onRating);
      try {
        eq('评分组是带名称的 radiogroup',
          [group.getAttribute('role'), !!group.getAttribute('aria-label')], ['radiogroup', true]);
        eq('评分星使用原生按钮和单选语义',
          stars.length === 5 && stars.every(star => star.matches('button[type="button"][role="radio"][aria-label]')), true);
        eq('初始评分与星形、单选状态、读数一致',
          [value(), filled(), checked(), label.textContent],
          [4, [true, true, true, true, false], ['false', 'false', 'false', 'true', 'false'], '4.0']);
        eq('评分组只有一个 Tab 入口', tabs(), [-1, -1, -1, 0, -1]);
        const readonly = group.closest('.cb-card')?.querySelector('.cb-rating--readonly');
        eq('只读组保持原生禁用按钮',
          !!readonly && !readonly.hasAttribute('data-cb-rating-ready') &&
          [...readonly.querySelectorAll('.cb-rating-star')].every(star => star.disabled), true);

        stars[1].click();
        eq('点击星选择对应评分',
          [value(), filled(), checked(), label.textContent, tabs()],
          [2, [true, true, false, false, false], ['false', 'true', 'false', 'false', 'false'], '2.0', [-1, 0, -1, -1, -1]]);
        eq('点击后派发完整评分事件', changes.at(-1), { value: 2, previousValue: 4, max: 5 });

        stars[1].focus();
        eq('ArrowRight 改分并把焦点移到新星',
          [key('ArrowRight'), value(), checked(), tabs(), document.activeElement],
          [false, 3, ['false', 'false', 'true', 'false', 'false'], [-1, -1, 0, -1, -1], stars[2]]);
        key('End');
        eq('End 到最高分', [value(), document.activeElement], [5, stars[4]]);
        key('Home');
        eq('Home 到最低分', [value(), document.activeElement], [1, stars[0]]);
        key('ArrowLeft');
        eq('向左从首项循环到末项', [value(), document.activeElement], [5, stars[4]]);
        eq('组合键不拦截、不改分',
          [key('ArrowRight', { ctrlKey: true }), key('ArrowLeft', { shiftKey: true }), value()],
          [true, true, 5]);
        eq('输入法组合期间不改分也不拦截', [key('ArrowLeft', { isComposing: true }), value()], [true, 5]);

        stars[1].dispatchEvent(new PointerEvent('pointermove', { bubbles: true, pointerType: 'mouse' }));
        eq('悬停只预览星形，不改单选状态与读数',
          [filled(), checked(), value(), label.textContent],
          [[true, true, false, false, false], ['false', 'false', 'false', 'false', 'true'], 5, '5.0']);
        group.dispatchEvent(new PointerEvent('pointerleave', { pointerType: 'mouse' }));
        eq('指针离开后恢复已选评分',
          [filled(), checked(), value()],
          [[true, true, true, true, true], ['false', 'false', 'false', 'false', 'true'], 5]);

        stars[2].click();
        eq('选中新星后 Tab 入口跟随', [value(), tabs()], [3, [-1, -1, 0, -1, -1]]);
        stars[2].click();
        eq('再次点击已选星清除评分',
          [value(), filled(), checked(), label.textContent, tabs(), document.activeElement],
          [0, [false, false, false, false, false], ['false', 'false', 'false', 'false', 'false'], '0.0', [0, -1, -1, -1, -1], stars[0]]);
        eq('清零事件保留先前值', changes.at(-1), { value: 0, previousValue: 3, max: 5 });

        stars[2].focus();
        stars[2].click();
        key('Delete');
        eq('Delete 清零后回到首项 Tab 入口',
          [value(), checked(), tabs(), document.activeElement],
          [0, ['false', 'false', 'false', 'false', 'false'], [0, -1, -1, -1, -1], stars[0]]);
        key('ArrowRight');
        eq('清零后方向键从首项继续', [value(), document.activeElement], [2, stars[1]]);

        const moveFocus = () => document.getElementById('openDlg').focus({ preventScroll: true });
        group.addEventListener('cobalt:rating', moveFocus);
        try {
          stars[1].focus();
          key('ArrowRight');
          eq('键盘改分后应用可在事件中接管焦点',
            [value(), document.activeElement], [3, document.getElementById('openDlg')]);
          stars[3].click();
          eq('点击改分后应用可在事件中接管焦点',
            [value(), document.activeElement], [4, document.getElementById('openDlg')]);
        } finally {
          group.removeEventListener('cobalt:rating', moveFocus);
        }
      } finally {
        group.removeEventListener('cobalt:rating', onRating);
        if (value() !== original) {
          if (original > 0) stars[original - 1].click();
          else if (value() > 0) { stars[0].click(); if (value() > 0) stars[0].click(); }
        }
        group.dispatchEvent(new PointerEvent('pointerleave', { pointerType: 'mouse' }));
        document.activeElement?.blur();
        previous?.focus({ preventScroll: true });
      }
    }
  }

  // ---------- 15. 可交互日历：月份切换、选日、事件和键盘导航 ----------
  {
    const calendar = document.getElementById('calendarDemo');
    if (!calendar) skip('日历交互');
    else {
      const head = calendar.querySelector(':scope > .cb-calendar-head');
      const grid = calendar.querySelector(':scope > .cb-calendar-grid');
      const title = head.querySelector('.cb-calendar-title');
      const prev = head.querySelector('[data-cb-calendar-nav="prev"]');
      const next = head.querySelector('[data-cb-calendar-nav="next"]');
      const original = calendar.getAttribute('data-cb-calendar');
      const previous = document.activeElement;
      const day = key => grid.querySelector(`[data-cb-date="${key}"]`);
      const days = () => [...grid.children];
      const selected = () => calendar.getAttribute('data-cb-calendar');
      const changes = [];
      const months = [];
      const onDate = event => changes.push(event.detail);
      const onMonth = event => months.push(event.detail);
      const keydown = (key, extra = {}) => document.activeElement.dispatchEvent(
        new KeyboardEvent('keydown', { key, bubbles: true, cancelable: true, ...extra }));
      const restore = () => {
        for (let i = 0; i < 24 && title.textContent.trim() !== '2026 年 12 月'; i++) prev.click();
        day(original)?.click();
        document.activeElement?.blur();
      };
      calendar.addEventListener('cobalt:datechange', onDate);
      calendar.addEventListener('cobalt:monthchange', onMonth);
      try {
        eq('日历是可交互分组且月份正确',
          [calendar.getAttribute('role'), !!calendar.getAttribute('aria-label'), title.textContent],
          ['group', true, '2026 年 12 月']);
        eq('日历初始生成 35 个带完整名称的日期格',
          [days().length, day('2026-11-30').getAttribute('aria-label'), day('2027-01-03').getAttribute('aria-label')],
          [35, '2026年11月30日', '2027年1月3日']);
        eq('初始选中、今天、跨月与禁用状态正确',
          [day('2026-12-13').getAttribute('aria-pressed'), day('2026-12-13').classList.contains('cb-calendar-day--selected'),
            day('2026-12-10').getAttribute('aria-current'), day('2026-11-30').classList.contains('cb-calendar-day--outside'),
            day('2026-12-21').disabled, day('2026-12-22').disabled],
          ['true', true, 'date', true, true, true]);
        eq('日历只有一个 Tab 入口且是选中日',
          days().filter(d => d.tabIndex === 0).map(d => d.dataset.cbDate), ['2026-12-13']);

        prev.click();
        eq('六周月份生成 42 个日期格', [title.textContent, days().length], ['2026 年 11 月', 42]);
        next.click();
        next.click();
        eq('下个月按钮切换月份并保留选中值',
          [title.textContent, selected(), days().filter(d => d.tabIndex === 0).map(d => d.dataset.cbDate)],
          ['2027 年 1 月', '2026-12-13', ['2027-01-01']]);
        eq('切换月份派发 monthchange', months.at(-1), { year: 2027, month: 1 });
        prev.click();
        eq('上个月按钮恢复月份和选中日',
          [title.textContent, day('2026-12-13').getAttribute('aria-pressed')], ['2026 年 12 月', 'true']);

        day('2026-12-15').click();
        eq('点击日期更新选中状态和读数',
          [selected(), day('2026-12-15').getAttribute('aria-pressed'), day('2026-12-13').getAttribute('aria-pressed'),
            days().filter(d => d.tabIndex === 0).map(d => d.dataset.cbDate)],
          ['2026-12-15', 'true', 'false', ['2026-12-15']]);
        eq('点击日期派发 datechange', changes.at(-1), { value: '2026-12-15', previousValue: '2026-12-13' });
        const before = changes.length;
        day('2026-12-15').click();
        eq('再次点击已选日期不重复派发', changes.length, before);
        day('2026-12-21').click();
        eq('禁用日期不改变选中值', selected(), '2026-12-15');

        day('2027-01-02').click();
        eq('点击相邻月份日期会切换视图并选中',
          [title.textContent, selected(), day('2027-01-02').getAttribute('aria-pressed'),
            day('2027-01-02').classList.contains('cb-calendar-day--outside')],
          ['2027 年 1 月', '2027-01-02', 'true', false]);
        eq('跨月选日先派发 monthchange 再派发 datechange',
          [months.at(-1), changes.at(-1)],
          [{ year: 2027, month: 1 }, { value: '2027-01-02', previousValue: '2026-12-15' }]);

        restore();
        eq('恢复初始日历状态', [title.textContent, selected()], ['2026 年 12 月', '2026-12-13']);
        day('2026-12-13').focus();
        eq('方向键只移动焦点，Tab 停靠点跟随焦点',
          [keydown('ArrowRight'), document.activeElement.dataset.cbDate, selected(),
            days().filter(d => d.tabIndex === 0).map(d => d.dataset.cbDate)],
          [false, '2026-12-14', '2026-12-13', ['2026-12-14']]);
        keydown('ArrowLeft');
        eq('ArrowLeft 回到前一天', document.activeElement.dataset.cbDate, '2026-12-13');
        keydown('ArrowUp');
        eq('ArrowUp 跳到上周', document.activeElement.dataset.cbDate, '2026-12-06');
        keydown('ArrowDown');
        eq('ArrowDown 回到下周', document.activeElement.dataset.cbDate, '2026-12-13');
        keydown('Home');
        eq('Home 到本周一', document.activeElement.dataset.cbDate, '2026-12-07');
        keydown('End');
        eq('End 到本周日', document.activeElement.dataset.cbDate, '2026-12-13');
        day('2026-12-20').focus();
        keydown('ArrowRight');
        eq('方向键跳过禁用日期', document.activeElement.dataset.cbDate, '2026-12-23');
        keydown('ArrowLeft');
        eq('反向同样跳过禁用日期', document.activeElement.dataset.cbDate, '2026-12-20');
        day('2026-12-24').focus();
        keydown('Home');
        const home = document.activeElement.dataset.cbDate;
        keydown('End');
        eq('Home / End 遇到禁用边界仍停留在本周',
          [home, document.activeElement.dataset.cbDate], ['2026-12-23', '2026-12-27']);
        day('2026-12-13').focus();
        keydown('PageDown');
        eq('PageDown 切到下个月同一天并保持选中值',
          [title.textContent, document.activeElement.dataset.cbDate, selected()],
          ['2027 年 1 月', '2027-01-13', '2026-12-13']);
        keydown('PageUp');
        eq('PageUp 回到上个月同一天',
          [title.textContent, document.activeElement.dataset.cbDate], ['2026 年 12 月', '2026-12-13']);
        keydown('PageDown', { shiftKey: true });
        eq('Shift+PageDown 切到明年同一天',
          [title.textContent, document.activeElement.dataset.cbDate], ['2027 年 12 月', '2027-12-13']);
        keydown('PageUp', { shiftKey: true });
        eq('Shift+PageUp 回到原月份', title.textContent, '2026 年 12 月');
        day('2026-12-31').focus();
        keydown('ArrowRight');
        eq('方向键跨月后同步标题与焦点',
          [title.textContent, document.activeElement.dataset.cbDate, selected()],
          ['2027 年 1 月', '2027-01-01', '2026-12-13']);
        day('2027-01-31').focus();
        keydown('PageDown');
        eq('PageDown 从月末进入下月时钳制到月末',
          [title.textContent, document.activeElement.dataset.cbDate], ['2027 年 2 月', '2027-02-28']);

        const probes = [];
        let probeScript = null;
        try {
          const disabledStart = calendar.cloneNode(true);
          const invalidStart = calendar.cloneNode(true);
          for (const probe of [disabledStart, invalidStart]) {
            probe.removeAttribute('id');
            probe.removeAttribute('data-cb-calendar-ready');
            probe.hidden = true;
            calendar.parentElement.append(probe);
            probes.push(probe);
          }
          disabledStart.setAttribute('data-cb-calendar', '2026-12-21');
          invalidStart.setAttribute('data-cb-calendar', '2026-02-30');
          await new Promise((resolve, reject) => {
            probeScript = document.createElement('script');
            probeScript.src = new URL('examples/calendar.js', location.href).href;
            probeScript.onload = resolve;
            probeScript.onerror = reject;
            document.head.appendChild(probeScript);
          });
          const stamp = probe => [probe.dataset.cbCalendar, probe.querySelector('.cb-calendar-title').textContent,
            probe.querySelectorAll('.cb-calendar-day--selected').length,
            [...probe.querySelectorAll('.cb-calendar-day')].filter(d => d.tabIndex === 0).map(d => d.dataset.cbDate)];
          eq('被禁用的初始选中日按未选择初始化', stamp(disabledStart), ['', '2026 年 12 月', 0, ['2026-12-10']]);
          eq('非法初始选中日期按未选择初始化', stamp(invalidStart), ['', '2026 年 12 月', 0, ['2026-12-10']]);
        } finally {
          probes.forEach(probe => probe.remove());
          probeScript?.remove();
        }
      } finally {
        calendar.removeEventListener('cobalt:datechange', onDate);
        calendar.removeEventListener('cobalt:monthchange', onMonth);
        restore();
        previous?.focus({ preventScroll: true });
      }
    }
  }

  // ---------- 16. 可调整窗格分隔条 ----------
  {
    const splitter = document.getElementById('splitterDemo');
    if (!splitter) skip('分隔条');
    else {
      const start = document.getElementById('splitterStartPane');
      const width = () => Math.round(start.getBoundingClientRect().width);
      const events = [];
      const record = event => events.push(event.detail);
      const press = (key, extra = {}) => splitter.dispatchEvent(
        new KeyboardEvent('keydown', { key, bubbles: true, cancelable: true, ...extra }));
      const pointer = (type, x, target = splitter) => target.dispatchEvent(new PointerEvent(type, {
        bubbles: true, cancelable: true, pointerId: 1, pointerType: 'mouse', button: 0,
        buttons: type === 'pointerup' ? 0 : 1, clientX: x,
      }));
      const reset = () => splitter.dispatchEvent(
        new MouseEvent('dblclick', { bubbles: true, cancelable: true }));
      const previous = document.activeElement;
      const originalUserSelect = document.body.style.userSelect;
      splitter.addEventListener('cobalt:resize', record);
      try {
        eq('分隔条是可聚焦的垂直 separator',
          [splitter.getAttribute('role'), splitter.getAttribute('aria-orientation'), splitter.tabIndex],
          ['separator', 'vertical', 0]);
        eq('分隔条暴露范围与初始宽度',
          [Number(splitter.getAttribute('aria-valuemin')), Number(splitter.getAttribute('aria-valuemax')),
            Number(splitter.getAttribute('aria-valuenow')), width()],
          [240, 480, 320, 320]);
        eq('脚本接管起始窗格的尺寸约束',
          [start.style.minWidth, start.style.maxWidth, start.style.boxSizing], ['0px', 'none', 'border-box']);
        splitter.focus();
        eq('ArrowRight 增加 8px',
          [press('ArrowRight'), width(), Number(splitter.getAttribute('aria-valuenow'))], [false, 328, 328]);
        eq('键盘调整派发一次 resize',
          events.at(-1), { width: 328, previousWidth: 320, min: 240, max: 480 });
        eq('Shift+ArrowRight 增加 32px', [press('ArrowRight', { shiftKey: true }), width()], [false, 360]);
        eq('Shift+ArrowLeft 减少 32px', [press('ArrowLeft', { shiftKey: true }), width()], [false, 328]);
        eq('ArrowLeft 减少 8px', [press('ArrowLeft'), width()], [false, 320]);
        eq('未处理的键不被拦截', press('ArrowUp'), true);
        for (let i = 0; i < 6; i++) press('ArrowRight', { shiftKey: true });
        eq('键盘调整不超过最大值', width(), 480);
        for (let i = 0; i < 8; i++) press('ArrowLeft', { shiftKey: true });
        eq('键盘调整不低于最小值', width(), 240);
        reset();
        eq('双击回到默认宽度', [width(), Number(splitter.getAttribute('aria-valuenow'))], [320, 320]);
        eq('重置也派发 resize',
          events.at(-1), { width: 320, previousWidth: 240, min: 240, max: 480 });
        const before = events.length;
        const x = splitter.getBoundingClientRect().left + 0.5;
        document.body.style.userSelect = 'text';
        pointer('pointerdown', x);
        eq('按住分隔条进入拖动状态并禁用文本选择',
          [splitter.classList.contains('cb-splitter--active'), document.body.style.userSelect], [true, 'none']);
        pointer('pointerup', x, window);
        eq('未移动的拖动结束后恢复状态且不派发',
          [splitter.classList.contains('cb-splitter--active'), events.length, document.body.style.userSelect],
          [false, before, 'text']);
        pointer('pointerdown', x);
        pointer('pointermove', x + 40, window);
        eq('拖动期间只更新宽度，不提前派发事件', [width(), events.length], [360, before]);
        pointer('pointerup', x + 40, window);
        eq('指针拖动在松开时派发一次 resize',
          [width(), events.at(-1)], [360, { width: 360, previousWidth: 320, min: 240, max: 480 }]);
        const cancelBefore = events.length;
        const cancelX = splitter.getBoundingClientRect().left + 0.5;
        pointer('pointerdown', cancelX);
        pointer('pointermove', cancelX + 40, window);
        pointer('pointercancel', cancelX + 40, window);
        eq('取消拖动恢复原宽度、选择样式且不提交',
          [width(), splitter.classList.contains('cb-splitter--active'), document.body.style.userSelect, events.length],
          [360, false, 'text', cancelBefore]);
        const lostBefore = events.length;
        const lostX = splitter.getBoundingClientRect().left + 0.5;
        pointer('pointerdown', lostX);
        pointer('pointermove', lostX + 40, window);
        splitter.dispatchEvent(new PointerEvent('lostpointercapture', {
          bubbles: true, cancelable: true, pointerId: 1,
        }));
        eq('失去指针捕获时回滚且不提交',
          [width(), splitter.classList.contains('cb-splitter--active'), document.body.style.userSelect, events.length],
          [360, false, 'text', lostBefore]);

        const probeRoot = document.createElement('div');
        probeRoot.style.cssText = 'position:absolute;left:-10000px;top:0';
        document.body.appendChild(probeRoot);
        let probeScript = null;
        try {
          const add = html => {
            const wrapper = document.createElement('div');
            wrapper.innerHTML = html;
            probeRoot.appendChild(wrapper);
            return wrapper;
          };
          const multi = add(
            '<div style="display:flex;width:900px;height:20px">' +
            '<div style="flex:0 0 300px"></div>' +
            '<div class="cb-splitter" data-cb-splitter="300" aria-label="左分隔条"></div>' +
            '<div style="flex:1;min-width:0"></div>' +
            '<div class="cb-splitter" data-cb-splitter="300" aria-label="右分隔条"></div>' +
            '<div style="flex:0 0 300px"></div></div>');
          const fixed = add(
            '<div style="display:flex;width:800px;height:20px">' +
            '<div style="flex:0 0 320px"></div>' +
            '<div class="cb-splitter" data-cb-splitter="320" aria-label="固定右栏分隔条"></div>' +
            '<div style="flex:0 0 280px"></div></div>');
          const wide = add(
            '<div style="display:flex;width:1000px;height:20px">' +
            '<div style="flex:0 0 640px"></div>' +
            '<div class="cb-splitter" data-cb-splitter="50%" aria-label="百分比默认值"></div>' +
            '<div style="flex:1;min-width:0"></div></div>');
          const constrained = add(
            '<div style="display:flex;width:800px;height:20px">' +
            '<div style="flex:0 0 320px;min-width:280px"></div>' +
            '<div class="cb-splitter" data-cb-splitter="320" aria-label="受约束左窗格"></div>' +
            '<div style="flex:1;min-width:0"></div></div>');
          const bounded = add(
            '<div style="display:flex;width:800px;height:20px">' +
            '<div style="flex:0 0 300px"></div>' +
            '<div class="cb-splitter" data-cb-splitter="300px" data-cb-splitter-min="200px" ' +
            'data-cb-splitter-max="700px" aria-label="自定义范围"></div>' +
            '<div style="flex:1;min-width:0"></div></div>');
          const rtl = add(
            '<div dir="rtl" style="display:flex;width:800px;height:20px">' +
            '<div style="flex:0 0 320px"></div>' +
            '<div class="cb-splitter" data-cb-splitter="320" aria-label="RTL 分隔条"></div>' +
            '<div style="flex:1;min-width:0"></div></div>');
          const hidden = add(
            '<div style="display:flex;width:800px;height:20px">' +
            '<div style="flex:0 0 300px;display:none"></div>' +
            '<div class="cb-splitter" data-cb-splitter aria-label="隐藏窗格"></div>' +
            '<div style="flex:1;min-width:0"></div></div>');
          await new Promise((resolve, reject) => {
            probeScript = document.createElement('script');
            probeScript.src = new URL('examples/splitter.js', location.href).href;
            probeScript.onload = resolve;
            probeScript.onerror = reject;
            document.head.appendChild(probeScript);
          });
          const splitters = root => [...root.querySelectorAll('.cb-splitter')];
          eq('同一容器有多个分隔条时不增强任何一方',
            splitters(multi).map(el => [el.getAttribute('role'), el.tabIndex]),
            [[null, -1], [null, -1]]);
          eq('右窗格不是可伸缩项时保持静态',
            [fixed.querySelector('.cb-splitter').getAttribute('role'), fixed.querySelector('.cb-splitter').tabIndex],
            [null, -1]);
          eq('非数字 data 值保留当前宽度并扩大范围',
            (() => {
              const s = wide.querySelector('.cb-splitter');
              return [s.getAttribute('aria-valuenow'), s.getAttribute('aria-valuemax'),
                Math.round(wide.firstElementChild.firstElementChild.getBoundingClientRect().width)];
            })(),
            ['640', '640', 640]);
          eq('隐藏窗格保留作者宽度',
            [hidden.querySelector('.cb-splitter').getAttribute('aria-valuenow'),
              hidden.firstElementChild.firstElementChild.style.flexBasis],
            ['300', '300px']);
          const constrainedSplitter = constrained.querySelector('.cb-splitter');
          for (let i = 0; i < 12; i++) constrainedSplitter.dispatchEvent(
            new KeyboardEvent('keydown', { key: 'ArrowLeft', bubbles: true, cancelable: true }));
          eq('起始窗格作者的 min-width 不会让 aria 与实宽脱节',
            [Math.round(constrained.firstElementChild.firstElementChild.getBoundingClientRect().width),
              constrainedSplitter.getAttribute('aria-valuenow')],
            [240, '240']);
          const boundedSplitter = bounded.querySelector('.cb-splitter');
          for (let i = 0; i < 4; i++) boundedSplitter.dispatchEvent(
            new KeyboardEvent('keydown', { key: 'ArrowLeft', shiftKey: true, bubbles: true, cancelable: true }));
          eq('data 的 min/max 覆盖默认范围',
            [boundedSplitter.getAttribute('aria-valuemin'), boundedSplitter.getAttribute('aria-valuemax'),
              Math.round(bounded.firstElementChild.firstElementChild.getBoundingClientRect().width),
              boundedSplitter.getAttribute('aria-valuenow')],
            ['200', '700', 200, '200']);
          const rtlSplitter = rtl.querySelector('.cb-splitter');
          rtlSplitter.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true, cancelable: true }));
          eq('RTL 下向右键缩小起始窗格',
            [Math.round(rtl.firstElementChild.firstElementChild.getBoundingClientRect().width),
              rtlSplitter.getAttribute('aria-valuenow')],
            [312, '312']);
          rtl.firstElementChild.setAttribute('dir', 'ltr');
          rtlSplitter.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true, cancelable: true }));
          eq('运行期切换 dir 后方向键重新映射',
            [Math.round(rtl.firstElementChild.firstElementChild.getBoundingClientRect().width),
              rtlSplitter.getAttribute('aria-valuenow')],
            [320, '320']);
        } finally {
          probeRoot.remove();
          probeScript?.remove();
        }
      } finally {
        splitter.removeEventListener('cobalt:resize', record);
        reset();
        document.body.style.userSelect = originalUserSelect;
        document.activeElement?.blur();
        previous?.focus({ preventScroll: true });
      }
    }
  }

  const skipNote = skips.length ? `\n（跳过 ${skips.length} 项：页面里没有 ${skips.join('、')}）` : '';
  const summary = (fails.length
    ? `FAIL ${fails.length} / ${n}\n` + fails.join('\n')
    : `PASS ${n}`) + skipNote;
  window.__cobaltBehavior = { pass: n - fails.length, total: n, fails, skips, summary };
  console.log(summary);
  return summary;
})().catch((err) => {
  // 兜底：某节抛异常时，至少要让调用方拿到结果，而不是一直等一个永远不来的 Promise。
  const msg = `审计中断：${err && err.message ? err.message : err}`;
  window.__cobaltBehavior = { pass: 0, total: 0, fails: [msg], skips: [], summary: msg };
  console.log(msg);
  return msg;
});
