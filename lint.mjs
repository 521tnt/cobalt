#!/usr/bin/env node
/**
 * Cobalt 规范检查器 (linter)
 * ---------------------------------------------------------------
 * 检查代码是否遵守 cobalt/AGENTS.md 中的硬约束。
 * AI 应该在每次写完界面代码后运行它，并根据输出自我修正。
 *
 * 用法：
 *   node cobalt/lint.mjs <路径...>        # 检查文件或目录
 *   node cobalt/lint.mjs src/             # 递归检查目录
 *   node cobalt/lint.mjs --json src/      # JSON 输出（给程序消费）
 *   node cobalt/lint.mjs --fix src/       # 自动修复可修复的问题
 *   node cobalt/lint.mjs --strict src/    # warning 也算失败
 *
 * 退出码：0 = 通过，1 = 有 error（或 strict 下有 warning）
 */

import { readFileSync, writeFileSync, readdirSync, statSync } from 'node:fs';
import { join, extname, relative, resolve } from 'node:path';

/* ==========================================================================
   配置
   ========================================================================== */

const EXTS = new Set(['.css', '.scss', '.less', '.html', '.htm', '.vue', '.svelte', '.jsx', '.tsx', '.js', '.ts', '.astro']);

const SKIP_DIRS = new Set([
  'node_modules', 'dist', 'build', '.git', '.next', '.nuxt', 'coverage',
  'vendor', '__pycache__', '.cache', 'out', '.output', '.svelte-kit',
  '_lint-test'   // 测试夹具，只在显式指定时检查
]);

// 允许硬编码颜色的例外文件（token 定义本身、预览页的演示块）
const COLOR_EXEMPT = [
  /tokens\.(css|json|scss)$/,
  /theme-.*\.json$/,
  /verify\.html$/,
  /build\.mjs$/,
  /lint\.mjs$/
];

/* ==========================================================================
   规则
   ========================================================================== */

