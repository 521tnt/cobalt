/**
 * Cobalt · 浏览器审计的自动化入口（零依赖）
 * ==========================================
 *
 * 为什么需要这个：
 *   自动运行渲染、行为审计；在仓库预览页另外模拟强制配色和增强对比度。
 *
 * 为什么不用 Playwright / Puppeteer：
 *   那会给这个坚持零依赖的库引入几百 MB 的开发依赖。
 *   Chrome 自带 DevTools Protocol，Node 22+ 自带 WebSocket 和 fetch ——
 *   这两样凑起来足够驱动浏览器，一行 npm 都不用装。
 *
 * 用法：
 *   node browser_audit.mjs                       # 自动找 Chrome，测仓库的 preview.html
 *   node browser_audit.mjs --url <地址>           # 测别的页面（跨域也行，审计是内联注入的）
 *   node browser_audit.mjs --chrome <路径>        # 指定浏览器
 *   node browser_audit.mjs --reduced-motion      # 强制模拟「减少动效」再跑一遍
 *   node browser_audit.mjs --keep                # 失败时截图，存到系统临时目录
 *
 * 退出码：0 = 全过（或本机没浏览器，跳过），1 = 启动、审计或配置回收失败。
 * 找不到浏览器不算失败 —— 本地没装很常见，CI 上装了就会真跑。
 */
import { spawn } from 'node:child_process';
import { createServer } from 'node:http';
import { readFile, mkdtemp, rm } from 'node:fs/promises';
import { existsSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, extname, resolve, dirname, basename } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(fileURLToPath(new URL('.', import.meta.url)));

/* ------------------------------------------------------------------ */
/* 找浏览器                                                            */
/* ------------------------------------------------------------------ */

const CANDIDATES = {
  win32: [
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
  ],
  darwin: [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
  ],
  linux: [
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/snap/bin/chromium',
  ],
};

function findChrome(explicit) {
  if (explicit) return existsSync(explicit) ? explicit : null;
  for (const p of CANDIDATES[process.platform] || []) {
    if (existsSync(p)) return p;
  }
  return null;
}

/* ------------------------------------------------------------------ */
/* 极简静态服务器（只为把仓库喂给浏览器）                                */
/* ------------------------------------------------------------------ */

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
};

function startServer() {
  return new Promise((ok, fail) => {
    const srv = createServer(async (req, res) => {
      try {
        const url = decodeURIComponent((req.url || '/').split('?')[0]);
        const file = resolve(ROOT, '.' + (url === '/' ? '/preview.html' : url));
        // 别把仓库外的东西喂出去
        if (!file.startsWith(ROOT)) { res.writeHead(403).end(); return; }
        const buf = await readFile(file);
        res.writeHead(200, {
          'content-type': MIME[extname(file)] || 'application/octet-stream',
          'cache-control': 'no-store',   // 审计必须看最新文件，不能吃缓存
        });
        res.end(buf);
      } catch {
        res.writeHead(404).end('not found');
      }
    });
    srv.once('error', fail);
    srv.listen(0, '127.0.0.1', () => ok(srv));
  });
}

/* ------------------------------------------------------------------ */
/* CDP 客户端（够用就好，不追求完整）                                    */
/* ------------------------------------------------------------------ */

function connect(url) {
  return new Promise((ok, fail) => {
    const ws = new WebSocket(url);
    let seq = 0;
    const waiters = new Map();
    ws.addEventListener('message', (ev) => {
      let msg;
      try { msg = JSON.parse(ev.data); } catch { return; }
      const w = waiters.get(msg.id);
      if (w) { waiters.delete(msg.id); w(msg); }
    });
    ws.addEventListener('error', () => fail(new Error('WebSocket 连接失败')));
    ws.addEventListener('open', () => {
      ok({
        ws,
        send(method, params = {}, timeout = 30000) {
          const id = ++seq;
          return new Promise((res, rej) => {
            const timer = setTimeout(() => {
              if (waiters.delete(id)) rej(new Error(`CDP 超时: ${method}`));
            }, timeout);
            waiters.set(id, (msg) => {
              clearTimeout(timer);
              if (msg.error) rej(new Error(`${method}: ${msg.error.message}`));
              else res(msg);
            });
            ws.send(JSON.stringify({ id, method, params }));
          });
        },
        close: () => ws.close(),
      });
    });
  });
}

