// 可选配方：只接管显式标记的横向标签组。放在页面末尾，或用 defer 引入一次。
document.querySelectorAll('[data-cb-tabs][role="tablist"]').forEach(group => {
  const tabs = [...group.querySelectorAll(':scope > button[role="tab"]')];
  const panels = tabs.map(tab => document.getElementById(tab.getAttribute('aria-controls')));
  const enabled = tab => !tab.matches(':disabled, [hidden], [aria-disabled="true"]');
  const initial = tabs.find(tab => enabled(tab) && tab.getAttribute('aria-selected') === 'true') || tabs.find(enabled);
  // 配错引用时不要把别组的面板隐藏，也不要留下半初始化的键盘行为。
  if (!initial || panels.some((panel, i) => !tabs[i].id || panel?.getAttribute('role') !== 'tabpanel' ||
      panel.getAttribute('aria-labelledby') !== tabs[i].id)) return;

  function select(target) {
    tabs.forEach((tab, i) => {
      const active = tab === target;
      tab.setAttribute('aria-selected', String(active));
      tab.tabIndex = active ? 0 : -1;
      panels[i].hidden = !active;
    });
  }

  group.addEventListener('click', event => {
    const tab = event.target.closest('[role="tab"]');
    if (tabs.includes(tab) && enabled(tab)) {
      select(tab);
      tab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    }
  });
  group.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey || event.defaultPrevented) return;
    const { key } = event;
    if (!['Home', 'End', 'ArrowLeft', 'ArrowRight'].includes(key)) return;
    const available = tabs.filter(enabled);
    const index = available.indexOf(event.target);
    if (index < 0) return;
    const last = available.length - 1;
    const forward = (key === 'ArrowRight') !== (getComputedStyle(group).direction === 'rtl');
    const next = key === 'Home' ? 0 : key === 'End' ? last :
      (index + (forward ? 1 : -1) + available.length) % available.length;
    event.preventDefault();
    select(available[next]);
    // 部分可见时 focus() 不一定滚动，宽标签的尾部仍可能被截断。
    available[next].focus({ preventScroll: true });
    available[next].scrollIntoView({ block: 'nearest', inline: 'nearest' });
  });
  select(initial);
});
