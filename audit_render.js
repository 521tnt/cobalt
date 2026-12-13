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
  let n = 0;

  const lum = (c) => {
    const v = (c.match(/[\d.]+/g) || ['0', '0', '0']).slice(0, 3)
      .map(Number)
      .map((x) => {
        x /= 255;
        return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4);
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

  // ---------- 1. 密度：控制尺寸必须三档递增 ----------
  const SEL = ['.cb-btn', '.cb-btn--sm', '.cb-btn--lg', '.cb-textbox',
               '.cb-calendar-day', '.cb-page-btn', '.cb-segmented button'];
  const H = {};
  for (const d of ['compact', 'default', 'spacious']) {
    root.dataset.density = d;
    await sleep(80);
    H[d] = SEL.map((s) => {
      const e = document.querySelector(s);
      return e ? px(getComputedStyle(e).height) : NaN;
    });
  }
  root.dataset.density = 'default';
  await sleep(80);
  SEL.forEach((s, i) => {
    checkTrue(`密度递增 ${s}`,
      H.compact[i] < H.default[i] && H.default[i] < H.spacious[i],
      `${H.compact[i]}/${H.default[i]}/${H.spacious[i]}`);
  });

  // ---------- 2. 对比度：用浏览器实际渲染色 ----------
  for (const theme of ['light', 'dark']) {
    root.dataset.theme = theme;
    await sleep(280);
    const pairs = [
      ['正文/页面', document.body, 4.5],
      ['强调按钮', document.querySelector('.cb-btn--accent'), 4.5],
      ['危险按钮', document.querySelector('.cb-btn--danger'), 4.5],
    ];
    for (const [label, el, need] of pairs) {
      if (!el) { fails.push(`${label} 元素不存在`); n++; continue; }
      const s = getComputedStyle(el);
      n++;
      const r = ratio(s.color, s.backgroundColor);
      if (r < need) fails.push(`[${theme}] ${label} 对比度 ${r.toFixed(2)} < ${need}`);
    }
  }
  root.dataset.theme = 'light';
  await sleep(280);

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

  // ---------- 4. 组件静态属性 ----------
  check('日历宽度', cs('.cb-calendar', 'width'), '296px');
  check('拖放区边框', cs('.cb-dropzone', 'borderTopStyle'), 'dashed');
  check('面包屑当前项字重', cs('.cb-breadcrumb-item--current', 'fontWeight'), '600');
  check('面包屑普通项字重', cs('.cb-breadcrumb-item', 'fontWeight'), '400');
  check('分段控件圆角', cs('.cb-segmented', 'borderRadius'), '4px');

  // 分段控件变体：sm 更矮、block 满宽、icons 方形
  const segH = px(cs('.cb-segmented button', 'height'));
  const segSmH = px(cs('.cb-segmented--sm button', 'height'));
  checkTrue('分段控件 sm 更矮', segSmH < segH, `${segSmH} vs ${segH}`);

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
  }

  // 输入框错误态：底边应当是错误色。
  // 注意不要断言宽度：1px 边框在 125% 显示缩放下会被浏览器对齐成 0.8 CSS px
  // （1 设备像素），高度不受影响但边框会。绝对像素断言跨 DPR 不可靠。
  n++;
  const errBox = document.querySelector('.cb-textbox--error');
  if (errBox) {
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
  }

  // 选中指示条：列表项选中时左边缘应有强调色胶囊
  n++;
  const selItem = document.querySelector('.cb-list-item[aria-selected="true"]');
  if (selItem) {
    const before = getComputedStyle(selItem, '::before');
    const w = px(before.width);
    if (!before.content || before.content === 'none' || !(w > 0)) {
      fails.push('列表项选中态没有左侧指示条');
    }
  }

  // ---------- 恢复默认 ----------
  root.removeAttribute('data-theme');
  root.dataset.density = 'default';

  const summary = fails.length
    ? `FAIL ${fails.length} / ${n}\n` + fails.join('\n')
    : `PASS ${n}`;
  // 挂到 window 上，方便自动化读取（人工看控制台就够了）
  window.__cobaltAudit = { pass: n - fails.length, total: n, fails, summary };
  console.log(summary);
  return summary;
})();