// 只连接本次临时配置目录中记录的浏览器，避免并行审计抢占同一调试端口。
async function waitForBrowser(profile, child) {
  const end = Date.now() + 45000;
  let startError;
  child.once('error', err => { startError = err; });
  while (Date.now() < end) {
    if (startError) throw startError;
    if (child.exitCode !== null || child.signalCode !== null) {
      throw new Error(`浏览器在就绪前退出（${child.exitCode ?? child.signalCode}）`);
    }
    try {
      const info = await readFile(join(profile, 'DevToolsActivePort'), 'utf8');
      const [port, socket] = info.trim().split(/\r?\n/);
      if (/^\d+$/.test(port) && socket) {
        const base = `http://127.0.0.1:${port}`;
        const r = await fetch(`${base}/json/version`, { signal: AbortSignal.timeout(1500) });
        if (r.ok) {
          const version = await r.json();
          if (new URL(version.webSocketDebuggerUrl).pathname === socket) return { base, version };
        }
      }
    } catch (err) {
      // 端口文件可能尚未写完；磁盘访问错误不要静默重试成启动超时。
      if (err.code && !['ENOENT', 'EBUSY'].includes(err.code) && err.name !== 'TimeoutError') throw err;
    }
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error('Chrome 45 秒内没有就绪');
}

function waitForExit(child, ms) {
  if (child.exitCode !== null || child.signalCode !== null || !child.pid) return Promise.resolve(true);
  return new Promise(resolve => {
    const exited = () => { clearTimeout(timer); resolve(true); };
    const timer = setTimeout(() => { child.off('exit', exited); resolve(false); }, ms);
    child.once('exit', exited);
  });
}

async function stopBrowser(child, cdp) {
  if (!child) return;
  if (cdp) {
    // Chrome 可能在回送命令结果之前关掉连接，进程退出才是最终依据。
    try { await cdp.send('Browser.close', {}, 1500); } catch {}
    cdp.close();
    if (await waitForExit(child, 3000)) return;
  }
  if (child.pid && child.exitCode === null && child.signalCode === null) {
    child.kill('SIGKILL');
    if (!await waitForExit(child, 3000)) throw new Error('浏览器仍在运行，未删除使用中的临时目录');
  }
}

// 以下检查序列化后在页面内执行。只检查系统色之间的关系，不假定调色板。
async function checkForcedColors() {
  const fails = [];
  let total = 0;
  const check = (ok, name) => { total++; if (!ok) fails.push(name); };
  const style = (sel, pseudo) => getComputedStyle(document.querySelector(sel), pseudo);
  check(matchMedia('(forced-colors: active)').matches, '强制配色未开启');
  // 切换系统配色可能触发背景过渡。只等过渡，不等无限循环的进度动画。
  await Promise.allSettled(document.getAnimations().filter(a => a instanceof CSSTransition).map(a => a.finished));
  const prev = document.activeElement;
  for (const sel of ['#themeBtn', '.cb-btn', '#tbDefault', '.cb-searchbox input',
    '.cb-checkbox input', '.cb-radio input', '.cb-toggle input', '#rollout',
    '.cb-sort-btn', '.cb-calendar-day--selected', '.cb-nav-item', '.cb-tab', '#segKbd button']) {
    const el = document.querySelector(sel);
    el.focus({ preventScroll: true });
    const s = getComputedStyle(el);
    check(el.matches(':focus-visible') && s.outlineStyle === 'solid' && parseFloat(s.outlineWidth) >= 2,
      `${sel} 缺少键盘焦点轮廓：${s.outline}`);
    el.blur();
  }
  const splitter = document.getElementById('splitterDemo');
  if (splitter) {
    splitter.focus({ preventScroll: true });
    const s = getComputedStyle(splitter, '::before');
    check(splitter.matches(':focus-visible') && s.outlineStyle === 'solid' && parseFloat(s.outlineWidth) >= 2,
      `分隔条缺少强制配色焦点轮廓：${s.outline}`);
    splitter.blur();
  }
  prev.focus({ preventScroll: true });
  for (const sel of ['.cb-checkbox input:checked', '.cb-radio input:checked', '#serviceGrid [data-cb-all]:indeterminate']) {
    check(style(sel).appearance !== 'none' && style(sel, '::after').content === 'none', `${sel} 未恢复原生控件`);
  }
  const bg = (sel, pseudo) => style(sel, pseudo).backgroundColor;
  const visibleFill = (sel, pseudo) => {
    const color = bg(sel, pseudo);
    return color !== 'rgba(0, 0, 0, 0)' && color !== bg('body');
  };
  for (const sel of ['.cb-toggle input:checked', '.cb-toggle input:not(:checked)']) {
    check(visibleFill(sel, '::after') && bg(sel, '::after') !== bg(sel), `${sel} 圆点与轨道不可辨认`);
  }
  for (const [active, idle] of [
    ['.cb-calendar-day--selected', '.cb-calendar-day--outside'],
    ['.cb-segmented [aria-pressed="true"]', '.cb-segmented [aria-pressed="false"]'],
    ['#segKbd [aria-selected="true"]', '#segKbd [aria-selected="false"]'],
    ['.cb-chip[aria-pressed="true"]', '.cb-chip:not([aria-pressed])'],
    ['.cb-page-btn--current', '.cb-page-btn:enabled:not(.cb-page-btn--current)'],
  ]) {
    check(visibleFill(active) && bg(active) !== bg(idle) && bg(active) !== style(active).color,
      `${active} 选中态不可辨认：背景 ${bg(active)} / 未选 ${bg(idle)} / 文字 ${style(active).color}`);
  }
  check(style('.cb-tab[aria-selected="true"]').textDecorationLine === 'underline', '选中标签缺少下划线');
  check(visibleFill('.cb-nav-item[aria-current="page"]', '::before'), '当前导航指示条不可见');
  check(visibleFill('.cb-list-item[aria-current="true"]', '::before'), '当前列表项指示条不可见');
  check(visibleFill('.cb-tree-item[aria-current="true"]', '::before'), '当前树叶指示条不可见');
  check(style('#serviceGrid tr[data-cb-checked]').outlineStyle === 'dashed', '勾选行缺少系统色虚线框');
  check(visibleFill('.cb-slider .cb-thumb') && visibleFill('.cb-slider .cb-fill'), '滑块位置不可见');
  check(style('#rollout').appearance !== 'none' && style('#rollout').forcedColorAdjust === 'auto', '原生滑块未保留系统配色');
  check(visibleFill('.cb-progressbar .cb-fill'), '进度填充不可见');
  return { total, fails };
}

function checkMoreContrast() {
  const root = document.documentElement;
  const theme = root.getAttribute('data-theme');
  const fails = [];
  const card = document.querySelector('.cb-card');
  try {
    for (const mode of ['auto', 'light', 'dark']) {
      if (mode === 'auto') root.removeAttribute('data-theme');
      else root.dataset.theme = mode;
      const s = getComputedStyle(card);
      const token = (name) => s.getPropertyValue(name).trim();
      if (!matchMedia('(prefers-contrast: more)').matches || s.borderTopColor !== s.color ||
          s.boxShadow !== 'none' || token('--shadow-dialog') !== 'none' ||
          token('--text-fill-tertiary') !== token('--text-fill-primary') ||
          token('--control-stroke-on-accent-default') !== 'currentColor') {
        fails.push(`${mode} 主题：增强对比度未生效，卡片描边 ${s.borderTopColor}，阴影 ${s.boxShadow}`);
      }
    }
  } finally {
    if (theme === null) root.removeAttribute('data-theme');
    else root.setAttribute('data-theme', theme);
  }
  return { total: 3, fails };
}

// 只放大文字，不放大容器的像素尺寸。先读后写，避免每个日期格触发布局。
function checkLargeText() {
  const preview = location.pathname.endsWith('/preview.html');
  const selectors = ['.cb-numberbox .cb-val'];
  if (preview) selectors.push('.cb-btn--accent', '.cb-tab[aria-selected="true"]', '.cb-calendar-day');
  const fails = [];
  const days = [...document.querySelectorAll('.cb-calendar-day')];
  if (preview && (days.length !== 35 || days.some((day, i) => {
    const date = new Date(2026, 10, 30 + i);
    const label = `${date.getFullYear()}年${date.getMonth() + 1}月${date.getDate()}日`;
    return day.ariaLabel !== label || day.classList.contains('cb-calendar-day--outside') !== (date.getMonth() !== 11);
  }))) fails.push('日历日期或跨月样式与 2026 年 12 月不符');

  // 关闭的抽屉也有按钮，但没有布局框。每类至少要测到一个可见样本。
  const samples = selectors.map(sel => [...document.querySelectorAll(sel)].filter(el => el.getClientRects().length));
  const enlarged = [...samples.flat(), ...document.querySelectorAll('.cb-numberbox .cb-unit, .cb-calendar')]
    .map(el => ({ el, size: parseFloat(getComputedStyle(el).fontSize), original: el.getAttribute('style') }));
  try {
    for (const { el, size } of enlarged) el.style.fontSize = `${size * 2}px`;
    const range = document.createRange();
    for (const [i, group] of samples.entries()) {
      const overflow = group.find(el => {
        const box = (el.closest('.cb-numberbox') || el).getBoundingClientRect();
        range.selectNodeContents(el);
        const text = range.getBoundingClientRect();
        return !text.height || text.top < box.top - 1 || text.bottom > box.bottom + 1 ||
          text.left < box.left - 1 || text.right > box.right + 1;
      });
      if (!group.length) fails.push(`${selectors[i]}：缺少可见样本`);
      else if (overflow) fails.push(`${selectors[i]}：两倍文字超出控件「${overflow.textContent.trim()}」`);
    }
  } finally {
    for (const { el, original } of enlarged) {
      if (original === null) el.removeAttribute('style');
      else el.setAttribute('style', original);
    }
  }
  return { total: selectors.length + Number(preview), fails };
}

async function pressKey(cdp, key, code, modifiers = 0) {
  const params = { key, code: key === ' ' ? 'Space' : key, windowsVirtualKeyCode: code, modifiers };
  // Enter 的原生按钮激活需要 keypress；rawKeyDown 不会产生字符事件。
  const down = key === 'Enter' ? { type: 'keyDown', text: '\r' } : { type: 'rawKeyDown' };
  await cdp.send('Input.dispatchKeyEvent', { ...down, ...params });
  await cdp.send('Input.dispatchKeyEvent', { type: 'keyUp', ...params });
}

// 合成 keydown 不触发 Tab 的默认移焦，也不能检验点击触发器时的失焦顺序。
async function checkMenuInput(cdp, evaluate) {
  const fails = [];
  let total = 0;
  const read = expr => evaluate(`(() => {
    const button = document.getElementById('flyoutBtn');
    const menu = document.getElementById('flyout');
    const other = document.getElementById('flyoutEndBtn');
    const output = document.getElementById('menuResult');
    const focus = document.activeElement;
    return ${expr};
  })()`);
  const check = async (expr, name) => { total++; if (!await read(expr)) fails.push(name); };
  const saved = await read('output.textContent');
  const click = async (target = 'button') => {
    const point = await read(`(() => {
      const r = ${target}.getBoundingClientRect();
      return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
    })()`);
    for (const type of ['mousePressed', 'mouseReleased']) {
      await cdp.send('Input.dispatchMouseEvent', { type, ...point, button: 'left', clickCount: 1 });
    }
  };
  try {
    await read('(button.scrollIntoView({block:"center", behavior:"instant"}), button.focus())');
    await pressKey(cdp, 'Enter', 13);
    await check('focus === menu.firstElementChild', 'Enter 未打开菜单');
    await pressKey(cdp, 'Tab', 9);
    await check('menu.hidden && focus === other && button.ariaExpanded === "false"', 'Tab 未移到下一个触发按钮');
    await pressKey(cdp, 'ArrowUp', 38);
    await pressKey(cdp, 'Tab', 9, 8);
    await check('focus === other && other.ariaExpanded === "false"', 'Shift+Tab 未收起菜单并返回触发按钮');
    await pressKey(cdp, 'ArrowDown', 40);
    await pressKey(cdp, 'End', 35);
    await pressKey(cdp, ' ', 32);
    await check('focus === other && output.textContent === "已选择：归档" && other.ariaExpanded === "false"', '空格未激活末项');
    await click();
    await check('!menu.hidden && menu.contains(focus)', '鼠标未打开菜单');
    await click();
    await check('menu.hidden && focus === button', '再次点击触发器后菜单重新打开或丢失焦点');
    await click();
    await click('menu.firstElementChild');
    await check('menu.hidden && focus === button && output.textContent === "已选择：复制"', '鼠标未激活第一项并返回触发器');
    await pressKey(cdp, 'Enter', 13);
    await pressKey(cdp, 'ArrowDown', 40);
    await pressKey(cdp, 'Enter', 13);
    await check('menu.hidden && focus === button && output.textContent === "已选择：重命名"', 'Enter 未激活第二项');
  } finally {
    await read(`(button.focus(), output.textContent = ${JSON.stringify(saved)})`);
  }
  return { total, fails };
}

// 只操作仓库中的固定示例，避免在 --url 指向的业务页面关闭真实提示。
async function checkInfoBars(cdp, evaluate, preview) {
  const fails = [];
  let total = 0;
  const read = expr => evaluate(`(() => {
    const bars = [...document.querySelectorAll('.cb-infobar[data-cb-dismiss]')];
    const buttons = bars.map(bar => bar.querySelector('button.cb-close'));
    const fallback = document.getElementById(bars[0].dataset.cbDismiss);
    const visible = bars.map(bar => !!bar.getClientRects().length);
    return ${expr};
  })()`);
  const check = async (expr, name) => { total++; if (!await read(expr)) fails.push(name); };
  try {
    await check(`bars.length === ${preview ? 4 : 1} && visible.every(Boolean) && buttons.every(b =>
      b.type === 'button' && b.ariaLabel && !b.hidden && !b.closest('[role=status], [role=alert]'))`, '提示关闭按钮位置、名称或类型错误');
    await check(`bars.every(bar => {
      const body = bar.querySelector('.cb-body');
      return body.getAttribute('role') === (bar.classList.contains('cb-infobar--err') ? 'alert' : 'status') && !body.querySelector('button, a');
    })`, '提示内容与操作未分离');
    await read('buttons[0].focus()');
    await pressKey(cdp, 'Enter', 13);
    await check('!visible[0] && visible.slice(1).every(Boolean)', '关闭后仍占位或影响其他提示');
    if (preview) {
      await check('document.activeElement === buttons[1]', '关闭首条后未移到下一条');
      await read('(buttons[3].focus(), buttons[3].click())');
      await check('document.activeElement === buttons[2]', '关闭末条后未移到上一条');
      await pressKey(cdp, ' ', 32);
      await pressKey(cdp, 'Enter', 13);
    }
    await check('!visible.some(Boolean) && fallback && document.activeElement === fallback', '最后一条关闭后未移到指定位置');
    if (preview) {
      await pressKey(cdp, 'Enter', 13);
      await check('visible.every(Boolean) && document.activeElement === buttons[0]', '重新显示后未恢复提示和焦点');
    }
  } finally {
    await read('(bars.forEach(bar => bar.hidden = false), document.activeElement.blur())');
  }
  return { total, fails };
}

// 只在预览页驱动真实按键。检查已选行的身份，而不依赖表格的当前排序。
async function checkTableKeys(cdp, evaluate) {
  const fails = [];
  const read = expression => evaluate(`(() => {
    const grid = document.getElementById('serviceGrid');
    const all = grid.querySelector('[data-cb-all]');
    const rows = [...grid.querySelectorAll('[data-cb-row]')];
    const bar = grid.querySelector('.cb-bulkbar');
    return ${expression};
  })()`);
  const saved = await read('rows.map(box => box.checked)');
  try {
    if (!await read('all.indeterminate && !all.checked && rows.filter(b => b.checked).length === 2')) fails.push('初始选择应为半选');
    await read('all.focus()');
    await pressKey(cdp, ' ', 32);
    if (!await read('all.checked && rows.every(b => b.checked)')) fails.push('空格未全选');
    await read('rows[0].focus()');
    await pressKey(cdp, ' ', 32);
    if (!await read(`all.indeterminate && !rows[0].checked && rows.every(box =>
      (getComputedStyle(box.closest('tr')).boxShadow !== 'none') === box.checked)`)) fails.push('行标记未跟随空格切换');
    await pressKey(cdp, 'Escape', 27);
    if (!await read('!bar.getClientRects().length && rows.every(b => !b.checked) && document.activeElement === rows[0]')) {
      fails.push('Esc 应清空选择并保留行焦点');
    }
  } finally {
    await read(`(rows.forEach((box, i) => box.checked = ${JSON.stringify(saved)}[i]),
      rows[0].dispatchEvent(new Event('change', { bubbles: true })), document.activeElement.blur())`);
  }
  return { total: 4, fails };
}

// 让浏览器原生激活按钮，不在示例脚本中再实现一套 Enter / Space。
async function checkReorderKeys(cdp, evaluate) {
  const fails = [];
  const read = expr => evaluate(`(() => {
    const list = document.getElementById('sortableDemo');
    const current = document.activeElement;
    return ${expr};
  })()`);
  const original = await read('list.nextElementSibling.textContent');
  try {
    await read('list.children[1].querySelector("[data-cb-move=down]").focus()');
    await pressKey(cdp, 'Enter', 13);
    const state = await read('[current.ariaLabel, current.ariaDisabled, current === list.lastElementChild.querySelector("[data-cb-move=down]")]');
    if (state[1] !== 'true' || !state[2]) fails.push(`Enter 下移后焦点应留在末项的下移按钮：${state}`);
    await pressKey(cdp, ' ', 32);
    if (!await read('current === list.lastElementChild.querySelector("[data-cb-move=down]")')) fails.push('边界空格不应改变顺序或焦点');
    await pressKey(cdp, 'Tab', 9, 8);
    if (!await read('current === list.lastElementChild.querySelector("[data-cb-move=up]")')) fails.push('Shift+Tab 应到达同一项的上移按钮');
    await pressKey(cdp, ' ', 32);
    if (!await read('current === list.children[1].querySelector("[data-cb-move=up]") && current.matches(":focus-visible")')) {
      fails.push('空格上移后应回到第二项并保留可见焦点');
    }
  } finally {
    await read(`(list.nextElementSibling.textContent = ${JSON.stringify(original)}, current.blur())`);
  }
  return { total: 4, fails };
}

// 真正从手柄发起拖放。悬停、取消和提交分开检查，避免只看最终顺序漏掉提前重排。
async function checkReorderDrag(cdp, evaluate) {
  const fails = [];
  const read = expr => evaluate(`(() => {
    const list = document.getElementById('sortableDemo');
    const rows = [...list.children];
    return ${expr};
  })()`);
  const saved = await read('[list.nextElementSibling.textContent, ...rows.map(row => row.querySelector(".cb-name").textContent)]');
  const order = () => read('rows.map(row => row.querySelector(".cb-name").textContent)');
  const drag = async (from, to, cancel) => {
    const [x, y, dest] = await read(`(() => {
      list.scrollIntoView({block:'center', behavior:'instant'});
      const handle = rows[${from}].querySelector('.cb-drag-handle').getBoundingClientRect();
      const target = rows[${to}].getBoundingClientRect();
      return [handle.left + handle.width / 2, handle.top + handle.height / 2, target.${from < to ? 'bottom - 5' : 'top + 5'}];
    })()`);
    const mouse = (type, top, buttons) => cdp.send('Input.dispatchMouseEvent', {
      type, x, y: top, buttons, button: 'left', clickCount: 1,
    });
    await mouse('mouseMoved', y, 0);
    await mouse('mousePressed', y, 1);
    try {
      await mouse('mouseMoved', y + Math.sign(dest - y) * 10, 1);
      await mouse('mouseMoved', dest, 1);
      await mouse('mouseMoved', dest, 1);
      if (cancel) {
        if (!await read('!!list.querySelector("[data-cb-drop]")') || (await order()).join() !== saved.slice(1).join()) {
          fails.push('拖动预览未显示落点或提前改变顺序');
        }
        // 拖动由浏览器进程接管，发给页面的合成 Esc 不会终止系统拖动。
        await cdp.send('Input.cancelDragging');
      }
    } finally {
      await mouse('mouseReleased', dest, 0);
    }
  };
  try {
    await drag(2, 0, true);
    if ((await order()).join() !== saved.slice(1).join() || await read('!!list.querySelector("[data-cb-drop], .cb-list-item--dragging")')) {
      fails.push(`取消拖动后未恢复：${await order()}`);
    }
    await drag(2, 0, false);
    if ((await order()).join() !== [saved[3], saved[1], saved[2]].join()) fails.push(`实际拖至首位失败：${await order()}`);
    await drag(0, 2, false);
    if ((await order()).join() !== saved.slice(1).join()) fails.push(`实际拖回末位失败：${await order()}`);
  } finally {
    await read(`list.nextElementSibling.textContent = ${JSON.stringify(saved[0])}`);
  }
  return { total: 4, fails };
}

// 在窄视口内单独放大标识符。验证文字的实际排版矩形，而非仅检查根页面滚动条。
function checkNarrowText() {
  const selectors = ['.cb-kv-key', '.cb-kv-val'];
  if (document.getElementById('serviceGrid')) selectors.push('.cb-list-item .cb-name', '.cb-tree-item .cb-lbl');
  const groups = selectors.map(sel => [...document.querySelectorAll(sel)].filter(el => el.getClientRects().length));
  const samples = groups.flat().map(el => ({ el, style: el.getAttribute('style'), size: parseFloat(getComputedStyle(el).fontSize) }));
  const range = document.createRange();
  try {
    for (const { el, size } of samples) el.style.fontSize = `${size * 2}px`;
    return selectors.filter((_, i) => !groups[i].length || groups[i].some(el => {
      range.selectNodeContents(el);
      const row = el.closest('.cb-list-item, .cb-kv-item, .cb-tree-summary, .cb-tree-item');
      const box = row.getBoundingClientRect();
      const text = range.getBoundingClientRect();
      return !text.height || el.scrollWidth > el.clientWidth + 1 || text.left < box.left - 1 || text.right > box.right + 1 ||
        text.top < box.top - 1 || text.bottom > box.bottom + 1;
    }));
  } finally {
    for (const { el, style } of samples) {
      if (style === null) el.removeAttribute('style'); else el.setAttribute('style', style);
    }
  }
}

// 限定仓库样本，在常规审计之后走真正的 Tab 顺序。只限制标签栏宽度，
// 让短文案也能复现长标签溢出，不允许靠外壳横向滚动才能访问最后一个标签。
async function checkNarrowTabs(cdp, evaluate) {
  const fails = [];
  let total = 0;
  const inspect = expr => evaluate(`(() => {
    const list = document.querySelector('.cb-tabs[data-cb-tabs]');
    const tabs = [...list.querySelectorAll('[role="tab"]')];
    const first = tabs[0], last = tabs.at(-1);
    const panel = document.getElementById(last.getAttribute('aria-controls'));
    return ${expr};
  })()`);
  const saved = await inspect('[list.style.maxWidth, tabs[1].disabled, list.dir, list.scrollLeft]');
  try {
    for (const width of [640, 390]) {
      const check = (ok, message) => { total++; if (!ok) fails.push(`${width}px：${message}`); };
      await cdp.send('Emulation.setDeviceMetricsOverride', { width, height: 844, deviceScaleFactor: 1, mobile: false });
      const layout = await inspect(`(() => {
        const nav = document.querySelector('.cb-navview--responsive');
        const main = document.querySelector('main');
        const root = document.documentElement;
        return { viewport: root.clientWidth, page: root.scrollWidth, content: main.offsetWidth,
          overflow: main.scrollWidth - main.clientWidth, above: nav.getBoundingClientRect().bottom <= main.getBoundingClientRect().top + 1 };
      })()`);
      // 不把系统滚动条计作内容溢出；外壳宽度必须等于实际布局视口。
      check(layout.page <= layout.viewport + 1 && Math.abs(layout.viewport - layout.content) <= 1 &&
        layout.overflow <= 1 && layout.above, `外壳或内容区溢出：${JSON.stringify(layout)}`);
      const clipped = await evaluate(`(${checkNarrowText})()`);
      check(!clipped.length, `两倍文字被裁切或缺少样本：${clipped.join('、')}`);
      await inspect('(list.style.maxWidth = "160px", first.click(), first.focus(), list.scrollIntoView({block:"center"}))');
      await pressKey(cdp, 'End', 35);
      const bounds = await inspect(`({ focus: document.activeElement === last, active: last.ariaSelected === 'true' && !panel.hidden,
        overflow: list.scrollWidth - list.clientWidth, left: last.getBoundingClientRect().left - list.getBoundingClientRect().left,
        right: list.getBoundingClientRect().right - last.getBoundingClientRect().right })`);
      check(bounds.focus && bounds.active && bounds.overflow > 0 && bounds.left >= -1 && bounds.right >= -1,
        `End 未让末尾标签完整可见：${JSON.stringify(bounds)}`);
      await pressKey(cdp, 'Tab', 9);
      check(await inspect('document.activeElement === panel'), 'Tab 未进入当前面板');
      await pressKey(cdp, 'Tab', 9, 8);
      check(await inspect('document.activeElement === last'), 'Shift+Tab 未返回当前标签');
      await pressKey(cdp, 'Home', 36);
      await inspect('(tabs[1].disabled = true)');
      await pressKey(cdp, 'ArrowRight', 39);
      check(await inspect('document.activeElement === tabs[2] && tabs[2].ariaSelected === "true"'), '未跳过禁用标签');
      await inspect('(tabs[1].disabled = false, list.dir = "rtl", first.click(), first.focus())');
      await pressKey(cdp, 'ArrowLeft', 37);
      check(await inspect('document.activeElement === tabs[1] && tabs[1].ariaSelected === "true"'), '从右向左时方向键错误');
      await inspect('(list.removeAttribute("dir"), list.style.maxWidth = "", first.click(), first.focus())');
    }
  } finally {
    await cdp.send('Emulation.clearDeviceMetricsOverride');
    await inspect(`(() => {
      const [width, disabled, dir, left] = ${JSON.stringify(saved)};
      list.style.maxWidth = width;
      tabs[1].disabled = disabled;
      if (dir) list.dir = dir; else list.removeAttribute('dir');
      first.click();
      list.scrollLeft = left;
    })()`);
  }
  return { total, fails };
}

// 脚本合成的 KeyboardEvent 不会触发 range 的默认动作。通过浏览器输入通道
// 操作预览表单，既验证实际步进与拖动，也检查读数是否跟随原生 input 事件。
async function checkRangeInput(cdp, evaluate) {
  const fails = [];
  let total = 0;
  const read = expr => evaluate(`(() => {
    const form = document.getElementById('rangeDemo');
    const { rollout, offsetMs, limit } = form.elements;
    return ${expr};
  })()`);
  const key = (name, code) => pressKey(cdp, name, code);
  const expect = async (action, want, offset = -5) => {
    total++;
    const values = await read('[rollout.value, offsetMs.value, limit.value, ...Array.from(form.querySelectorAll("output"), o => o.value)]');
    const expected = [want, offset, 4, want, offset].join('/');
    if (values.join('/') !== expected) fails.push(`${action}：期望 ${expected}，实测 ${values.join('/')}`);
  };
  const saved = await read('[scrollX, scrollY, rollout.value, offsetMs.value, document.activeElement.id]');
  try {
    await read('(form.reset(), rollout.scrollIntoView({block:"center", behavior:"instant"}), rollout.focus())');
    for (const [name, code, want] of [['Home', 36, 0], ['ArrowLeft', 37, 0], ['ArrowRight', 39, 1],
      ['PageUp', 33, 11], ['PageDown', 34, 1], ['End', 35, 100], ['ArrowUp', 38, 100]]) {
      await key(name, code);
      await expect(name, want);
    }
    await key('Tab', 9);
    await key('ArrowLeft', 37);
    await expect('Tab 切换至第二个滑块，按步长 5 递减', 100, -10);
    await key('ArrowRight', 39);
    await expect('第二个滑块恢复原值', 100);
    await key('Tab', 9);
    total++;
    if (!await read('document.activeElement === form.querySelector("button[type=reset]")')) {
      fails.push('Tab 应跳过禁用滑块并聚焦重置按钮');
    }
    const [track, locked] = await read('[rollout, limit].map(el => el.getBoundingClientRect().toJSON())');
    const point = (box, fraction) => ({ x: box.left + box.width * fraction, y: box.top + box.height / 2 });
    const mouse = (type, pos) => cdp.send('Input.dispatchMouseEvent', {
      type, ...pos, button: 'left', buttons: type === 'mouseReleased' ? 0 : 1, clickCount: 1,
    });
    const middle = point(track, 0.5);
    await mouse('mousePressed', middle);
    await mouse('mouseReleased', middle);
    await expect('点击轨道中点', 50);
    await mouse('mousePressed', middle);
    await mouse('mouseMoved', point(track, 0));
    await expect('按住拖至起点', 0);
    await mouse('mouseReleased', point(track, 0));
    await mouse('mousePressed', point(locked, 0.9));
    await mouse('mouseReleased', point(locked, 0.9));
    await expect('禁用滑块不响应点击', 0);

    await cdp.send('Emulation.setTouchEmulationEnabled', { enabled: true });
    try {
      const touch = (type, touchPoints) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints });
      await touch('touchStart', [{ x: track.left + 8, y: middle.y }]);
      await touch('touchMove', [middle]);
      await touch('touchEnd', []);
      await expect('触摸拖至中点', 50);
    } finally {
      await cdp.send('Emulation.setTouchEmulationEnabled', { enabled: false });
    }
  } finally {
    await read(`(() => {
      const [left, top, first, second, focusId] = ${JSON.stringify(saved)};
      rollout.value = first;
      offsetMs.value = second;
      for (const input of [rollout, offsetMs]) input.dispatchEvent(new Event('input'));
      document.activeElement.blur();
      document.getElementById(focusId)?.focus({ preventScroll: true });
      scrollTo({ left, top, behavior: 'instant' });
    })()`);
  }
  return { total, fails };
}

