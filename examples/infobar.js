// 可选配方：关闭按钮不属于播报区域。未加载脚本时只展示消息。
document.querySelectorAll('.cb-infobar[data-cb-dismiss]').forEach(bar => {
  const button = bar.querySelector(':scope > button.cb-close');
  if (!button || !button.hidden) return;
  button.hidden = false;
  button.addEventListener('click', () => {
    if (bar.hidden) return;
    const restore = bar.contains(document.activeElement);
    bar.hidden = true;
    bar.dispatchEvent(new CustomEvent('cobalt:dismiss', { bubbles: true }));
    if (!restore || (document.activeElement !== document.body && !bar.contains(document.activeElement))) return;
    // 仅在同一组中寻找相邻提示，不跨区域抢走焦点。
    for (const direction of ['nextElementSibling', 'previousElementSibling']) {
      for (let el = bar[direction]; el; el = el[direction]) {
        if (!el.matches('.cb-infobar[data-cb-dismiss]')) break;
        const next = el.querySelector(':scope > button.cb-close:enabled:not([hidden])');
        if (next?.getClientRects().length) {
          next.focus();
          if (document.activeElement === next) return;
        }
      }
    }
    document.getElementById(bar.dataset.cbDismiss)?.focus();
  });
});
