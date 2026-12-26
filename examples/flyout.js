// 可选配方：按钮后紧跟单层菜单，按浏览器原有的 Tab 顺序离开。
document.querySelectorAll('.cb-flyout-anchor[data-cb-menu]').forEach(anchor => {
  const button = anchor.querySelector(':scope > button[aria-haspopup="menu"]');
  const menu = anchor.querySelector(':scope > [role="menu"]');
  if (!menu?.id || button?.getAttribute('aria-controls') !== menu.id || anchor.dataset.cbMenu === 'ready') return;
  anchor.dataset.cbMenu = 'ready';

  const blocked = ':disabled, [aria-disabled="true"], [hidden]';
  const usable = item => !item.matches(blocked) && item.getClientRects().length &&
    getComputedStyle(item).visibility === 'visible';
  const choices = () => [...menu.querySelectorAll(':scope > button[role="menuitem"]')].filter(usable);
  function focusItem(target) {
    const current = menu.querySelector('[role="menuitem"][tabindex="0"]');
    if (current && current !== target) current.tabIndex = -1;
    target.tabIndex = 0;
    target.focus();
  }
  function outside(event) {
    if (!anchor.contains(event.target)) close(false);
  }
  function close(restore) {
    if (menu.hidden) return;
    document.removeEventListener('pointerdown', outside, true);
    button.setAttribute('aria-expanded', 'false');
    menu.hidden = true;
    if (restore) button.focus();
  }
  function open(last = false) {
    menu.hidden = false;
    const available = choices();
    if (!available.length) return close(false);
    button.setAttribute('aria-expanded', 'true');
    document.addEventListener('pointerdown', outside, true);
    focusItem(last ? available.at(-1) : available[0]);
  }
  // 指针按下时不让浏览器提前移焦，避免 click 前误关；激活仍由原生 click 处理。
  anchor.addEventListener('pointerdown', event => {
    if (!menu.hidden && event.button === 0) event.preventDefault();
  });
  button.addEventListener('click', () => menu.hidden ? open() : close(true));
  const plain = event => !event.defaultPrevented && !event.isComposing &&
    !event.ctrlKey && !event.altKey && !event.metaKey && !event.shiftKey;
  button.addEventListener('keydown', event => {
    if (!plain(event) || !['ArrowDown', 'ArrowUp'].includes(event.key)) return;
    event.preventDefault();
    open(event.key === 'ArrowUp');
  });
  menu.addEventListener('focusout', event => {
    if (!menu.contains(event.relatedTarget)) close(false);
  });
  menu.addEventListener('keydown', event => {
    if (menu.hidden || !plain(event)) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      event.stopPropagation();
      close(true);
      return;
    }
    // Enter 和空格交给原生按钮，Tab 和 Shift+Tab 不拦截。
    if (!['ArrowDown', 'ArrowUp', 'Home', 'End'].includes(event.key)) return;
    const available = choices();
    if (!available.length) return close(true);
    const index = available.indexOf(document.activeElement);
    const step = event.key === 'ArrowUp' ? -1 : 1;
    const next = event.key === 'Home' ? 0 : event.key === 'End' ? available.length - 1 :
      (index + step + available.length) % available.length;
    event.preventDefault();
    focusItem(available[next]);
  });
  menu.addEventListener('click', event => {
    const item = event.target.closest('[role="menuitem"]');
    if (menu.hidden || item?.parentElement !== menu) return;
    if (!usable(item)) {
      event.preventDefault();
      event.stopImmediatePropagation();
      return;
    }
    close(true);
  }, true);
  button.disabled = false;
});