// 评分的方向键必须经过浏览器输入通道；鼠标移动同时检查悬停不提交评分。
async function checkRatingInput(cdp, evaluate) {
  const fails = [];
  let total = 0;
  const read = expr => evaluate(`(() => {
    const group = document.getElementById('ratingDemo');
    const stars = [...group.querySelectorAll(':scope > button.cb-rating-star')];
    return ${expr};
  })()`);
  const check = async (expr, name) => { total++; if (!await read(expr)) fails.push(name); };
  const saved = await read(`({
    value: Number(group.dataset.cbRating),
    focus: document.activeElement.id || document.activeElement.tagName,
    x: scrollX, y: scrollY,
  })`);
  try {
    await read('(group.scrollIntoView({block:"center", behavior:"instant"}), stars[3].focus())');
    await pressKey(cdp, 'ArrowRight', 39);
    await check('Number(group.dataset.cbRating) === 5 && document.activeElement === stars[4]',
      'ArrowRight 未选到 5 星或焦点未跟随');
    await pressKey(cdp, 'Home', 36);
    await check('Number(group.dataset.cbRating) === 1 && document.activeElement === stars[0]',
      'Home 未选到 1 星或焦点未跟随');
    await pressKey(cdp, 'End', 35);
    await check('Number(group.dataset.cbRating) === 5 && document.activeElement === stars[4]',
      'End 未选到 5 星或焦点未跟随');
    await pressKey(cdp, 'ArrowLeft', 37);
    await check('Number(group.dataset.cbRating) === 4 && document.activeElement === stars[3]',
      'ArrowLeft 未从 5 星退到 4 星');

    await read('stars[1].scrollIntoView({block:"center", behavior:"instant"})');
    const point = await read(`(() => {
      const r = stars[1].getBoundingClientRect();
      return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
    })()`);
    const mouse = (type, buttons) => cdp.send('Input.dispatchMouseEvent', {
      type, ...point, buttons, button: type === 'mouseMoved' ? 'none' : 'left', clickCount: 1,
    });
    await mouse('mouseMoved', 0);
    await check('Number(group.dataset.cbRating) === 4 && stars.filter(s => s.classList.contains("cb-rating-star--on")).length === 2',
      '悬停应只预览到第二颗星，不提交评分');
    await mouse('mousePressed', 1);
    await mouse('mouseReleased', 0);
    await check('Number(group.dataset.cbRating) === 2 && document.activeElement === stars[1]',
      '鼠标点击未选到第二颗星');
    await mouse('mousePressed', 1);
    await mouse('mouseReleased', 0);
    await check('Number(group.dataset.cbRating) === 0 && !stars.some(s => s.getAttribute("aria-checked") === "true")',
      '再次点击已选星未清零');
    await mouse('mouseMoved', 0);
    await read('stars[3].scrollIntoView({block:"center", behavior:"instant"})');
    const fourth = await read(`(() => {
      const r = stars[3].getBoundingClientRect();
      return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
    })()`);
    await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', ...fourth, buttons: 0 });
    for (const type of ['mousePressed', 'mouseReleased']) {
      await cdp.send('Input.dispatchMouseEvent', {
        type, ...fourth, buttons: type === 'mousePressed' ? 1 : 0, button: 'left', clickCount: 1,
      });
    }
    await check('Number(group.dataset.cbRating) === 4', '清零后无法再次点击选分');

    await read('stars[2].focus()');
    await pressKey(cdp, 'Enter', 13);
    await check('Number(group.dataset.cbRating) === 3 && document.activeElement === stars[2]',
      'Enter 未选择对应评分');
    await read('stars[1].focus()');
    await pressKey(cdp, ' ', 32);
    await check('Number(group.dataset.cbRating) === 2 && document.activeElement === stars[1]',
      '空格未选择对应评分');
    await read('stars[1].focus()');
    await pressKey(cdp, 'Delete', 46);
    await check('Number(group.dataset.cbRating) === 0 && document.activeElement === stars[0] && stars[0].tabIndex === 0',
      'Delete 未清零并回到首项 Tab 入口');
    await read('stars[2].focus()');
    await pressKey(cdp, 'Enter', 13);
    await pressKey(cdp, 'Backspace', 8);
    await check('Number(group.dataset.cbRating) === 0 && document.activeElement === stars[0]',
      'Backspace 未清零并回到首项 Tab 入口');
  } finally {
    await read(`(() => {
      if (Number(group.dataset.cbRating) !== ${saved.value}) {
        stars[${Math.max(0, saved.value - 1)}]?.click();
      }
      group.dispatchEvent(new PointerEvent('pointerleave', { pointerType: 'mouse' }));
      document.activeElement?.blur();
      scrollTo({ left: ${saved.x}, top: ${saved.y}, behavior: 'instant' });
    })()`);
  }
  return { total, fails };
}

