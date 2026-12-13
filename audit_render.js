/* Cobalt · 渲染审计
 *
 * 用法：在浏览器里打开 preview.html，把本文件内容粘到控制台，或通过浏览器工具执行。
 * 输出：一行 PASS/FAIL 摘要 + 失败详情。
 *
 * 为什么需要它：
 *   仓库里所有检查都是「读源码」——能证明类名存在、token 引用有效、对比度算得对，
 *   但证明不了**浏览器里真的长这样**。这个脚本读的是 getComputedStyle，
 *   也就是浏览器实际渲染出来的值。
 *
 * 踩过的坑（写在这里免得再犯）：
 *   切主题/密度之后必须等过渡结束再读。.cb-btn 有
 *   `transition: background-color`，立刻读会拿到中间色，算出假的低对比度。
 */
(async function () {
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const root = document.documentElement;
  const fails = [];
  const pass = [];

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

  const expect = (name, actual, want) => {
    if (actual === want) pass.push(name);
    else fails.push(`${name}: 实际 ${actual}，期望 ${want}`);
  };

  // ---- 1. 密度：控件高度必须同步变化 ----
  const heights = {};
  for (const d of ['compact', 'default', 'spacious']) {
    root.dataset.density = d;
    await sleep(60);
    heights[d] = ['.cb-btn', '.cb-btn--sm', '.cb-btn--lg', '.cb-textbox',
                  '.cb-calendar-day'].map((s) => px(cs(s, 'height')));
  }
  root.dataset.density = 'default';
  await sleep(60);

  const keys = ['btn', 'btnSm', 'btnLg', 'textbox', 'calendarDay'];
  keys.forEach((k, i) => {
    const [c, d, s] = [heights.compact[i], heights.default[i], heights.spacious[i]];
    if (!(c < d && d < s)) {
      fails.push(`密度 ${k}: ${c}/${d}/${s} 不是递增的`);
    } else {
      pass.push(`密度 ${k}`);
    }
  });

  // ---- 2. 对比度：用浏览器实际渲染色算 ----
  for (const theme of ['light', 'dark']) {
    root.dataset.theme = theme;
    await sleep(250);   // 必须等过渡结束，否则读到中间色
    const body = getComputedStyle(document.body);
    const acc = getComputedStyle(document.querySelector('.cb-btn--accent'));
    const dng = getComputedStyle(document.querySelector('.cb-btn--danger'));
    const pairs = [
      ['正文/页面', body.color, body.backgroundColor, 4.5],
      ['强调按钮', acc.color, acc.backgroundColor, 4.5],
      ['危险按钮', dng.color, dng.backgroundColor, 4.5],
    ];
    for (const [label, fg, bg, need] of pairs) {
      const r = ratio(fg, bg);
      if (r < need) fails.push(`[${theme}] ${label} 对比度 ${r.toFixed(2)} < ${need}`);
      else pass.push(`[${theme}] ${label}`);
    }
  }

  // ---- 3. 布局：不许有元素溢出视口 ----
  const vw = document.documentElement.clientWidth;
  const over = [];
  document.querySelectorAll('*').forEach((el) => {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    if (r.right > vw + 1 || r.left < -1) {
      over.push((el.className || el.tagName).toString().slice(0, 24));
    }
  });
  if (over.length) fails.push(`溢出视口: ${over.slice(0, 5).join(', ')}`);
  else pass.push('布局无溢出');

  // ---- 4. 关键组件的静态属性 ----
  root.dataset.theme = 'light';
  await sleep(250);
  expect('日历宽度', cs('.cb-calendar', 'width'), '296px');
  expect('拖放区边框', cs('.cb-dropzone', 'borderTopStyle'), 'dashed');
  expect('面包屑当前项字重', cs('.cb-breadcrumb-item--current', 'fontWeight'), '600');
  expect('面包屑普通项字重', cs('.cb-breadcrumb-item', 'fontWeight'), '400');

  // 恢复默认
  root.removeAttribute('data-theme');
  root.dataset.density = 'default';

  const summary = fails.length
    ? `FAIL ${fails.length} / ${pass.length + fails.length}\n` + fails.join('\n')
    : `PASS ${pass.length}`;
  console.log(summary);
  return summary;
})();
