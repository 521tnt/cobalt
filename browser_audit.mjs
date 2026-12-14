/**
 * Cobalt · 浏览器审计的自动化入口（零依赖）
 * ==========================================
 *
 * 为什么需要这个：
 *   audit_render.js / audit_behavior.js 是唯一两层「必须真浏览器」的验证。
 *   它们一直只能手动跑 —— 一份只在「想起来」时才跑的验证，等于没有验证。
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
 * 退出码：0 = 全过（或本机没浏览器，跳过），1 = 有失败。
 * 找不到浏览器不算失败 —— 本地没装很常见，CI 上装了就会真跑。
 */
import { spawn } from 'node:child_process';
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { mkdtempSync, rmSync, existsSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, extname, resolve } from 'node:path';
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
  return new Promise((ok) => {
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
            waiters.set(id, res);
            ws.send(JSON.stringify({ id, method, params }));
            setTimeout(() => {
              if (waiters.delete(id)) rej(new Error(`CDP 超时: ${method}`));
            }, timeout);
          });
        },
        close: () => ws.close(),
      });
    });
  });
}

async function waitForPort(port, ms) {
  const end = Date.now() + ms;
  while (Date.now() < end) {
    try {
      const r = await fetch(`http://127.0.0.1:${port}/json/version`);
      if (r.ok) return await r.json();
    } catch { /* 还没起来 */ }
    await new Promise((r) => setTimeout(r, 150));
  }
  return null;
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

function bail(msg) {
  console.error(`\x1b[31m✗ ${msg}\x1b[0m`);
  process.exit(1);
}

if (!chromePath) {
  // 没有浏览器不算失败：本地可能没装，CI 上应该装。
  console.log('\x1b[33m! 没找到 Chrome / Edge / Chromium，跳过浏览器审计\x1b[0m');
  console.log('  （这不是失败。CI 的 ubuntu 任务自带 Chrome，会完整跑）');
  process.exit(0);
}

const profile = mkdtempSync(join(tmpdir(), 'cobalt-cdp-'));
const srv = customUrl ? null : await startServer();
const port = srv ? srv.address().port : 0;
const dbgPort = 9500 + Math.floor(Math.random() * 400);

let chrome = null;
let cdp = null;

try {
  chrome = spawn(chromePath, [
    '--headless=new',
    `--remote-debugging-port=${dbgPort}`,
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
  ], { stdio: ['ignore', 'pipe', 'pipe'] });

  // 45 秒而不是 20 秒：CI runner 经常在跑并行任务，冷启动一个
  // headless Chrome 超过 20 秒是常事 —— 那会让审计随机红一次。
  let chromeErr = '';
  chrome.stderr.on('data', (d) => { chromeErr += d.toString(); });
  const ver = await waitForPort(dbgPort, 45000);
  if (!ver) {
    bail('Chrome 45 秒内没有就绪（' + chromePath + '）\n' +
      (chromeErr ? '  stderr: ' + chromeErr.slice(-300) : '  没有 stderr 输出'));
  }

  const tab = await (await fetch(`http://127.0.0.1:${dbgPort}/json/new?about:blank`,
    { method: 'PUT' })).json();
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
    const loaded = new Promise((res) => {
      const on = (ev) => {
        const m = JSON.parse(ev.data);
        if (m.method === 'Page.loadEventFired') {
          cdp.ws.removeEventListener('message', on);
          res();
        }
      };
      cdp.ws.addEventListener('message', on);
    });
    await cdp.send('Page.navigate', { url });
    // loadEventFired 偶尔不来（页面在 CI 上卡住 / 网络挂起），别无限等
    await Promise.race([
      loaded,
      new Promise((_, rej) =>
        setTimeout(() => rej(new Error('页面 30 秒内没有加载完成: ' + url)), 30000)),
    ]);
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
  if (forceReduced) {
    await cdp.send('Emulation.setEmulatedMedia', {
      features: [{ name: 'prefers-reduced-motion', value: 'reduce' }],
    });
  }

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
  if (keep && failed) {
    // 写到系统临时目录，不往仓库里扔东西 ——
    // 一个「检查失败时会在仓库根目录建文件夹」的工具很难信任。
    const shot = await cdp.send('Page.captureScreenshot', { format: 'png' });
    const out = join(tmpdir(), 'cobalt-audit-failure.png');
    writeFileSync(out, Buffer.from(shot.result.data, 'base64'));
    console.log(`截图已保存: ${out}`);
  }
} catch (err) {
  bail(err && err.message ? err.message : String(err));
} finally {
  try { cdp?.close(); } catch {}
  try { chrome?.kill(); } catch {}
  try { srv.close(); } catch {}
  try { rmSync(profile, { recursive: true, force: true }); } catch {}
}
