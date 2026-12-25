/* Cobalt · 渲染审计
 *
 * 用法：在浏览器里打开 preview.html，执行本文件。
 * 输出：一行 PASS/FAIL 摘要 + 失败详情。
 *
 * 为什么需要它：
 *   仓库里所有检查都是「读源码」——能证明类名存在、token 引用有效、对比度算得对，
 *   但证明不了**浏览器里真的长这样**。这个脚本读的是 getComputedStyle，
 *   也就是浏览器实际渲染出来的值。
 *
 * 踩过的坑（写在这里免得再犯）：
 *   切主题/密度之后必须等过渡结束再读。.cb-btn 有
 *   `transition: background-color`，立刻读会拿到中间色，算出假的低对比度（3.33）。
 *   等 250ms 再读就是正确的 11.67。
 */
(async function () {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const root = document.documentElement;
  const fails = [];
  const skips = [];
  // 页面里没有这个组件 → 跳过，不算失败。
  // 这样同一个脚本可以拿去测任何用了 Cobalt 的页面，而不只是 preview.html。
  const skip = (name) => { skips.push(name); };
  let n = 0;
  window.__auditStage = "start";
  window.__auditStart = Date.now();

  // 测量期间禁用所有过渡。
  // 起因：切主题后读 computed style，读到的是过渡中的中间色，
  // 暗色按钮算出来 3.33 而不是 11.67 —— 看起来像严重 bug，实际是时序。
  // 后台标签页里 CSS 过渡会被节流，等多久都不保险；直接关掉最可靠。
  const killAnim = document.createElement('style');
  killAnim.textContent = '*, *::before, *::after { transition: none !important; animation: none !important; }';
  document.head.appendChild(killAnim);

  // Cobalt 的文字和表面常用半透明黑/白。不能把 rgba(0,0,0,.45) 当纯黑，
  // 也不能把透明背景当黑底。按祖先顺序合成纯色背景，不采样图片和滤镜。
  const rgba = (css) => css.match(/[\d.]+/g).map(Number);
  const overColor = ([r, g, b, a = 1], bg) =>
    [r, g, b].map((channel, i) => channel * a + bg[i] * (1 - a));
  const surface = (el) => {
    if (!el) return [255, 255, 255];
    const color = rgba(getComputedStyle(el).backgroundColor);
    return color.length === 3 ? color : overColor(color, surface(el.parentElement));
  };
  const lum = (rgb) => {
    const v = rgb.map((x) => {
      x /= 255;
      return x <= 0.04045 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
  };
  const ratio = (a, b) => {
    const l1 = lum(a), l2 = lum(b);
    const hi = Math.max(l1, l2), lo = Math.min(l1, l2);
    return (hi + 0.05) / (lo + 0.05);
  };
  const cs = (sel, prop) => {
    const el = document.querySelector(sel);
    return el ? getComputedStyle(el)[prop] : null;
  };
  const px = (v) => parseFloat(String(v).replace('px', ''));

  const check = (name, actual, want) => {
    n++;
    if (actual === want) return;
    fails.push(`${name}: 实际 ${actual}，期望 ${want}`);
  };
  const checkNum = (name, actual, want, tol = 0.6) => {
    n++;
    if (actual !== null && Math.abs(actual - want) <= tol) return;
    fails.push(`${name}: 实际 ${actual}，期望 ${want}±${tol}`);
  };
  const checkTrue = (name, cond, detail = '') => {
    n++;
    if (cond) return;
    fails.push(`${name}${detail ? ' — ' + detail : ''}`);
  };

  window.__auditStage = "1";
  // ---------- 1. 密度：控制尺寸必须三档递增 ----------
  const rangeSel = 'input.cb-slider[type="range"]:enabled, .cb-slider input[type="range"]:enabled';
  const SEL = ['.cb-btn', '.cb-btn--sm', '.cb-btn--lg', '.cb-textbox',
               '.cb-calendar-day', '.cb-page-btn', '.cb-segmented button', rangeSel];
  const H = {};
  for (const d of ['compact', 'default', 'spacious']) {
    root.dataset.density = d;
    void root.offsetHeight;;
    H[d] = SEL.map((s) => {
      const e = document.querySelector(s);
      return e ? px(getComputedStyle(e).height) : NaN;
    });
  }
  root.dataset.density = 'default';
  void root.offsetHeight;;
  let densityChecked = 0;
  SEL.forEach((s, i) => {
    // 页面里没有这个组件就跳过 —— 否则 NaN 比较恒为 false，报一堆假失败
    if (Number.isNaN(H.default[i])) { skip(`${s}（页面里没有）`); return; }
    densityChecked++;
    checkTrue(`密度递增 ${s}`,
      H.compact[i] < H.default[i] && H.default[i] < H.spacious[i],
      `${H.compact[i]}/${H.default[i]}/${H.spacious[i]}`);
  });
  if (!densityChecked) skip('密度递增（页面上没有任何会随密度变化的控件）');

  window.__auditStage = "2";
  // ---------- 2. 对比度：用浏览器实际渲染色 ----------
  for (const theme of ['light', 'dark']) {
    root.dataset.theme = theme;
    void root.offsetHeight;;
    const pairs = [
      ['正文/页面', document.body, 4.5],
      ['强调按钮', document.querySelector('.cb-btn--accent'), 4.5],
      ['危险按钮', document.querySelector('.cb-btn--danger'), 4.5],
      ['跨月日期', document.querySelector('.cb-calendar-day--outside:enabled'), 4.5],
      ['分页省略号', document.querySelector('.cb-pagination-ellipsis'), 4.5],
      ['面包屑分隔符', document.querySelector('.cb-breadcrumb-sep'), 4.5],
    ];
    for (const [label, el, need] of pairs) {
      if (!el) { skip(`[${theme}] ${label}（页面里没有）`); continue; }
      const s = getComputedStyle(el);
      n++;
      const bg = surface(el);
      const r = ratio(overColor(rgba(s.color), bg), bg);
      if (!(r >= need)) fails.push(`[${theme}] ${label} 对比度 ${r.toFixed(2)} < ${need}`);
    }
  }
  root.dataset.theme = 'light';
  void root.offsetHeight;;

  window.__auditStage = "3";
  // ---------- 3. 布局：不许溢出视口 ----------
  const vw = document.documentElement.clientWidth;
  const over = [];
  document.querySelectorAll('*').forEach((el) => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    if (r.right > vw + 1 || r.left < -1) {
      over.push((el.className || el.tagName).toString().slice(0, 24));
    }
  });
  checkTrue('布局无溢出', over.length === 0, over.slice(0, 5).join(', '));

  window.__auditStage = "4";
  // ---------- 4. 组件静态属性 ----------
  // 每条都先看页面里有没有。缺了就跳过 —— 「没装」和「装错了」是两件事。
  const STATIC_CHECKS = [
    ['日历宽度', '.cb-calendar', 'width', '296px'],
    ['拖放区边框', '.cb-dropzone', 'borderTopStyle', 'dashed'],
    ['面包屑当前项字重', '.cb-breadcrumb-item--current', 'fontWeight', '600'],
    ['面包屑普通项字重', '.cb-breadcrumb-item', 'fontWeight', '400'],
    ['分段控件圆角', '.cb-segmented', 'borderRadius', '4px'],
  ];
  for (const [label, sel, prop, want] of STATIC_CHECKS) {
    const el = document.querySelector(sel);
    if (!el) { skip(`${label}（页面里没有）`); continue; }
    check(label, getComputedStyle(el)[prop], want);
  }

  // 分段控件变体：sm 更矮、block 满宽、icons 方形
  if (document.querySelector('.cb-segmented button') && document.querySelector('.cb-segmented--sm button')) {
    const segH = px(cs('.cb-segmented button', 'height'));
    const segSmH = px(cs('.cb-segmented--sm button', 'height'));
    checkTrue('分段控件 sm 更矮', segSmH < segH, `${segSmH} vs ${segH}`);
  } else {
    skip('分段控件 sm 变体（页面里没有）');
  }

  const blockW = document.querySelector('.cb-segmented--block');
  if (blockW) {
    n++;
    const parentW = blockW.parentElement.getBoundingClientRect().width;
    const ownW = blockW.getBoundingClientRect().width;
    // 注意：不能跟父容器的 border-box 直接比 —— 父容器有 padding 和边框，
    // width:100% 填的是内容区。用「占父容器 80% 以上」判断是否真的撑开了。
    if (ownW < parentW * 0.8) {
      fails.push(`分段控件 block 没撑开: ${ownW} / 父 ${parentW}`);
    }
  }

  const iconBtn = document.querySelector('.cb-segmented--icons button');
  if (iconBtn) {
    n++;
    const r = iconBtn.getBoundingClientRect();
    if (Math.abs(r.width - r.height) > 2) {
      fails.push(`分段控件 icons 非方形: ${r.width}×${r.height}`);
    }
  } else {
    skip('分段控件 icons 变体（页面里没有）');
  }

  // 输入框错误态：底边应当是错误色。
  // 注意不要断言宽度：1px 边框在 125% 显示缩放下会被浏览器对齐成 0.8 CSS px
  // （1 设备像素），高度不受影响但边框会。绝对像素断言跨 DPR 不可靠。
  const errBox = document.querySelector('.cb-textbox--error');
  if (errBox) {
    n++;
    const eb = getComputedStyle(errBox).borderBottomColor;
    const crit = getComputedStyle(root).getPropertyValue('--system-critical').trim();
    // 两边格式不同：computed 给 rgb()，变量给 #hex。统一成无空格的 rgb 再比。
    const toRgb = (s) => {
      s = String(s).trim();
      const m = s.match(/^#([0-9a-f]{6})$/i);
      if (m) {
        const h = m[1];
        s = `rgb(${parseInt(h.slice(0, 2), 16)},${parseInt(h.slice(2, 4), 16)},${parseInt(h.slice(4, 6), 16)})`;
      }
      return s.replace(/\s/g, '').toLowerCase();
    };
    if (toRgb(eb) !== toRgb(crit)) {
      fails.push(`错误输入框底边颜色 ${eb}，期望 ${crit}`);
    }
  } else {
    skip('错误态输入框（页面里没有）');
  }

  // “当前”不等于“已选择”，两种合法用法都保留非颜色指示。
  for (const cls of ['.cb-list-item', '.cb-tree-item']) {
    const item = document.querySelector(`${cls}[aria-current="true"], ${cls}[aria-selected="true"]`);
    if (!item) { skip(`${cls} 当前项或选中项（页面里没有）`); continue; }
    const mark = getComputedStyle(item, '::before');
    checkTrue(`${cls} 左侧指示条`, mark.content !== 'none' && px(mark.width) === 3 && px(mark.height) === 16);
  }

  // ---------- 恢复默认 ----------
  root.removeAttribute('data-theme');
  root.dataset.density = 'default';

  window.__auditStage = "5";
  // ---------- 5. 焦点必须可见 ----------
  // 前提：document 必须有焦点。浏览器窗口失焦时 :focus 样式根本不生效，
  // 测出来「聚焦前后一模一样」是假失败 —— 第 16 轮踩过一次。
  const canTestFocus = document.hasFocus();
  // 「有没有焦点样式」不能靠读源码相信注释 —— 第 16 轮发现 searchbox/taginput
  // 的注释声称有 focus-within 规则，实际没有，键盘用户完全看不到焦点。
  // 这里真的聚焦一次，比较焦点前后的渲染差异。
  {
    const sig = (el) => {
      if (!el) return 'null';
      const s = getComputedStyle(el);
      return [s.borderBottomColor, s.borderTopColor, s.boxShadow, s.backgroundColor,
              s.outlineStyle].join('|');
    };
    // [要聚焦的元素, 样式应该发生变化的元素]
    const pairs = [
      // 注意用 :not([disabled])：禁用控件本来就不能聚焦，测它只会得到假失败
      ['.cb-textbox:not([disabled])', '.cb-textbox:not([disabled])', '文本框'],
      ['.cb-searchbox input', '.cb-searchbox', '搜索框'],
      ['.cb-taginput input', '.cb-taginput', '标签输入框'],
      [rangeSel, rangeSel, '原生滑块'],
      ['.cb-btn:not([disabled])', '.cb-btn:not([disabled])', '按钮'],
      ['.cb-page-btn:not([disabled])', '.cb-page-btn:not([disabled])', '分页按钮'],
      ['.cb-calendar-day:not([disabled])', '.cb-calendar-day:not([disabled])', '日历格'],
      ['#segKbd [role="tab"]', '#segKbd [role="tab"]', '分段控件'],
    ];
    if (!canTestFocus) {
      // 这是环境问题，不是代码问题：窗口没有焦点时 :focus 样式根本不生效。
      // 记成「跳过」而不是失败，否则每一次冷启动都会报一堆假红。
      skips.push('焦点可见性（浏览器窗口未聚焦，点击页面后重跑）');
    } else for (const [focusSel, styleSel, label] of pairs) {
      const f = document.querySelector(focusSel);
      const s = document.querySelector(styleSel);
      if (!f || !s) { skip(`${label}（页面里没有）`); continue; }
      // 焦点目标不一定是选中的那个元素：
      // 「一个 .cb-textbox 容器包着内部 <input>」是合法写法（带前置图标/单位时很常见），
      // 这时容器自己不可聚焦，直接 focus() 是空操作，样式当然不变。
      // 找它内部第一个可聚焦元素，样式仍然比对 styleSel 那个元素。
      const ft = f.matches('input,textarea,select,button,a[href],[tabindex]')
        ? f
        : (f.querySelector('input,textarea,select,button,a[href],[tabindex]') || f);
      ft.blur();
      const before = sig(s);
      ft.focus();
      // 强制一次样式刷新
      void s.offsetHeight;
      const after = sig(s);
      ft.blur();
      void s.offsetHeight;
      checkTrue(`${label} 聚焦时外观有变化`, before !== after,
        `聚焦前后样式完全相同（${before.slice(0, 40)}）`);
    }
  }

  // ---------- 页面骨架：页头所在的容器间距必须和库一致 ----------
  // 第 78 轮实测发现：dashboard 的 .content 用 --space-5（20px），
  // 另外两页的 cb-page 是 --space-6（24px）—— 肉眼几乎看不出来，
  // 只有 getComputedStyle 才能测出来。
  {
    const headEl = document.querySelector('.cb-page-head');
    if (!headEl) {
      skip('页面骨架（没有 .cb-page-head）');
    } else {
      const parent = headEl.parentElement;
      const gapPx = px(getComputedStyle(parent).gap);
      const wantPx = px(getComputedStyle(document.documentElement)
        .getPropertyValue('--space-6'));
      checkNum('页头容器 gap 与 --space-6 一致', gapPx, wantPx, 0.5);

      const headH1 = headEl.querySelector('h1');
      if (headH1) {
        checkTrue('页头 h1 用 cb-page-title', headH1.classList.contains('cb-page-title'));
      } else {
        n++;
        fails.push('页头里没有 h1');
      }
    }
  }

  const summary = fails.length
    ? `FAIL ${fails.length} / ${n}\n` + fails.join('\n')
      + (skips.length ? `\n（跳过：${skips.join('、')}）` : '')
    : `PASS ${n}` + (skips.length ? `\n（跳过：${skips.join('、')}）` : '');
  window.__auditStage = "done";
  if (killAnim.parentNode) killAnim.parentNode.removeChild(killAnim);

  // 挂到 window 上，方便自动化读取（人工看控制台就够了）
  window.__cobaltAudit = { pass: n - fails.length, total: n, fails, skips, summary };
  console.log(summary);
  return summary;
})().catch((err) => {
  // 兜底：某节抛异常时也要留下结果，而不是让调用方永远等一个不来的 Promise
  const msg = `审计中断：${err && err.message ? err.message : err}`;
  window.__cobaltAudit = { pass: 0, total: 0, fails: [msg], skips: [], summary: msg };
  console.log(msg);
  return msg;
});
