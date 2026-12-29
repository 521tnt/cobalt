// 可选配方：只增强带有 data-cb-calendar 的日历。日期用 YYYY-MM-DD。
document.querySelectorAll('.cb-calendar[data-cb-calendar]').forEach(calendar => {
  const head = calendar.querySelector(':scope > .cb-calendar-head');
  const grid = calendar.querySelector(':scope > .cb-calendar-grid');
  const title = head?.querySelector(':scope > .cb-calendar-title');
  const prev = head?.querySelector(':scope > [data-cb-calendar-nav="prev"]');
  const next = head?.querySelector(':scope > [data-cb-calendar-nav="next"]');
  if (!head || !grid || !title || !prev || !next || calendar.dataset.cbCalendarReady === 'true' ||
      (!calendar.getAttribute('aria-label') && !calendar.getAttribute('aria-labelledby'))) return;

  const DAY = 86400000;
  const pad = n => String(n).padStart(2, '0');
  const iso = (y, m, d) => `${String(y).padStart(4, '0')}-${pad(m)}-${pad(d)}`;
  const parse = value => {
    const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(value || '');
    if (!match) return null;
    const [y, m, d] = match.slice(1).map(Number);
    const time = Date.UTC(y, m - 1, d);
    const date = new Date(time);
    if (y < 1000 || date.getUTCFullYear() !== y || date.getUTCMonth() !== m - 1 || date.getUTCDate() !== d) return null;
    return { y, m, d, time, key: iso(y, m, d) };
  };
  const localToday = () => {
    const now = new Date();
    return iso(now.getFullYear(), now.getMonth() + 1, now.getDate());
  };

  const rawSelected = calendar.getAttribute('data-cb-calendar') || '';
  const selectedStart = parse(rawSelected);
  const today = parse(calendar.getAttribute('data-cb-calendar-today'))?.key || localToday();
  const todayDate = parse(today);
  const disabled = new Set((calendar.getAttribute('data-cb-calendar-disabled') || '')
    .split(/\s+/).filter(Boolean).map(parse).filter(Boolean).map(date => date.key));
  let selected = selectedStart?.key || null;
  if (selected && disabled.has(selected)) selected = null;
  calendar.setAttribute('data-cb-calendar', selected || '');

  const daysInMonth = (y, m) => new Date(Date.UTC(y, m, 0)).getUTCDate();
  const addDays = (key, delta) => {
    const date = new Date(parse(key).time + delta * DAY);
    return iso(date.getUTCFullYear(), date.getUTCMonth() + 1, date.getUTCDate());
  };
  const firstEnabled = (y, m) => {
    for (let d = 1; d <= daysInMonth(y, m); d++) {
      const key = iso(y, m, d);
      if (!disabled.has(key)) return key;
    }
    return null;
  };
  const findEnabled = (key, direction) => {
    let current = key;
    for (let i = 0; i < 366; i++) {
      if (!disabled.has(current)) return current;
      current = addDays(current, direction);
    }
    return null;
  };
  const enabledInMonth = (y, m, day, direction) => {
    const last = daysInMonth(y, m);
    for (let d = day; d >= 1 && d <= last; d += direction) {
      const key = iso(y, m, d);
      if (!disabled.has(key)) return key;
    }
    for (let d = day - direction; d >= 1 && d <= last; d -= direction) {
      const key = iso(y, m, d);
      if (!disabled.has(key)) return key;
    }
    return null;
  };
  const scanEnabled = (startKey, endKey, direction) => {
    for (let key = startKey; direction > 0 ? key <= endKey : key >= endKey; key = addDays(key, direction)) {
      if (!disabled.has(key)) return key;
    }
    return null;
  };

  const start = selectedStart || parse(today);
  let viewYear = start.y;
  let viewMonth = start.m;
  let tabStop = selected || (todayDate.y === viewYear && todayDate.m === viewMonth && !disabled.has(today)
    ? today : firstEnabled(viewYear, viewMonth));

  const emit = (type, detail) => calendar.dispatchEvent(new CustomEvent(type, { bubbles: true, detail }));
  const focusDay = key => {
    const button = [...grid.children].find(day => day.dataset.cbDate === key);
    if (button && !button.disabled) button.focus({ preventScroll: true });
  };
  const setTabStop = key => {
    tabStop = key;
    for (const button of grid.children) {
      button.tabIndex = button.dataset.cbDate === key && !button.disabled ? 0 : -1;
    }
  };

  function render() {
    title.textContent = `${viewYear} 年 ${viewMonth} 月`;
    const first = Date.UTC(viewYear, viewMonth - 1, 1);
    const offset = (new Date(first).getUTCDay() + 6) % 7;
    const total = Math.ceil((offset + daysInMonth(viewYear, viewMonth)) / 7) * 7;
    const fragment = document.createDocumentFragment();
    for (let i = 0; i < total; i++) {
      const date = new Date(first + (i - offset) * DAY);
      const y = date.getUTCFullYear(), m = date.getUTCMonth() + 1, d = date.getUTCDate();
      const key = iso(y, m, d);
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'cb-calendar-day' +
        (m !== viewMonth ? ' cb-calendar-day--outside' : '') +
        (key === today ? ' cb-calendar-day--today' : '') +
        (key === selected ? ' cb-calendar-day--selected' : '');
      button.dataset.cbDate = key;
      button.textContent = String(d);
      button.setAttribute('aria-label', `${y}年${m}月${d}日`);
      button.setAttribute('aria-pressed', String(key === selected));
      if (key === today) button.setAttribute('aria-current', 'date');
      if (disabled.has(key)) button.disabled = true;
      button.tabIndex = key === tabStop && !button.disabled ? 0 : -1;
      fragment.appendChild(button);
    }
    grid.replaceChildren(fragment);
  }

  function showMonth(year, month) {
    const date = new Date(Date.UTC(year, month - 1, 1));
    const y = date.getUTCFullYear(), m = date.getUTCMonth() + 1;
    const selectedDate = parse(selected);
    const target = selectedDate && selectedDate.y === y && selectedDate.m === m
      ? selected
      : (todayDate.y === y && todayDate.m === m && !disabled.has(today) ? today : firstEnabled(y, m));
    const changed = y !== viewYear || m !== viewMonth;
    viewYear = y;
    viewMonth = m;
    tabStop = target;
    render();
    if (changed) emit('cobalt:monthchange', { year: y, month: m });
  }

  function chooseDate(key) {
    const date = parse(key);
    if (!date || disabled.has(key)) return;
    const previousValue = selected;
    const changedMonth = date.y !== viewYear || date.m !== viewMonth;
    const changedValue = selected !== key;
    viewYear = date.y;
    viewMonth = date.m;
    tabStop = key;
    if (changedValue) {
      selected = key;
      calendar.setAttribute('data-cb-calendar', key);
    }
    render();
    focusDay(key);
    if (changedMonth) emit('cobalt:monthchange', { year: viewYear, month: viewMonth });
    if (changedValue) emit('cobalt:datechange', { value: key, previousValue });
  }

  prev.addEventListener('click', () => showMonth(viewYear, viewMonth - 1));
  next.addEventListener('click', () => showMonth(viewYear, viewMonth + 1));
  grid.addEventListener('click', event => {
    if (event.defaultPrevented) return;
    const button = event.target.closest('button.cb-calendar-day');
    if (button && button.parentElement === grid && !button.disabled) chooseDate(button.dataset.cbDate);
  });
  grid.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.isComposing || event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.shiftKey && event.key !== 'PageUp' && event.key !== 'PageDown') return;
    const button = event.target.closest('button.cb-calendar-day');
    if (!button || button.parentElement !== grid) return;
    const current = parse(button.dataset.cbDate);
    if (!current) return;
    let target = null;
    if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(event.key)) {
      const rtl = getComputedStyle(grid).direction === 'rtl';
      const delta = event.key === 'ArrowUp' ? -7 : event.key === 'ArrowDown' ? 7 :
        event.key === 'ArrowLeft' ? (rtl ? 1 : -1) : (rtl ? -1 : 1);
      target = findEnabled(addDays(current.key, delta), delta < 0 ? -1 : 1);
    } else if (event.key === 'Home' || event.key === 'End') {
      const weekday = (new Date(current.time).getUTCDay() + 6) % 7;
      const weekStart = addDays(current.key, -weekday);
      const weekEnd = addDays(current.key, 6 - weekday);
      target = event.key === 'Home'
        ? scanEnabled(weekStart, weekEnd, 1)
        : scanEnabled(weekEnd, weekStart, -1);
    } else if (event.key === 'PageUp' || event.key === 'PageDown') {
      const months = (event.key === 'PageDown' ? 1 : -1) * (event.shiftKey ? 12 : 1);
      const date = new Date(Date.UTC(current.y, current.m - 1 + months, 1));
      const y = date.getUTCFullYear(), m = date.getUTCMonth() + 1;
      target = enabledInMonth(y, m, Math.min(current.d, daysInMonth(y, m)), months > 0 ? 1 : -1);
    } else return;
    if (!target) return;
    event.preventDefault();
    const nextDate = parse(target);
    if (nextDate.y !== viewYear || nextDate.m !== viewMonth) {
      viewYear = nextDate.y;
      viewMonth = nextDate.m;
      tabStop = target;
      render();
      focusDay(target);
      emit('cobalt:monthchange', { year: viewYear, month: viewMonth });
    } else {
      setTabStop(target);
      focusDay(target);
    }
  });

  calendar.setAttribute('role', 'group');
  if (!title.hasAttribute('aria-live')) title.setAttribute('aria-live', 'polite');
  calendar.dataset.cbCalendarReady = 'true';
  render();
});