// 日历的月份切换和键盘选日走真实输入通道；同时验证 roving tabindex。
async function checkCalendarInput(cdp, evaluate) {
  const fails = [];
  let total = 0;
  const read = expr => evaluate(`(() => {
    const calendar = document.getElementById('calendarDemo');
    const grid = calendar.querySelector(':scope > .cb-calendar-grid');
    const title = calendar.querySelector('.cb-calendar-title');
    const day = key => grid.querySelector('[data-cb-date="' + key + '"]');
    return ${expr};
  })()`);
  const check = async (expr, name) => { total++; if (!await read(expr)) fails.push(name); };
  const saved = await read(`({
    value: calendar.dataset.cbCalendar,
    x: scrollX, y: scrollY,
  })`);
  try {
    await read('(calendar.scrollIntoView({block:"center", behavior:"instant"}), day("2026-12-13").focus())');
    await pressKey(cdp, 'Tab', 9);
    await check('!grid.contains(document.activeElement)', 'Tab 应离开日历网格');
    await pressKey(cdp, 'Tab', 9, 8);
    await check('document.activeElement === day("2026-12-13")', 'Shift+Tab 应回到选中的日期');
    await pressKey(cdp, 'ArrowRight', 39);
    await check('document.activeElement === day("2026-12-14") && day("2026-12-14").tabIndex === 0 && ' +
      'day("2026-12-13").tabIndex === -1 && calendar.dataset.cbCalendar === "2026-12-13"',
      'ArrowRight 应只移动焦点，不提交日期');
    await pressKey(cdp, 'PageDown', 34);
    await check('title.textContent === "2027 年 1 月" && document.activeElement === day("2027-01-14")',
      'PageDown 应切到下个月同一天');
    await pressKey(cdp, 'PageUp', 33);
    await check('title.textContent === "2026 年 12 月" && document.activeElement === day("2026-12-14")',
      'PageUp 应切回上个月同一天');
    await read('day("2026-12-15").focus()');
    await pressKey(cdp, 'Enter', 13);
    await check('calendar.dataset.cbCalendar === "2026-12-15" && document.activeElement === day("2026-12-15")',
      'Enter 应选择当前日期');
    await read('day("2026-12-16").focus()');
    await pressKey(cdp, ' ', 32);
    await check('calendar.dataset.cbCalendar === "2026-12-16" && document.activeElement === day("2026-12-16")',
      '空格应选择当前日期');
    const click = async selector => {
      const point = await read(`(() => {
        const r = (${selector}).getBoundingClientRect();
        return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
      })()`);
      for (const type of ['mousePressed', 'mouseReleased']) {
        await cdp.send('Input.dispatchMouseEvent', {
          type, ...point, button: 'left', buttons: type === 'mousePressed' ? 1 : 0, clickCount: 1,
        });
      }
    };
    await click('calendar.querySelector("[data-cb-calendar-nav=next]")');
    await check('title.textContent === "2027 年 1 月"', '鼠标点击下个月未切换月份');
    await click('day("2027-01-10")');
    await check('calendar.dataset.cbCalendar === "2027-01-10" && title.textContent === "2027 年 1 月"',
      '鼠标点击日期未更新选中值');
  } finally {
    await read(`(() => {
      const prev = calendar.querySelector('[data-cb-calendar-nav="prev"]');
      for (let i = 0; i < 24 && title.textContent.trim() !== '2026 年 12 月'; i++) prev.click();
      day(${JSON.stringify(saved.value)})?.click();
      document.activeElement?.blur();
      scrollTo({ left: ${saved.x}, top: ${saved.y}, behavior: 'instant' });
    })()`);
  }
  return { total, fails };
}

