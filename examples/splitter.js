// 可选配方：只增强带 data-cb-splitter 的分隔条。
// 约定：同一 flex 容器只放一个分隔条；前一个兄弟是受控窗格，后一个兄弟必须已经可伸缩
// （flex-grow > 0、flex-shrink > 0、min-width:0、max-width:none）。
// 不满足约定时保持静态，不修改任何窗格。
document.querySelectorAll('.cb-splitter[data-cb-splitter]').forEach(splitter => {
  if (splitter.dataset.cbSplitterReady === 'true') return;
  if (!splitter.getAttribute('aria-label') && !splitter.getAttribute('aria-labelledby')) return;

  const parent = splitter.parentElement;
  const start = splitter.previousElementSibling;
  const end = splitter.nextElementSibling;
  if (!parent || !start || !end) return;

  // 一个容器里出现多个可拖动分隔条时，简单的两栏算法无法同时维护三栏；留给嵌套 flex。
  const splitters = Array.from(parent.children).filter(child =>
    child.matches('.cb-splitter[data-cb-splitter]'));
  if (splitters.length !== 1) return;

  const parentStyle = getComputedStyle(parent);
  const flexDirection = parentStyle.flexDirection;
  if (!/^(inline-)?flex$/.test(parentStyle.display) ||
      (flexDirection !== 'row' && flexDirection !== 'row-reverse') ||
      parentStyle.flexWrap !== 'nowrap') return;

  // 只接管 start 的尺寸；end 必须由页面自己声明为可伸缩，避免把固定宽度的右栏悄悄改掉。
  const endStyle = getComputedStyle(end);
  if (!(Number.parseFloat(endStyle.flexGrow) > 0) ||
      !(Number.parseFloat(endStyle.flexShrink) > 0) ||
      endStyle.minWidth !== '0px' || endStyle.maxWidth !== 'none') return;

  const numberOr = (value, fallback) => {
    const parsed = Number.parseFloat(value);
    return Number.isFinite(parsed) ? parsed : fallback;
  };
  const strictNumber = value => {
    if (typeof value !== 'string' || value.trim() === '') return null;
    const match = /^\d+(?:\.\d+)?(?:px)?$/i.exec(value.trim());
    if (!match) return null;
    const parsed = Number.parseFloat(match[0]);
    return Number.isFinite(parsed) ? parsed : null;
  };

  const style = getComputedStyle(splitter);
  let min = Math.max(0, strictNumber(splitter.dataset.cbSplitterMin) ??
    numberOr(style.getPropertyValue('--pane-min'), 240));
  let max = Math.max(0, strictNumber(splitter.dataset.cbSplitterMax) ??
    numberOr(style.getPropertyValue('--pane-max'), 480));
  if (min > max) [min, max] = [max, min];

  const startStyle = getComputedStyle(start);
  const measured = start.getBoundingClientRect().width;
  const basis = numberOr(startStyle.flexBasis, 0);
  const cssWidth = numberOr(startStyle.width, 0);
  // 隐藏的窗格测不到 rect 宽度，退回 flex-basis / width，避免首次打开时把它改成 320。
  const currentWidth = Math.round(measured > 0 ? measured : (basis > 0 ? basis : (cssWidth > 0 ? cssWidth : 0)));
  const requested = strictNumber(splitter.dataset.cbSplitter);
  let defaultWidth;
  if (requested !== null) {
    defaultWidth = Math.round(Math.min(max, Math.max(min, requested)));
  } else if (currentWidth > 0) {
    // 省略或非法值：保留页面当前宽度；若它超出配置范围，扩展范围来包含它，而不是在加载时跳变。
    defaultWidth = currentWidth;
    min = Math.min(min, currentWidth);
    max = Math.max(max, currentWidth);
  } else {
    defaultWidth = Math.round(Math.min(max, Math.max(min, 320)));
  }

  splitter.dataset.cbSplitterReady = 'true';
  splitter.setAttribute('role', 'separator');
  splitter.setAttribute('aria-orientation', 'vertical');
  splitter.setAttribute('aria-valuemin', String(min));
  splitter.setAttribute('aria-valuemax', String(max));
  splitter.tabIndex = 0;

  // start 的尺寸完全由脚本维护，确保 aria-valuenow 与实际宽度一致。
  start.style.boxSizing = 'border-box';
  start.style.minWidth = '0';
  start.style.maxWidth = 'none';

  // 每次事件读取方向：运行期切 dir 后不需要重新初始化。
  const startOnRight = () => {
    const current = getComputedStyle(parent);
    return (current.direction === 'rtl') !== (current.flexDirection === 'row-reverse');
  };
  let width = defaultWidth;
  let drag = null;

  const paint = () => {
    start.style.flex = `0 0 ${width}px`;
    splitter.setAttribute('aria-valuenow', String(width));
  };
  const emit = previous => {
    splitter.dispatchEvent(new CustomEvent('cobalt:resize', {
      bubbles: true,
      detail: { width, previousWidth: previous, min, max },
    }));
  };
  const resize = next => {
    if (!Number.isFinite(next)) return false;
    const target = Math.round(Math.min(max, Math.max(min, next)));
    if (target === width) return false;
    width = target;
    paint();
    return true;
  };

  splitter.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.isComposing || event.altKey ||
        event.ctrlKey || event.metaKey || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    const step = (event.key === 'ArrowRight' ? 1 : -1) *
      (startOnRight() ? -1 : 1) * (event.shiftKey ? 32 : 8);
    event.preventDefault();
    const previous = width;
    if (resize(width + step)) emit(previous);
  });

  splitter.addEventListener('dblclick', event => {
    if (event.defaultPrevented) return;
    event.preventDefault();
    const previous = width;
    if (resize(defaultWidth)) emit(previous);
  });

  const move = event => {
    if (!drag || event.pointerId !== drag.id) return;
    const delta = (event.clientX - drag.x) * (drag.rtl ? -1 : 1);
    resize(drag.width + delta);
  };
  const finish = (event, commit) => {
    if (!drag || (event.pointerId !== undefined && event.pointerId !== drag.id)) return;
    const { id, width: previous, userSelect } = drag;
    const changed = width !== previous;
    drag = null;
    if (!commit) {
      width = previous;
      paint();
    }
    splitter.classList.remove('cb-splitter--active');
    document.body.style.userSelect = userSelect;
    window.removeEventListener('pointermove', move);
    window.removeEventListener('pointerup', onUp);
    window.removeEventListener('pointercancel', onCancel);
    window.removeEventListener('blur', onCancel);
    try {
      splitter.releasePointerCapture(id);
    } catch {
      // 合成事件或浏览器已释放捕获时无需处理。
    }
    if (commit && changed) emit(previous);
  };
  const onUp = event => finish(event, true);
  const onCancel = event => finish(event, false);
  const onLostCapture = event => {
    if (drag && event.pointerId === drag.id) finish(event, false);
  };

  splitter.addEventListener('pointerdown', event => {
    if (event.button !== 0 || drag) return;
    splitter.focus({ preventScroll: true });
    drag = {
      id: event.pointerId,
      x: event.clientX,
      width,
      rtl: startOnRight(),
      userSelect: document.body.style.userSelect,
    };
    splitter.classList.add('cb-splitter--active');
    document.body.style.userSelect = 'none';
    try {
      splitter.setPointerCapture(event.pointerId);
    } catch {
      // 合成事件没有活跃指针；window 监听仍能完成拖动。
    }
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', onUp);
    window.addEventListener('pointercancel', onCancel);
    window.addEventListener('blur', onCancel);
  });
  splitter.addEventListener('lostpointercapture', onLostCapture);

  paint();
});
