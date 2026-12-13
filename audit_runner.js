/* Cobalt · 一键审计 runner
 *
 * 用法：在任意页面加一行
 *   <script src="audit_runner.js" defer></script>
 * 然后访问 page.html?audit
 *
 * 它会从**自己所在的目录**加载 audit_render.js 和 audit_behavior.js，
 * 所以放在哪个目录都行，示例页、你自己的项目页都能用。
 *
 * 为什么不用 cobalt.py 跑：Python 驱动不了浏览器。
 * 与其做一个假的「统一入口」，不如让验证本身一行就可达。
 */
(function () {
  if (!new URLSearchParams(location.search).has('audit')) return;

  // 用当前 script 的 src 推出审计脚本所在目录
  const self = document.currentScript;
  const base = self && self.src ? self.src.replace(/[^/]*$/, '') : '';

  function panel() {
    const box = document.createElement('div');
    box.id = 'cobaltAuditPanel';
    box.style.cssText = [
      'position:fixed', 'right:16px', 'bottom:16px', 'z-index:9999',
      'min-width:260px', 'max-width:420px', 'max-height:60vh', 'overflow:auto',
      'padding:12px 16px', 'border-radius:8px',
      'background:var(--solid-background-base, #fff)',
      'border:1px solid var(--control-stroke-default, #ccc)',
      'box-shadow:0 8px 24px rgba(0,0,0,.18)',
      'font:12px/1.6 ui-monospace, monospace', 'white-space:pre-wrap',
      'color:var(--text-fill-primary, #111)',
    ].join(';');
    box.textContent = '审计运行中…';
    document.body.appendChild(box);
    return box;
  }

  function load(file) {
    return new Promise((res, rej) => {
      const s = document.createElement('script');
      s.src = base + file + '?t=' + Date.now();
      s.onload = res;
      s.onerror = () => rej(new Error('加载失败 ' + file));
      document.head.appendChild(s);
    });
  }

  async function waitFor(key, ms) {
    const deadline = Date.now() + ms;
    while (Date.now() < deadline) {
      if (window[key]) return window[key];
      // 后台标签页里 setTimeout 会被节流到 1s，所以用 200ms 轮询多试几次
      await new Promise((r) => setTimeout(r, 200));
    }
    return window[key] || null;
  }

  async function run() {
    const box = panel();
    const out = [];
    let failed = 0;

    for (const [label, file, key] of [
      ['渲染', 'audit_render.js', '__cobaltAudit'],
      ['行为', 'audit_behavior.js', '__cobaltBehavior'],
    ]) {
      try {
        delete window[key];
        await load(file);
        // script.onload 只代表文件加载完；里面是 async IIFE，
        // 结果要等它自己跑完才挂到 window 上。
        const r = await waitFor(key, 60000);
        if (!r) { out.push(`${label}：60 秒内没有返回结果`); failed++; continue; }

        out.push(`${label}：${r.fails.length ? '✗' : '✓'} ${r.total - r.fails.length}/${r.total}`);
        if (r.fails.length) {
          failed += r.fails.length;
          out.push('  ' + r.fails.slice(0, 5).join('\n  '));
        }
        if (r.skips && r.skips.length) {
          out.push(`  ⚠ 跳过 ${r.skips.length} 项：` + r.skips.slice(0, 4).join('、')
            + (r.skips.length > 4 ? ' …' : ''));
        }
      } catch (err) {
        out.push(`${label}：${err && err.message ? err.message : err}`);
        failed++;
      }
    }

    out.unshift(failed ? `✗ ${failed} 项失败` : '✓ 全部通过');
    box.textContent = out.join('\n');
    box.style.borderColor = failed
      ? 'var(--system-critical, #c42b1c)'
      : 'var(--system-success, #0f7b0f)';
    window.__cobaltAuditAll = { failed, text: out.join('\n') };
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', run);
  } else {
    run();
  }
})();