// 分隔条必须同时经过真实 Tab、方向键和鼠标拖动；虚拟事件由行为审计覆盖。
async function checkSplitterInput(cdp, evaluate) {
  const fails = [];
  let total = 0;
  const read = expr => evaluate(`(() => {
    const splitter = document.getElementById('splitterDemo');
    const start = document.getElementById('splitterStartPane');
    const width = () => Math.round(start.getBoundingClientRect().width);
    return ${expr};
  })()`);
  const check = async (expr, name) => {
    total++;
    if (!await read(expr)) fails.push(name);
  };
  const saved = await read('({ x: scrollX, y: scrollY })');
  const point = async () => read(`(() => {
    const r = splitter.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  })()`);
  const mouse = async (type, pos, clickCount, buttons = type === 'mouseReleased' ? 0 : 1) => {
    await cdp.send('Input.dispatchMouseEvent', {
      type, ...pos, button: 'left', buttons, clickCount,
    });
  };
  const click = async (pos, count) => {
    await mouse('mousePressed', pos, count);
    await mouse('mouseReleased', pos, count);
  };
  try {
    await read('(splitter.scrollIntoView({block:"center", behavior:"instant"}), ' +
      'splitter.parentElement.previousElementSibling.querySelector("summary").focus())');
    await pressKey(cdp, 'Tab', 9);
    await check('document.activeElement === splitter && splitter.matches(":focus-visible") && ' +
      'getComputedStyle(splitter, "::before").outlineStyle !== "none"',
      'Tab 应聚焦分隔条并显示焦点轮廓');
    await check('splitter.getAttribute("role") === "separator" && ' +
      'splitter.getAttribute("aria-orientation") === "vertical" && ' +
      'splitter.getAttribute("aria-valuenow") === "320" && width() === 320',
      '分隔条的角色、方向或初始值错误');
    await pressKey(cdp, 'ArrowRight', 39);
    await check('width() === 328 && splitter.getAttribute("aria-valuenow") === "328"',
      'ArrowRight 未调整 8px');
    await pressKey(cdp, 'ArrowRight', 39, 8);
    await check('width() === 360 && splitter.getAttribute("aria-valuenow") === "360"',
      'Shift+ArrowRight 未调整 32px');
    await pressKey(cdp, 'ArrowLeft', 37);
    await check('width() === 352 && splitter.getAttribute("aria-valuenow") === "352"',
      'ArrowLeft 未回调 8px');
    let center = await point();
    await click(center, 1);
    await click(center, 2);
    await check('width() === 320 && splitter.getAttribute("aria-valuenow") === "320"',
      '双击未回到默认宽度');
    center = await point();
    await cdp.send('Input.dispatchMouseEvent', {
      type: 'mouseMoved', ...center, button: 'none', buttons: 0, clickCount: 0,
    });
    await mouse('mousePressed', center, 1);
    await cdp.send('Input.dispatchMouseEvent', {
      type: 'mouseMoved', x: center.x + 80, y: center.y, button: 'left', buttons: 1, clickCount: 0,
    });
    await mouse('mouseReleased', { x: center.x + 80, y: center.y }, 1);
    await check('width() === 400 && splitter.getAttribute("aria-valuenow") === "400"',
      '鼠标拖动未调整窗格宽度');
    center = await point();
    await mouse('mousePressed', center, 1);
    await cdp.send('Input.dispatchMouseEvent', {
      type: 'mouseMoved', x: center.x + 200, y: center.y, button: 'left', buttons: 1, clickCount: 0,
    });
    await mouse('mouseReleased', { x: center.x + 200, y: center.y }, 1);
    await check('width() === 480 && splitter.getAttribute("aria-valuenow") === "480"',
      '鼠标拖动未限制在最大宽度');
    await pressKey(cdp, 'Tab', 9);
    await check('document.activeElement !== splitter', 'Tab 应离开分隔条');
  } finally {
    await read('(splitter.dispatchEvent(new MouseEvent("dblclick", { bubbles: true })), ' +
      'document.activeElement?.blur(), scrollTo({ left: ' + JSON.stringify(saved.x) +
      ', top: ' + JSON.stringify(saved.y) + ', behavior: "instant" }))');
  }
  return { total, fails };
}

