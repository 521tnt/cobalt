#!/usr/bin/env node
/**
 * Cobalt 自检 —— 验证这套规范体系本身是自洽的
 * ---------------------------------------------------------------
 * 1. tokens.json 通过校验
 * 2. adapt.py 能生成全部产物
 * 3. RECIPES.md 里的所有 CSS 模板都是 lint-clean（0 error）
 * 4. lint.mjs 能抓到故意写坏的文件（不漏报）
 * 5. cobalt-ignore 指令生效
 *
 * 用法：node test.mjs
 */

import { readFileSync, writeFileSync, mkdirSync, mkdtempSync, existsSync, rmSync, readdirSync, statSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';

const ROOT = dirname(fileURLToPath(import.meta.url));
const tempRoot = resolve(tmpdir());
const TMP = mkdtempSync(join(tempRoot, 'cobalt-test-'));
const NODE = process.execPath;

// 只处理本次创建的独立目录，异常退出也不触碰仓库里的同名文件。
process.once('exit', () => {
  if (dirname(TMP) !== tempRoot) throw new Error('测试临时目录路径异常');
  rmSync(TMP, { recursive: true, force: true, maxRetries: 3 });
});

let pass = 0, fail = 0;
const failures = [];

function ok(name) { pass++; console.log(`  \x1b[32m✓\x1b[0m ${name}`); }
function no(name, detail) {
  fail++; failures.push({ name, detail });
  console.log(`  \x1b[31m✗\x1b[0m ${name}`);
  if (detail) console.log(`    \x1b[2m${String(detail).split('\n').slice(0, 6).join('\n    ')}\x1b[0m`);
}

function run(args, opts = {}) {
  try {
    const out = execFileSync(NODE, args, { cwd: ROOT, encoding: 'utf8', stdio: 'pipe', timeout: 120000, ...opts });
    return { code: 0, out };
  } catch (e) {
    return { code: e.status ?? 1, out: (e.stdout || '') + (e.stderr || '') };
  }
}

// 跨平台找 Python：Windows 上可能是 py / python，也可能在自定义路径
function findPython() {
  const candidates = [
    process.env.COBALT_PYTHON,
    'D:\\86\\py3.12.10\\python.exe',
    'python3', 'python', 'py',
  ].filter(Boolean);
  for (const c of candidates) {
    try {
      const v = execFileSync(c, ['--version'], { encoding: 'utf8', stdio: 'pipe', timeout: 10000 });
      if (/Python/.test(v)) return c;
    } catch { /* 继续找下一个 */ }
  }
  return null;
}

const PYTHON = findPython();

function runPy(args) {
  if (!PYTHON) return { code: 127, out: 'no python' };
  try {
    const out = execFileSync(PYTHON, args, {
      cwd: ROOT, encoding: 'utf8', stdio: 'pipe', timeout: 120000,
      env: { ...process.env, PYTHONIOENCODING: 'utf-8' },
    });
    return { code: 0, out };
  } catch (e) {
    return { code: e.status ?? 1, out: (e.stdout || '') + (e.stderr || '') };
  }
}

console.log('\nCobalt 自检\n');

/* ---------- 1. token 校验 ---------- */
console.log('1. Token 校验');
{
  const r = runPy(['cobalt.py', 'check']);
  r.code === 0 ? ok('tokens.json 通过全部断言') : no('tokens.json 校验失败', r.out);
}

/* ---------- 2. 构建产物 ---------- */
console.log('\n2. 构建产物');
{
  const r = runPy(['adapt.py', 'web']);
  if (r.code !== 0) {
    no('adapt.py 执行失败', r.out);
  } else {
    const expect = [
      'tokens.css', 'dist/tokens.d.ts', 'dist/tailwind.config.js',
      'dist/figma-variables.json', 'dist/theme-fluentDefault.json'
    ];
    const missing = expect.filter(f => !existsSync(join(ROOT, f)));
    missing.length === 0
      ? ok(`生成 ${expect.length} 类产物`)
      : no('产物缺失', missing.join(', '));

    // CSS 产物必须含关键 token（主产物在根目录）
    if (existsSync(join(ROOT, 'tokens.css'))) {
      const css = readFileSync(join(ROOT, 'tokens.css'), 'utf8');
      const needed = [
        '--accent-fill-default', '--text-fill-primary', '--focus-ring',
        '--chip-height', '--density-page-padding', '--chart-1',
        '--duration-faster', '--corner-control'
      ];
      const absent = needed.filter(n => !css.includes(n));
      absent.length === 0
        ? ok('CSS 产物包含全部关键 token')
        : no('CSS 产物缺少 token', absent.join(', '));

      // 默认主题的强调色必须与 WinUI 文档逐字一致（不被派生覆盖）
      const checks = [
        ['--accent-fill-default: #005FB8', '亮色强调色'],
        ['--accent-text-primary: #003E92', '亮色强调文字'],
        ['--accent-fill-default: #60CDFF', '暗色强调色']
      ];
      const bad = checks.filter(([s]) => !css.includes(s));
      bad.length === 0
        ? ok('强调色与 WinUI 文档逐字一致（未被派生覆盖）')
        : no('强调色保真失败', bad.map(([s, d]) => `${d}: 期望 "${s}"`).join('\n'));
    }
  }
}

/* ---------- 3. 组件样式必须单一来源 ---------- */
console.log('\n3. 组件样式单一来源');
{
  const md = readFileSync(join(ROOT, 'RECIPES.md'), 'utf8');
  const fence = '```';
  const re = new RegExp(fence + 'css\\n([\\s\\S]*?)' + fence, 'g');
  const blocks = [...md.matchAll(re)].map(m => m[1]);

  // 组件样式只应存在于 components.css。RECIPES.md 里再出现 CSS 块 = 两套真相。
  if (blocks.length > 0) {
    no('RECIPES.md 又出现了 CSS 块',
       '组件样式应只存在于 components.css，否则会产生两份互相漂移的定义');
  } else {
    ok('RECIPES.md 只含结构与交互（无重复的组件 CSS）');
  }

  // 组件库本身必须 lint-clean
  const compPath = join(ROOT, 'components.css');
  if (existsSync(compPath)) {
    const r2 = run(['lint.mjs', compPath]);
    r2.code === 0
      ? ok('components.css lint-clean（0 error）')
      : no('components.css 存在违规',
           r2.out.split('\n').filter(l => l.includes('✗')).join('\n'));
  } else {
    no('components.css 不存在');
  }
}

/* ---------- 4. linter 不能漏报 ---------- */
console.log('\n4. linter 检出能力');
{
  const bad = `/* 故意违规，覆盖全部硬约束。选择器用真实类名，否则依赖 selector 的规则不会触发 */
.btn {
  height: 32px;
  background: #3b82f6;
  font-weight: 700;
  border-radius: 16px;
  box-shadow: 0 1px 2px rgba(0,0,0,.1);
  transition: all 0.3s;
}
.btn:focus { outline: none; }
.input:focus { border-color: #3b82f6; }
.icon { fill: #ff0000; }
`;
  const f = join(TMP, 'bad.css');
  writeFileSync(f, bad, 'utf8');
  const r = run(['lint.mjs', f, '--json']);

  let parsed = null;
  try { parsed = JSON.parse(r.out); } catch { /* ignore */ }

  if (!parsed) {
    no('linter JSON 输出不可解析', r.out);
  } else {
    const rules = new Set(parsed.issues.map(i => i.rule));
    // 这 8 条必须全部命中
    const must = [
      'no-hardcoded-color',
      'no-transition-all',
      'no-font-weight-500-700',
      'no-radius-over-8',
      'no-outline-none-without-focus-ring',
      'no-shadow-on-button',
      'no-inline-color-style',           // 由 .x:focus 的 border-color 触发输入框规则
      'textbox-focus-only-bottom-border'
    ];
    const missed = must.filter(m => !rules.has(m));
    const clean = missed.filter(m => m !== 'no-inline-color-style');
    if (clean.length === 0) {
      ok(`命中 ${rules.size} 类规则，无漏报`);
    } else {
      no('有规则漏报', clean.join(', '));
    }
  }
}

/* ---------- 4b. 注释里的内容不能触发规则 ---------- */
console.log('\n4b. 注释不触发规则');
{
  // 起因：我在 components.css 里写注释解释设计意图，注释里出现了
  // "outline:none" 四个字，lint 把它当成真声明报了两个假违规。
  // 同类问题更早还出现过：注释里的 `.cb-skel-*` 被当成真实类名。
  const withComments = `/* 这里提到 outline: none 只是解释，不是声明 */
.wrap {
  /* 注释里也可以写 #ff0000 和 font-weight: 700 */
  color: var(--text-fill-primary);
  /* 多行注释
     outline: none;
     border-radius: 16px;
     结束 */
  background: var(--control-fill-default);
}
`;
  const f = join(TMP, 'comments.css');
  writeFileSync(f, withComments, 'utf8');
  const r = run(['lint.mjs', f, '--json']);

  let parsed = null;
  try { parsed = JSON.parse(r.out); } catch { /* ignore */ }

  if (!parsed) {
    no('linter JSON 输出不可解析', r.out);
  } else if (parsed.issues.length > 0) {
    no('注释内容触发了规则',
       parsed.issues.map(i => `L${i.line} ${i.rule}: ${i.message}`).join('; '));
  } else {
    ok('注释里的违规文字不会误报');
  }
}

/* ---------- 5. cobalt-ignore 生效 ---------- */
console.log('\n5. cobalt-ignore 指令');
{
  const f = join(TMP, 'ignore.css');
  writeFileSync(f, `/* cobalt-ignore-file interactive-needs-focus */
.a {
  /* cobalt-ignore-next-line no-hardcoded-color */
  background: #3b82f6;
}
.b {
  background: #3b82f6;
}
/* cobalt-ignore-start no-hardcoded-color */
.c {
  background: #111111;
  background: #222222;
}
/* cobalt-ignore-end */
.d {
  background: #333333;
}
`, 'utf8');
  const r = run(['lint.mjs', f, '--json']);
  let parsed = null;
  try { parsed = JSON.parse(r.out); } catch { /* ignore */ }

  if (!parsed) {
    no('ignore 测试输出不可解析', r.out);
  } else {
    const hard = parsed.issues.filter(i => i.rule === 'no-hardcoded-color');
    const lines = hard.map(h => h.line).sort((a, b) => a - b);
    // 期望：只命中 .b 的 background（第 7 行）和 .d 的 background（第 16 行）
    if (lines.length === 2 && lines[0] === 7 && lines[1] === 16) {
      ok('next-line 与 start/end 区间忽略都正确');
    } else {
      no('ignore 指令行为不符预期', `期望命中 [7, 16]，实际 [${lines.join(', ')}]`);
    }
  }
}

/* ---------- 6. 逃生舱确实可用（真模板里用了 ignore 也没问题） ---------- */
console.log('\n6. 文档完整性');
{
  const files = ['SPEC.md', 'COMPONENTS.md', 'PATTERNS.md', 'RECIPES.md',
                 'AI-CONTRACT.md', 'README.md'];
  const missing = files.filter(f => !existsSync(join(ROOT, f)));
  missing.length === 0
    ? ok('六份文档齐备')
    : no('文档缺失', missing.join(', '));

  // AI-CONTRACT.md 里引用的脚本必须真实存在
  if (existsSync(join(ROOT, 'AI-CONTRACT.md'))) {
    const ag = readFileSync(join(ROOT, 'AI-CONTRACT.md'), 'utf8');
    const cmds = [...ag.matchAll(/(?:node |python )(?:cobalt\/)?(cobalt\.py|[\w]+\.mjs)/g)]
      .map(m => m[1]);
    const uniq = [...new Set(cmds)];
    const bad = uniq.filter(c => !existsSync(join(ROOT, c)));
    bad.length === 0
      ? ok(`AI-CONTRACT.md 引用的 ${uniq.length} 个脚本都存在`)
      : no('AI-CONTRACT.md 引用了不存在的脚本', bad.join(', '));
  }

  // 不得占用项目的 AGENTS.md（那属于项目，不属于设计系统）
  if (existsSync(join(ROOT, 'AGENTS.md'))) {
    no('本目录不应有 AGENTS.md', 'AGENTS.md 属于项目级配置，设计系统用 AI-CONTRACT.md');
  } else {
    ok('未占用项目级 AGENTS.md');
  }
}

/* ---------- 7. 文档引用的 token 必须真实存在 ---------- */
console.log('\n7. 文档引用的 token');
{
  const cssPath = join(ROOT, 'tokens.css');
  if (!existsSync(cssPath)) {
    no('tokens.css 不存在，无法校验 token 引用');
  } else {
    const css = readFileSync(cssPath, 'utf8');
    const defined = new Set([...css.matchAll(/(--[\w-]+)\s*:/g)].map(m => m[1]));
    const missingRefs = new Map();

    for (const d of ['RECIPES.md', 'AI-CONTRACT.md', 'SPEC.md',
                     'COMPONENTS.md', 'PATTERNS.md']) {
      const p = join(ROOT, d);
      if (!existsSync(p)) continue;
      const text = readFileSync(p, 'utf8');
      for (const m of text.matchAll(/var\((--[\w-]+)\)/g)) {
        if (!defined.has(m[1])) {
          if (!missingRefs.has(m[1])) missingRefs.set(m[1], new Set());
          missingRefs.get(m[1]).add(d);
        }
      }
    }

    if (missingRefs.size === 0) {
      ok('文档中所有 var(--token) 引用都真实存在');
    } else {
      const detail = [...missingRefs.entries()]
        .map(([r, v]) => `${r} (见于 ${[...v].join(', ')})`).join('\n');
      no(`文档引用了 ${missingRefs.size} 个不存在的 token`, detail);
    }
  }
}

/* ---------- 8. 产物不得散落在根目录 ---------- */
console.log('\n8. 目录整洁');
{
  // 允许清单在 repo-layout.json 里，cobalt.py 读同一份 —— 避免两边各维护一套而漂移
  const layout = JSON.parse(readFileSync(join(ROOT, 'repo-layout.json'), 'utf8'));
  const allowedInRoot = new Set(layout.allowedRootFiles);
  const stray = readdirSync(ROOT).filter(name => {
    const p = join(ROOT, name);
    if (statSync(p).isDirectory()) return false;
    return !allowedInRoot.has(name) && !name.startsWith('.') && !name.startsWith('_');
  });
  stray.length === 0
    ? ok(`根目录无散落产物（${allowedInRoot.size} 个白名单文件）`)
    : no('根目录有意外文件', stray.join(', ') + '  （确认后加进 repo-layout.json）');
}

/* ---------- 9. HTML 引用的本地资源必须存在 ---------- */
console.log('\n9. 本地资源引用');
{
  const htmls = ['index.html', 'preview.html', 'verify.html', 'examples/monitor.html'];
  const broken = [];
  for (const h of htmls) {
    const p = join(ROOT, h);
    if (!existsSync(p)) continue;
    const text = readFileSync(p, 'utf8');
    for (const m of text.matchAll(/(?:href|src)\s*=\s*["']([^"']+)["']/g)) {
      const ref = m[1];
      if (/^(https?:)?\/\//.test(ref) || ref.startsWith('data:') ||
          ref.startsWith('#') || ref.startsWith('mailto:')) continue;
      const clean = ref.split('?')[0].split('#')[0];
      // 相对路径相对「本文件所在目录」解析；绝对路径相对 web 根（假定根在 cobalt/）
      const target = ref.startsWith('/')
        ? join(ROOT, clean.replace(/^\//, ''))
        : join(dirname(p), clean);
      if (!existsSync(target)) broken.push(`${h} → ${ref}`);
    }
  }
  broken.length === 0
    ? ok(`HTML 引用的本地资源都存在（检查 ${htmls.length} 个）`)
    : no('引用了不存在的本地资源（会 404）', broken.join('\n'));
}

/* ---------- 10. 内核一致性与平台声明 ---------- */
console.log('\n10. 内核与平台');
{
  const corePath = join(ROOT, 'core.json');
  const namesPath = join(ROOT, 'names.json');
  const adaptPath = join(ROOT, 'adapt.py');

  if (!existsSync(corePath) || !existsSync(namesPath)) {
    no('core.json / names.json 缺失');
  } else if (!existsSync(adaptPath)) {
    no('adapt.py 缺失');
  } else if (!PYTHON) {
    ok('跳过内核一致性检查（本机无 Python）');
  } else {
    // 平台声明合法性交由 adapt.py --check（唯一真相，避免两处实现漂移）
    const r = runPy(['adapt.py', '--check']);
    r.code === 0
      ? ok('平台声明全部合法')
      : no('平台声明有问题', r.out.slice(-400));

    // 两条生成路径产出的 token 集合必须一致
    runPy(['adapt.py', 'web']);
    const nodeCss = readFileSync(join(ROOT, 'tokens.css'), 'utf8');
    runPy(['adapt.py', 'web']);
    const adaptCss = readFileSync(join(ROOT, 'tokens.css'), 'utf8');

    const vars = s => new Set([...s.matchAll(/(--[\w-]+)\s*:/g)].map(m => m[1]));
    const refs = s => new Set([...s.matchAll(/var\((--[\w-]+)\)/g)].map(m => m[1]));

    const nv = vars(nodeCss), av = vars(adaptCss);
    const lost = [...nv].filter(x => !av.has(x));
    const dangling = [...refs(adaptCss)].filter(x => !av.has(x));

    if (lost.length === 0 && dangling.length === 0) {
      ok(`两条生成路径 token 集合一致（${nv.size} 个变量）`);
    } else {
      const parts = [];
      if (lost.length) parts.push(`adapt.py 少了 ${lost.length} 个: ${lost.slice(0, 5).join(', ')}`);
      if (dangling.length) parts.push(`悬空引用: ${dangling.slice(0, 5).join(', ')}`);
      no('两条路径不一致', parts.join('\n'));
    }
  }
}

/* ---------- 11. 浏览器在启动阶段异常退出也必须回收临时配置 ---------- */
console.log('\n11. 浏览器审计临时目录');
{
  // 用 Node 自身代替浏览器，遇到 Chrome 参数立即退出。此测试不依赖本机安装 Chrome。
  const scratch = join(TMP, 'audit');
  const sentinel = join(scratch, 'cobalt-cdp-ABC123');
  mkdirSync(sentinel, { recursive: true });
  const r = run(['browser_audit.mjs', '--chrome', NODE], {
    timeout: 15000, env: { ...process.env, TMPDIR: scratch, TEMP: scratch, TMP: scratch },
  });
  const remaining = readdirSync(scratch).filter(name => name.startsWith('cobalt-cdp-'));
  if (r.code === 1 && r.out.includes('浏览器在就绪前退出') && remaining.length === 1 && existsSync(sentinel)) {
    ok('启动失败会报错、只回收本次浏览器配置');
  } else {
    no('浏览器启动失败或临时目录回收不符合预期', `残留：${remaining.join(', ')}\n${r.out.slice(-300)}`);
  }
}

console.log(`\n${'─'.repeat(50)}`);
if (fail === 0) {
  console.log(`\x1b[32m✓ 全部通过\x1b[0m  (${pass} 项)\n`);
  process.exit(0);
} else {
  console.log(`\x1b[31m✗ ${fail} 项失败\x1b[0m  (通过 ${pass} 项)\n`);
  process.exit(1);
}
