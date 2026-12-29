// 可选配方：只增强带有 data-cb-rating 的评分组。值变化后由应用保存。
document.querySelectorAll('.cb-rating[data-cb-rating]').forEach(group => {
  const stars = [...group.children].filter(el => el.matches('button.cb-rating-star'));
  const raw = group.getAttribute('data-cb-rating');
  const max = stars.length;
  if (!max || !/^(0|[1-9]\d*)$/.test(raw || '') || Number(raw) > max ||
      group.classList.contains('cb-rating--readonly') || stars.some(star => star.disabled) ||
      group.dataset.cbRatingReady === 'true' ||
      (!group.getAttribute('aria-label') && !group.getAttribute('aria-labelledby')) ||
      stars.some(star => !star.getAttribute('aria-label') && !star.getAttribute('aria-labelledby'))) return;

  group.dataset.cbRatingReady = 'true';
  group.setAttribute('role', 'radiogroup');
  const valueLabel = group.querySelector(':scope > .cb-rating-value');
  const clearable = group.hasAttribute('data-cb-rating-clear');
  let value = Number(raw);
  let preview = -1;
  let tabStop = value > 0 ? value - 1 : 0;

  // fill 可以是临时预览值；选中状态、Tab 入口与事件值始终跟随已提交的 value。
  function paint(fill = value) {
    group.setAttribute('data-cb-rating', String(value));
    stars.forEach((star, i) => {
      const on = i < fill;
      star.classList.toggle('cb-rating-star--on', on);
      star.setAttribute('role', 'radio');
      star.setAttribute('aria-checked', String(i === value - 1));
      star.tabIndex = i === tabStop ? 0 : -1;
      const icon = star.querySelector('.fluent-icon');
      if (icon) icon.textContent = String.fromCodePoint(on ? 0xE735 : 0xE734);
    });
    if (valueLabel) valueLabel.textContent = value.toFixed(1);
  }

  // 焦点先落在目标星，再派发事件：应用监听器可以移动焦点，不被组件事后抢回。
  function focusStar(next) {
    stars[Math.max(0, next - 1)].focus({ preventScroll: true });
  }

  function select(next) {
    if (next === value) return;
    const previousValue = value;
    value = next;
    tabStop = next > 0 ? next - 1 : 0;
    preview = -1;
    paint();
    group.dispatchEvent(new CustomEvent('cobalt:rating', {
      bubbles: true,
      detail: { value, previousValue, max },
    }));
  }

  group.addEventListener('click', event => {
    if (event.defaultPrevented) return;
    const star = event.target.closest('button.cb-rating-star');
    const index = stars.indexOf(star);
    if (index < 0) return;
    const next = clearable && value === index + 1 ? 0 : index + 1;
    focusStar(next);
    select(next);
  });

  group.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.isComposing || event.altKey ||
        event.ctrlKey || event.metaKey || event.shiftKey) return;
    const star = event.target.closest('button.cb-rating-star');
    const index = stars.indexOf(star);
    if (index < 0) return;
    const rtl = getComputedStyle(group).direction === 'rtl';
    const step = event.key === 'ArrowRight' ? (rtl ? -1 : 1) :
      event.key === 'ArrowLeft' ? (rtl ? 1 : -1) :
        event.key === 'ArrowDown' ? 1 : event.key === 'ArrowUp' ? -1 : 0;
    let next;
    if (step) next = ((index + step + max) % max) + 1;
    else if (event.key === 'Home') next = 1;
    else if (event.key === 'End') next = max;
    else if (clearable && (event.key === 'Delete' || event.key === 'Backspace')) next = 0;
    else return;
    event.preventDefault();
    focusStar(next);
    select(next);
  });

  // 指针只预览颜色与字形，不改 aria-checked、Tab 入口或应用状态。
  group.addEventListener('pointermove', event => {
    if (event.pointerType === 'touch') return;
    const star = event.target.closest('button.cb-rating-star');
    const index = stars.indexOf(star);
    if (index === preview) return;
    preview = index;
    paint(preview >= 0 ? preview + 1 : value);
  });
  group.addEventListener('pointerleave', () => {
    if (preview < 0) return;
    preview = -1;
    paint();
  });

  paint();
});