/* ------------------------------------------------------------------ */
/* 主流程                                                              */
/* ------------------------------------------------------------------ */

const args = process.argv.slice(2);
const keep = args.includes('--keep');
const customUrl = args.includes('--url') ? args[args.indexOf('--url') + 1] : null;
const forceReduced = args.includes('--reduced-motion');
const chromePath = findChrome(
  args.includes('--chrome') ? args[args.indexOf('--chrome') + 1] : null);

if (!chromePath) {
  // 没有浏览器不算失败：本地可能没装，CI 上应该装。
  console.log('\x1b[33m! 没找到 Chrome / Edge / Chromium，跳过浏览器审计\x1b[0m');
  console.log('  （这不是失败。CI 的 ubuntu 任务自带 Chrome，会完整跑）');
  process.exit(0);
}

const tempRoot = resolve(tmpdir());
let profile = null;
let srv = null;
let chrome = null;
let cdp = null;

try {
  profile = await mkdtemp(join(tempRoot, 'cobalt-cdp-'));
  if (!customUrl) srv = await startServer();
  const port = srv?.address().port;
  chrome = spawn(chromePath, [
    '--headless=new',
    '--remote-debugging-port=0',
    `--user-data-dir=${profile}`,
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-gpu',
    '--no-sandbox',
    '--disable-dev-shm-usage',
    '--disable-extensions',
    '--disable-background-networking',
    '--disable-component-update',
    '--disable-sync',
    '--disable-default-apps',
    '--metrics-recording-only',
    '--mute-audio',
    '--window-size=1280,900',
    'about:blank',
  ], { stdio: ['ignore', 'ignore', 'pipe'] });

  // 45 秒而不是 20 秒：CI runner 经常在跑并行任务，冷启动一个
  // headless Chrome 超过 20 秒是常事 —— 那会让审计随机红一次。
  let chromeErr = '';
  chrome.stderr.on('data', d => { chromeErr = (chromeErr + d).slice(-300); });
  const { base, version: ver } = await waitForBrowser(profile, chrome).catch(err => {
    throw new Error(`${err.message}（${chromePath}）${chromeErr ? '\n  ' + chromeErr : ''}`);
  });

  const tab = await (await fetch(`${base}/json/new?about:blank`,
    { method: 'PUT', signal: AbortSignal.timeout(10000) })).json();
  cdp = await connect(tab.webSocketDebuggerUrl);
  await cdp.send('Runtime.enable');
  await cdp.send('Page.enable');

  const targets = customUrl
    ? [customUrl]
    // 默认测四个页面：preview.html 是组件全集，examples/ 下三个是
    // 「拿这个库搭出来的真实页面」—— 都要能过审计。
    : [`http://127.0.0.1:${port}/preview.html`,
       `http://127.0.0.1:${port}/examples/dashboard.html`,
       `http://127.0.0.1:${port}/examples/settings.html`,
       `http://127.0.0.1:${port}/examples/monitor.html`];

  const navigateTo = async (url) => {
    const loaded = new Promise((res, rej) => {
      const on = (ev) => {
        const m = JSON.parse(ev.data);
        if (m.method === 'Page.loadEventFired') {
          cdp.ws.removeEventListener('message', on);
          clearTimeout(timer);
          res();
        }
      };
      const timer = setTimeout(() => {
        cdp.ws.removeEventListener('message', on);
        rej(new Error('页面 30 秒内没有加载完成: ' + url));
      }, 30000);
      cdp.ws.addEventListener('message', on);
    });
    await Promise.all([cdp.send('Page.navigate', { url }), loaded]);
    // headless 里窗口默认没有焦点，:focus 类断言会假失败 ——
    // bringToFront 能让 document.hasFocus() 变 true，不调的话
    // 渲染审计会静默跳过「焦点可见性」那几项。
    await cdp.send('Page.bringToFront');
    // 等页面自己的脚本跑完（密度切换、命令面板等绑定在这里）
    await new Promise((r) => setTimeout(r, 400));
  };

  // 强制模拟「减少动效」。headless 在部分平台默认就是这个，
  // 于是组件走「直接移除」而不是「渐隐后移除」——
  // 两条路径都得能过审计，所以给一个显式开关。
  const setMedia = (overrides = {}) => {
    const features = Object.entries(overrides).map(([name, value]) => ({ name, value }));
    if (forceReduced) features.push({ name: 'prefers-reduced-motion', value: 'reduce' });
    return cdp.send('Emulation.setEmulatedMedia', { features });
  };
  if (forceReduced) await setMedia();

  const evaluate = async (expr) => {
    const r = await cdp.send('Runtime.evaluate', {
      expression: expr,
      returnByValue: true,
      awaitPromise: true,
    });
    if (r.result && r.result.exceptionDetails) {
      throw new Error('页面里抛异常: ' +
        (r.result.exceptionDetails.exception?.description || '?').slice(0, 200));
    }
    return r.result?.result?.value;
  };

  await navigateTo(targets[0]);

  // 焦点必须真的在这个页面上，否则 :focus 类断言会假失败
  await evaluate('window.focus(); document.hasFocus()');

  console.log(`浏览器: ${ver.Browser}`);
  const motion = await evaluate(
    "matchMedia('(prefers-reduced-motion: reduce)').matches ? 'reduce（减少动效）' : 'no-preference（正常动效）'");
  console.log(`动效:   ${motion}\n`);

  let anyFailed = false;

  for (const target of targets) {
    if (target !== targets[0]) await navigateTo(target);
    console.log(`页面:   ${target}`);

    const results = [];
    if (!customUrl && (target === targets[0] || target.endsWith('/settings.html'))) {
      results.push({ label: '两倍文字与日期', ...await evaluate(`(${checkLargeText})()`) });
    }
    // 固定样本是仓库自己的预览页；--url 和应用示例不应被强制要求包含全套控件。
    if (!customUrl && target === targets[0]) {
      try {
        await setMedia({ 'forced-colors': 'active', 'prefers-contrast': 'no-preference' });
        results.push({ label: '强制配色', ...await evaluate(`(${checkForcedColors})()`) });
        await setMedia({ 'prefers-contrast': 'more', 'prefers-color-scheme': 'dark' });
        results.push({ label: '增强对比度', ...await evaluate(`(${checkMoreContrast})()`) });
      } finally {
        await setMedia();
      }
    }
    for (const [label, file, key] of [
      ['渲染', 'audit_render.js', '__cobaltAudit'],
      ['行为', 'audit_behavior.js', '__cobaltBehavior'],
    ]) {
      await evaluate(`delete window.${key}`);
      // 内联注入而不是 <script src>：审计要能指向别人的页面，
      // 跨域时相对路径取不到文件，而内联没有这个限制。
      const src = await readFile(join(ROOT, file), 'utf8');
      await evaluate(`(() => {
        const s = document.createElement('script');
        s.textContent = ${JSON.stringify(src)};
        document.head.appendChild(s);
        return true;
      })()`);

      // 轮询等结果：脚本是 async IIFE，onload 不代表跑完
      let r = null;
      for (let i = 0; i < 240; i++) {          // 最多 60 秒
        r = await evaluate(`window.${key} || null`);
        if (r) break;
        await new Promise((x) => setTimeout(x, 250));
      }
      if (!r) {
        results.push({ label, total: 0, fails: ['60 秒内没有返回结果'], skips: [] });
        continue;
      }
      results.push({ label, ...r });
    }
    if (!customUrl && target === targets[0]) {
      results.push({ label: '原生滑块输入', ...await checkRangeInput(cdp, evaluate) });
      results.push({ label: '评分键鼠输入', ...await checkRatingInput(cdp, evaluate) });
      results.push({ label: '日历键鼠输入', ...await checkCalendarInput(cdp, evaluate) });
      results.push({ label: '分隔条键鼠输入', ...await checkSplitterInput(cdp, evaluate) });
      results.push({ label: '表格键盘选择', ...await checkTableKeys(cdp, evaluate) });
      results.push({ label: '键盘排序', ...await checkReorderKeys(cdp, evaluate) });
      results.push({ label: '手柄拖放', ...await checkReorderDrag(cdp, evaluate) });
      results.push({ label: '菜单键鼠输入', ...await checkMenuInput(cdp, evaluate) });
    }
    if (!customUrl && (target === targets[0] || target.endsWith('/dashboard.html') || target.endsWith('/monitor.html'))) {
      results.push({ label: '提示条关闭', ...await checkInfoBars(cdp, evaluate, target === targets[0]) });
    }
    if (!customUrl && (target === targets[0] || target.endsWith('/dashboard.html'))) {
      results.push({ label: '窄屏标签导航与长文本', ...await checkNarrowTabs(cdp, evaluate) });
    }

    let failed = 0;
    const lines = [];
    for (const r of results) {
      const pass = r.total - r.fails.length;
      lines.push(`  ${r.label}：${r.fails.length ? '✗' : '✓'} ${pass}/${r.total}`);
      if (r.fails.length) {
        failed += r.fails.length;
        for (const f of r.fails) lines.push('    · ' + f);
      }
      if (r.skips && r.skips.length) {
        lines.push(`    ⚠ 跳过 ${r.skips.length} 项：` +
          r.skips.slice(0, 3).join('、') + (r.skips.length > 3 ? ' …' : ''));
      }
    }
    console.log(lines.join('\n'));
    console.log();
    if (failed) {
      anyFailed = true;
      if (keep) {
        // 写到系统临时目录，不往仓库里扔东西 ——
        // 一个「检查失败时会在仓库根目录建文件夹」的工具很难信任。
        const shot = await cdp.send('Page.captureScreenshot', { format: 'png' });
        const out = join(tmpdir(), `cobalt-audit-failure-${target.replace(/\W/g, '_')}.png`);
        writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
        console.log(`截图已保存: ${out}`);
      }
    }
  }

  if (anyFailed) {
    console.log(`\x1b[31m✗ 浏览器审计有失败\x1b[0m`);
    process.exitCode = 1;
  } else {
    console.log('\x1b[32m✓ 浏览器审计全部通过（' + targets.length + ' 个页面）\x1b[0m');
  }
} catch (err) {
  console.error(`\x1b[31m✗ ${err.message || err}\x1b[0m`);
  process.exitCode = 1;
} finally {
  srv?.close();
  srv?.closeAllConnections();
  try {
    await stopBrowser(chrome, cdp);
    if (profile) {
      // 只回收本次创建的目录。Windows 上子进程释放文件句柄可能晚于主进程退出。
      if (dirname(profile) !== tempRoot || !/^cobalt-cdp-[a-zA-Z0-9]{6}$/.test(basename(profile))) {
        throw new Error('临时目录路径与预期不符');
      }
      await rm(profile, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 });
    }
  } catch (err) {
    console.error(`✗ 浏览器审计清理失败：${profile} — ${err.message}`);
    process.exitCode = 1;
  }
}