const RULES = [
  /* ---------- 颜色 ---------- */
  {
    id: 'no-hardcoded-color',
    severity: 'error',
    message: '硬编码颜色，应改用 token',
    hint: '例如 var(--accent-fill-default) / var(--text-fill-primary)。见 AGENTS.md 硬约束 1',
    test: (line) => {
      // 排除：注释、url()、data-uri、CSS 变量定义本身、var() 内部
      if (/^\s*(\/\/|\/\*|\*)/.test(line)) return null;
      if (/url\(/.test(line)) return null;
      if (/--[\w-]+\s*:/.test(line)) return null;      // 变量定义
      const m = line.match(/#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|hsla?\([^)]*\)/);
      if (!m) return null;
      // 纯数字的 rgba 用于遮罩/阴影是允许的（如 rgba(0,0,0,.3)）
      if (/rgba?\(\s*0\s*,\s*0\s*,\s*0\s*[,)]/.test(m[0])) return null;
      if (/rgba?\(\s*255\s*,\s*255\s*,\s*255\s*[,)]/.test(m[0])) return null;
      return m[0];
    }
  },
  {
    id: 'no-inline-color-style',
    severity: 'error',
    message: '行内 style 设置颜色',
    hint: '改用 class + token。见 AGENTS.md 禁止清单',
    test: (line) => {
      const m = line.match(/style\s*=\s*["'][^"']*(?:color|background)\s*:\s*(?!#?\{)[^"';]+/i);
      if (!m) return null;
      if (/style\s*=\s*["'][^"']*var\(/.test(line)) return null;  // var() 是允许的
      if (/style\s*=\s*["'][^"']*(?:linear-gradient|radial-gradient)/.test(line)) return null; // 演示用渐变
      return m[0].slice(0, 60);
    }
  },

  /* ---------- 动效 ---------- */
  {
    id: 'no-transition-all',
    severity: 'error',
    message: '禁止 transition: all',
    hint: '明确列出属性，例如 transition: background-color var(--duration-faster) var(--curve-easy-ease)。见硬约束 2',
    test: (line) => {
      const m = line.match(/transition\s*:\s*all\b/i);
      return m ? m[0] : null;
    }
  },
  {
    id: 'no-transition-all-tailwind',
    severity: 'error',
    message: '禁止 Tailwind 的 transition-all',
    hint: '用 transition-colors / transition-transform 等具体类',
    test: (line) => {
      const m = line.match(/\btransition-all\b/);
      return m ? m[0] : null;
    }
  },

  /* ---------- 字重 ---------- */
  {
    id: 'no-font-weight-500-700',
    severity: 'error',
    message: '字重只能是 400 或 600',
    hint: 'Cobalt 没有 500 和 700。见硬约束 3',
    test: (line) => {
      if (/^\s*(\/\/|\/\*|\*)/.test(line)) return null;
      const m = line.match(/font-weight\s*:\s*(500|700|800|900|bold|bolder)\b/i);
      return m ? m[0] : null;
    }
  },
  {
    id: 'no-font-weight-500-700-tailwind',
    severity: 'error',
    message: 'Tailwind 字重类只能是 font-normal 或 font-semibold',
    hint: '不用 font-medium / font-bold / font-extrabold',
    test: (line) => {
      const m = line.match(/\bfont-(medium|bold|extrabold|black|light|thin)\b/);
      return m ? m[0] : null;
    }
  },

  /* ---------- 焦点 ---------- */
  {
    id: 'no-outline-none-without-focus-ring',
    severity: 'error',
    message: 'outline: none 必须配 box-shadow 焦点环',
    hint: '写成 outline: none; box-shadow: var(--focus-ring)。见硬约束 4',
    test: (line, ctx) => {
      if (!/outline\s*:\s*(none|0)\b/i.test(line)) return null;
      // 允许：同行或紧邻 3 行内有 box-shadow
      const near = ctx.lines.slice(Math.max(0, ctx.index), ctx.index + 4).join(' ');
      if (/box-shadow/.test(near)) return null;
      return 'outline: none';
    }
  },
  {
    id: 'no-focus-visible-removed-tailwind',
    severity: 'error',
    message: '禁止移除焦点环的 Tailwind 类',
    hint: '用 focus-visible:ring-2 配合 token',
    test: (line) => {
      const m = line.match(/\bfocus(-visible)?:outline-none\b/);
      return m ? m[0] : null;
    }
  },

  /* ---------- 圆角 ---------- */
  {
    id: 'no-radius-over-8',
    severity: 'error',
    message: '圆角不得超过 8px',
    hint: '控件用 var(--corner-control)（4px），浮层用 var(--corner-overlay)（8px）。见硬约束 5',
    test: (line, ctx) => {
      const sel = ctx.block?.selector ?? '';
      // Chip / 头像 / 徽章 / 开关轨道 是文档明确的例外
      if (/(chip|avatar|badge|pill|toggle|switch|dot|ring|radio)/i.test(sel)) return null;
      const m = line.match(/border-radius\s*:\s*(\d+(?:\.\d+)?)px/gi);
      if (!m) return null;
      for (const item of m) {
        const n = parseFloat(item.match(/([\d.]+)px/)[1]);
        if (n > 8 && n < 999) return item;
      }
      return null;
    }
  },
  {
    id: 'no-radius-over-8-tailwind',
    severity: 'error',
    message: 'Tailwind 圆角类不得超过 rounded-lg',
    hint: 'rounded-sm / rounded（4px）/ rounded-lg（8px）。rounded-xl 及以上禁止',
    test: (line) => {
      const m = line.match(/\brounded-(xl|2xl|3xl|full)\b/);
      if (!m) return null;
      if (m[0] === 'rounded-full') return null;  // Chip 和头像允许
      return m[0];
    }
  },
  {
    id: 'no-pill-button',
    severity: 'warning',
    message: '疑似胶囊按钮（border-radius: 999px 或 rounded-full）',
    hint: '只有 Chip 和圆形头像可以用全圆角。按钮必须是 4px',
    test: (line) => {
      if (/border-radius\s*:\s*999px/i.test(line) && /button|btn/i.test(line)) return 'border-radius: 999px';
      return null;
    }
  },

  /* ---------- 尺寸与密度 ---------- */
  {
    id: 'no-hardcoded-control-height',
    severity: 'warning',
    message: '控件高度写死，密度切换会失效',
    hint: '用 var(--control-height) / var(--control-height-sm) / var(--control-height-lg)。见 AGENTS.md 第四节',
    test: (line) => {
      if (/^\s*(\/\/|\/\*|\*)/.test(line)) return null;
      const m = line.match(/(?<!min-|max-)height\s*:\s*(2[048]|32|40)px/i);
      if (!m) return null;
      // 排除明显的图标/圆点尺寸
      if (/width\s*:\s*(2[048]|32|40)px/.test(line)) return null;
      return m[0];
    }
  },

  /* ---------- 阴影 ---------- */
  {
    id: 'no-single-layer-shadow-on-control',
    severity: 'warning',
    message: '疑似单段阴影',
    hint: 'Cobalt 阴影是两段式（大范围柔和 + 2px 贴边）。用 var(--shadow-card) 等 token。见视觉签名 3',
    test: (line) => {
      if (/^\s*(\/\/|\/\*|\*)/.test(line)) return null;
      const m = line.match(/box-shadow\s*:\s*([^;]+);/i);
      if (!m) return null;
      const val = m[1].trim();
      if (val === 'none' || val.startsWith('var(') || val.includes('inset')) return null;
      // 环（halo / focus ring）：x=0 y=0 blur=0 spread>0。
      // 它不是投影，是「描边」效果 —— 时间线激活点的光晕就是这种。
      // 两段式阴影的规则针对的是控件投影，不该管到环。
      if (/^0\s+0\s+0(?:px)?\s+\d/.test(val.trim())) return null;
      // 两段式 = 至少两个逗号分隔的阴影，或含 "0 0 2px"
      const parts = val.split(/,(?![^(]*\))/);
      if (parts.length >= 2) return null;
      if (/0\s+0\s+2px/.test(val)) return null;
      return val.slice(0, 60);
    }
  },
  {
    id: 'no-shadow-on-button',
    severity: 'error',
    message: '按钮不得有阴影',
    hint: '控件一律无阴影，只有 e3 以上浮层才有。见视觉签名 4',
    test: (line, ctx) => {
      if (!/box-shadow\s*:/i.test(line)) return null;
      if (/var\(--focus-ring\)/.test(line)) return null;   // 焦点环是允许的
      const sel = ctx.block?.selector ?? '';
      if (!/(^|[\s,>+~])\.?(btn|button)[\w-]*(?=[\s,:{]|$)/i.test(sel)) return null;
      if (/:focus/.test(sel)) return null;
      return 'box-shadow on button';
    }
  },

  /* ---------- 图标 ---------- */
  {
    id: 'no-hardcoded-icon-color',
    severity: 'warning',
    message: '图标颜色应跟随 currentColor',
    hint: '不要给 svg/icon 写死 color，让它继承父级',
    test: (line) => {
      if (/currentColor/.test(line)) return null;
      const m = line.match(/(?:^|\s)(?:fill|stroke)\s*:\s*#[0-9a-fA-F]{3,8}/);
      return m ? m[0].trim() : null;
    }
  },

  /* ---------- 状态完整性（整文件检查） ---------- */
  {
    id: 'interactive-needs-focus',
    severity: 'warning',
    scope: 'file',
    message: '交互元素缺少焦点样式',
    hint: '每个可交互组件都需要 :focus-visible 样式（box-shadow: var(--focus-ring)）。见硬约束 10',
    checkFile: (content, file) => {
      // 只检查含按钮样式的 CSS 文件
      const hasButton = /\.(btn|button)[\w-]*\s*\{/.test(content);
      if (!hasButton) return null;
      const hasFocus = /:focus-visible|:focus\b/.test(content);
      if (hasFocus) return null;
      return `${file}: 定义了按钮样式但没有 :focus-visible`;
    }
  },
  {
    id: 'interactive-needs-disabled',
    severity: 'warning',
    scope: 'file',
    message: '交互元素缺少禁用态',
    hint: '五态齐全：Rest / Hover / Pressed / Focus / Disabled。见硬约束 10',
    checkFile: (content, file) => {
      const hasButton = /\.(btn|button)[\w-]*\s*\{/.test(content);
      if (!hasButton) return null;
      const hasDisabled = /:disabled|\[disabled\]|\[aria-disabled/.test(content);
      if (hasDisabled) return null;
      return `${file}: 定义了按钮样式但没有 :disabled`;
    }
  },

  /* ---------- 输入框聚焦签名 ---------- */
  {
    id: 'textbox-focus-only-bottom-border',
    severity: 'error',
    message: '输入框聚焦应只改底边，不要四边描边',
    hint: '聚焦时只有底边变 2px 强调色 + 背景变亮，其余三边不动。见硬约束 7',
    test: (line, ctx) => {
      const sel = ctx.block?.selector ?? '';
      // 必须落在输入框的聚焦块里
      if (!/(input|textbox|textarea|select|searchbox|combobox)[\w-]*\s*:focus/.test(sel)) return null;
      // 只看本行的声明部分（单行块时整行含选择器，不能直接匹配）
      const decl = ctx.block?.decl ?? line;
      // 只改 border-bottom-* 是合规的
      if (/border-bottom/.test(decl)) return null;
      // 改四边 border-color 或 border: 是违规的
      const m = decl.match(/^\s*border(?:-color|-width)?\s*:/i);
      if (!m) return null;
      if (/border\s*:\s*(none|0)/i.test(decl)) return null;
      return m[0].trim();
    }
  },

  /* ---------- 表格数字对齐 ---------- */
  {
    id: 'table-numeric-alignment',
    severity: 'info',
    scope: 'file',
    message: '表格建议显式声明数字列对齐',
    hint: '数字列右对齐 + font-variant-numeric: tabular-nums。见硬约束 9',
    checkFile: (content, file) => {
      if (!/<table|<thead|<td/.test(content) && !/\.datagrid|\.table/.test(content)) return null;
      // .cb-num 由组件库提供右对齐 + tabular-nums，用了它也算合规 ——
      // 页面不该为了过检查再抄一遍字体特性。
      if (/tabular-nums|cb-num/.test(content)) return null;
      return `${file}: 有表格但没找到 tabular-nums`;
    }
  },

  /* ---------- 密度变量 ---------- */
  {
    id: 'page-uses-density-tokens',
    severity: 'info',
    scope: 'file',
    message: '页面未使用密度 token',
    hint: '页面内边距用 var(--density-page-padding)，字号用 var(--density-font-size)',
    checkFile: (content, file) => {
      if (!/\.(html|vue|svelte|jsx|tsx)$/.test(file)) return null;
      if (content.length < 2000) return null;  // 小文件跳过
      // 用了库里的布局原语也算 —— cb-page / cb-row / cb-stack / cb-grid /
      // cb-toolbar 内部本来就消费 --density-* token，页面不用再抄一遍。
      if (/--density-/.test(content) ||
          /\bcb-(page|row|stack|grid|toolbar)\b/.test(content)) return null;
      return `${file}: 未使用任何 --density-* token，密度切换可能失效`;
    }
  }
];

/* ==========================================================================
   块感知：计算每一行所属的 CSS 选择器
   --------------------------------------------------------------------------
   单纯向上看 N 行会误判（比如 .card 的阴影被当成 .btn 的）。
   这里做一次轻量扫描，为每行记录它所在规则的"选择器链"。
   ========================================================================== */

function computeBlockContext(lines) {
  const ctx = new Array(lines.length).fill(null);
  const stack = [];     // 未闭合块的选择器栈
  let pending = [];     // 块外累积的选择器片段（支持多行选择器）

  for (let i = 0; i < lines.length; i++) {
    const clean = lines[i]
      .replace(/\/\*[\s\S]*?\*\//g, ' ')
      .replace(/\/\/.*$/, ' ');

    let rest = clean;
    let lineSelector = stack.length ? stack[stack.length - 1] : null;
    // 单行块（.a:focus { color: red }）会在同一行开块又闭块，
    // 结束时 stack 已弹出、lineSelector 被重置为 null。
    // 记录本行开过的第一个块，优先用它。
    let openedThisLine = null;

    let guard = 0;
    while (guard++ < 60) {
      const open = rest.indexOf('{');
      const close = rest.indexOf('}');
      if (open === -1 && close === -1) break;

      if (open !== -1 && (close === -1 || open < close)) {
        // 开块：选择器 = 之前累积的片段 + 本行 { 之前的内容
        const before = rest.slice(0, open).trim();
        const sel = [...pending, before]
          .filter(Boolean).join(' ')
          .replace(/\s+/g, ' ').trim();
        pending = [];
        stack.push(sel || null);
        lineSelector = sel || null;   // 开块这一行归属新选择器
        if (openedThisLine === null) openedThisLine = sel || null;
        rest = rest.slice(open + 1);
      } else {
        stack.pop();
        lineSelector = stack.length ? stack[stack.length - 1] : null;
        rest = rest.slice(close + 1);
      }
    }

    // 只在块外收集候选选择器文本；排除 } ; 等非选择器字符
    if (stack.length === 0) {
      const t = rest.trim();
      if (t && !/[{};]/.test(t)) {
        pending.push(t);
        if (pending.length > 6) pending.shift();
      }
    }

    ctx[i] = {
      selector: openedThisLine ?? lineSelector,
      depth: stack.length,
      // 本行的"声明部分"：单行块（.a { color: red }）取 { 之后的内容，
      // 否则就是整行。规则若用 ^ 锚定声明，必须用这个而不是整行。
      decl: (() => {
        const brace = clean.lastIndexOf('{');
        return brace === -1 ? clean : clean.slice(brace + 1);
      })()
    };
  }

  return ctx;
}

/* ==========================================================================
   忽略指令
   --------------------------------------------------------------------------
   cobalt-ignore-next-line     忽略下一行的所有规则
   cobalt-ignore-next-line <rule-id>  只忽略指定规则
   cobalt-ignore               忽略本行
   cobalt-ignore-file          忽略整个文件（慎用，需在 code review 说明理由）
   ========================================================================== */

function buildIgnoreMap(lines) {
  const map = new Map();   // lineIndex -> Set<ruleId> | 'all'
  const fileWide = [];
  let active = null;       // 区间忽略：{ from, rules:Set }

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    if (/cobalt-ignore-file\b/.test(line)) {
      const m = line.match(/cobalt-ignore-file\s+([\w-]+)/);
      fileWide.push(m ? m[1] : 'all');
      continue;
    }

    // 区间开始：cobalt-ignore-start [rule1 rule2]
    const startM = line.match(/cobalt-ignore-start\s*(.*)$/);
    if (startM) {
      const rules = new Set((startM[1].match(/[\w-]+/g) || []));
      active = { from: i, rules: rules.size ? rules : new Set(['all']) };
      continue;
    }

    // 区间结束
    if (/cobalt-ignore-end\b/.test(line)) {
      if (active) {
        for (let j = active.from; j <= i; j++) {
          if (!map.has(j)) map.set(j, new Set());
          for (const r of active.rules) map.get(j).add(r);
        }
        active = null;
      }
      continue;
    }

    const nextMatch = line.match(/cobalt-ignore-next-line\s*(?:--)?\s*([\w-]+)?/);
    if (nextMatch) {
      const target = i + 1;
      const rule = nextMatch[1];
      if (!map.has(target)) map.set(target, new Set());
      map.get(target).add(rule || 'all');
      continue;
    }

    const sameMatch = line.match(/cobalt-ignore\s*(?:--)?\s*([\w-]+)?/);
    if (sameMatch && !/cobalt-ignore-next-line/.test(line)) {
      const rule = sameMatch[1];
      if (!map.has(i)) map.set(i, new Set());
      map.get(i).add(rule || 'all');
    }
  }

  // 未闭合的区间：延伸到文件末尾
  if (active) {
    for (let j = active.from; j < lines.length; j++) {
      if (!map.has(j)) map.set(j, new Set());
      for (const r of active.rules) map.get(j).add(r);
    }
  }

  return { map, fileWide };
}

function isIgnored(ignoreInfo, lineIndex, ruleId) {
  if (ignoreInfo.fileWide.includes('all') || ignoreInfo.fileWide.includes(ruleId)) return true;
  const set = ignoreInfo.map.get(lineIndex);
  if (!set) return false;
  return set.has('all') || set.has(ruleId);
}

/* ==========================================================================
   扫描
   ========================================================================== */

function walk(target, out = []) {
  const st = statSync(target);
  if (st.isDirectory()) {
    for (const name of readdirSync(target)) {
      if (SKIP_DIRS.has(name)) continue;
      walk(join(target, name), out);
    }
  } else if (EXTS.has(extname(target).toLowerCase())) {
    out.push(target);
  }
  return out;
}

function isColorExempt(file) {
  return COLOR_EXEMPT.some(re => re.test(file));
}

/* ==========================================================================
   注释剥离
   --------------------------------------------------------------------------
   规则拿到的是**去掉注释后**的行。

   起因：我在 CSS 里写了这么一句注释解释设计意图 ——
       /* 容器型输入：内部 input 是 outline:none，焦点环必须由容器提供 * /
   lint 把注释里的 "outline:none" 当成了真声明，报了两个假违规。

   同类问题之前出现过一次：CSS 注释里的 `.cb-skel-*` 被当成真实类名。

   **注释是写给人看的，不应该触发任何规则。**
   ========================================================================== */
function stripComments(lines) {
  const out = [];
  let inBlock = false;
  for (const line of lines) {
    let s = "";
    let i = 0;
    while (i < line.length) {
      if (inBlock) {
        const e = line.indexOf("*/", i);
        if (e === -1) { i = line.length; break; }
        i = e + 2;
        inBlock = false;
      } else {
        const b = line.indexOf("/*", i);
        if (b === -1) { s += line.slice(i); i = line.length; break; }
        s += line.slice(i, b);
        i = b + 2;
        inBlock = true;
      }
    }
    out.push(s);
  }
  return out;
}

function lintFile(file) {
  const raw = readFileSync(file, 'utf8');
  const lines = raw.split(/\r?\n/);
  // 规则看剥离注释后的内容；忽略指令本身写在注释里，所以 ignore 用原始行
  const code = stripComments(lines);
  const issues = [];
  const colorExempt = isColorExempt(file);
  const blocks = computeBlockContext(code);
  const ignore = buildIgnoreMap(lines);

  // 逐行规则
  for (const rule of RULES) {
    if (rule.scope === 'file') continue;
    if (rule.id === 'no-hardcoded-color' && colorExempt) continue;
    if (rule.id === 'no-inline-color-style' && colorExempt) continue;

    for (let i = 0; i < lines.length; i++) {
      if (isIgnored(ignore, i, rule.id)) continue;
      const line = code[i];
      let hit;
      try {
        hit = rule.test(line, { lines: code, index: i, file, block: blocks[i] });
      } catch { hit = null; }
      if (hit) {
        issues.push({
          file, line: i + 1, col: (line.indexOf(hit) + 1) || 1,
          rule: rule.id, severity: rule.severity,
          message: rule.message, hint: rule.hint,
          snippet: line.trim().slice(0, 120)
        });
      }
    }
  }

  // 整文件规则
  if (!ignore.fileWide.includes('all')) {
    for (const rule of RULES) {
      if (rule.scope !== 'file') continue;
      if (ignore.fileWide.includes(rule.id)) continue;
      let hit;
      try { hit = rule.checkFile(raw, file); } catch { hit = null; }
      if (hit) {
        issues.push({
          file, line: 1, col: 1,
          rule: rule.id, severity: rule.severity,
          message: rule.message, hint: rule.hint,
          snippet: hit.slice(0, 160)
        });
      }
    }
  }

  return issues;
}

/* ==========================================================================
   自动修复
   ========================================================================== */

function autofix(file) {
  let raw = readFileSync(file, 'utf8');
  const before = raw;
  const colorExempt = isColorExempt(file);

  if (!colorExempt) {
    // transition: all → 显式的常见属性
    raw = raw.replace(
      /transition\s*:\s*all\b([^;]*)/gi,
      'transition: background-color var(--duration-faster) var(--curve-easy-ease), border-color var(--duration-faster) var(--curve-ease-ease), color var(--duration-faster) var(--curve-easy-ease)$1'
    );
  }

  // font-weight 500 → 600，700 → 600
  raw = raw.replace(/font-weight\s*:\s*(?:500|700|800|900|bold|bolder)\b/gi, 'font-weight: 600');

  if (raw !== before) {
    writeFileSync(file, raw, 'utf8');
    return true;
  }
  return false;
}

/* ==========================================================================
   主流程
   ========================================================================== */

const argv = process.argv.slice(2);
const JSON_OUT = argv.includes('--json');
const FIX = argv.includes('--fix');
const STRICT = argv.includes('--strict');
const targets = argv.filter(a => !a.startsWith('--'));

if (targets.length === 0) {
  console.error('用法: node cobalt/lint.mjs <路径...> [--json] [--fix] [--strict]');
  console.error('例如: node cobalt/lint.mjs src/');
  process.exit(2);
}

const files = [];
for (const t of targets) {
  try {
    const abs = resolve(t);
    files.push(...walk(abs));
  } catch (e) {
    console.error(`跳过 ${t}: ${e.message}`);
  }
}

if (files.length === 0) {
  console.error('没有找到可检查的文件');
  process.exit(2);
}

if (FIX) {
  let n = 0;
  for (const f of files) if (autofix(f)) n++;
  if (!JSON_OUT) console.log(`已自动修复 ${n} 个文件\n`);
}

let all = [];
for (const f of files) all.push(...lintFile(f));

const counts = { error: 0, warning: 0, info: 0 };
for (const i of all) counts[i.severity]++;

if (JSON_OUT) {
  console.log(JSON.stringify({
    files: files.length,
    counts,
    issues: all
  }, null, 2));
} else {
  const root = process.cwd();
  const byFile = new Map();
  for (const i of all) {
    const rel = relative(root, i.file) || i.file;
    if (!byFile.has(rel)) byFile.set(rel, []);
    byFile.get(rel).push(i);
  }

  const ICON = { error: '✗', warning: '!', info: 'i' };

  for (const [file, issues] of byFile) {
    const errs = issues.filter(i => i.severity === 'error').length;
    const warns = issues.filter(i => i.severity === 'warning').length;
    console.log(`\n${file}  ${errs ? `\x1b[31m${errs} error\x1b[0m` : ''}${errs && warns ? ' ' : ''}${warns ? `\x1b[33m${warns} warning\x1b[0m` : ''}`);
    for (const i of issues.sort((a, b) => a.line - b.line)) {
      const color = i.severity === 'error' ? '\x1b[31m' : i.severity === 'warning' ? '\x1b[33m' : '\x1b[36m';
      console.log(`  ${color}${ICON[i.severity]}\x1b[0m ${i.line}:${i.col}  ${i.message}`);
      console.log(`     \x1b[2m${i.snippet}\x1b[0m`);
      if (i.hint) console.log(`     \x1b[2m→ ${i.hint}\x1b[0m`);
    }
  }

  console.log('');
  console.log(`检查 ${files.length} 个文件`);
  console.log(
    `  \x1b[31m${counts.error} error\x1b[0m   ` +
    `\x1b[33m${counts.warning} warning\x1b[0m   ` +
    `\x1b[36m${counts.info} info\x1b[0m`
  );
}

const failed = counts.error > 0 || (STRICT && counts.warning > 0);
if (!JSON_OUT) {
  console.log(failed ? '\n\x1b[31m✗ 未通过\x1b[0m' : '\n\x1b[32m✓ 通过\x1b[0m');
}
process.exit(failed ? 1 : 0);
