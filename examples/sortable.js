// 可选配方：固定条目的有序列表。没有脚本时仍能阅读原始顺序。
document.querySelectorAll('ol[data-cb-sortable]').forEach(list => {
  // 先检查整组，避免重复加载或某一项结构不完整时出现半成品控件。
  const initial = [...list.children];
  if (!initial.length || list.querySelector('[data-cb-move]') || initial.some(item =>
    !item.matches('li.cb-list-item') || !item.querySelector('.cb-drag-handle') ||
    !item.querySelector('.cb-name') || !item.querySelector('.cb-meta'))) return;

  const status = document.createElement('span');
  status.className = 'sr-only';
  status.setAttribute('role', 'status');
  list.after(status);
  const name = item => item.querySelector('.cb-name').textContent.trim();
  const itemOf = target => {
    const item = target.closest('.cb-list-item');
    return item?.parentElement === list ? item : null;
  };

  initial.forEach((item, index) => {
    item.querySelector('.cb-drag-handle').draggable = true;
    const actions = document.createElement('span');
    actions.className = 'cb-row';
    for (const [direction, label] of [['up', '上移'], ['down', '下移']]) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'cb-btn cb-btn--subtle';
      button.dataset.cbMove = direction;
      button.textContent = label;
      button.setAttribute('aria-label', `${label} ${name(item)}`);
      actions.append(button);
    }
    item.append(actions);
    update(item, index);
  });

  function update(item, index) {
    item.querySelector('.cb-meta').textContent = `第 ${index + 1} 位`;
    // 保留刚到达边界的按钮焦点，防止连续按键时方向反转。
    item.querySelector('[data-cb-move="up"]').setAttribute('aria-disabled', String(index === 0));
    item.querySelector('[data-cb-move="down"]').setAttribute('aria-disabled', String(index === list.children.length - 1));
  }

  function move(item, before, button) {
    if (before === item || before === item.nextElementSibling) return;
    const rows = list.children;
    const from = Array.prototype.indexOf.call(rows, item);
    list.insertBefore(item, before);
    const to = Array.prototype.indexOf.call(rows, item);
    for (let i = Math.min(from, to); i <= Math.max(from, to); i++) update(rows[i], i);
    button?.focus();
    status.textContent = `${name(item)} 已移至第 ${to + 1} 位，共 ${rows.length} 项`;
    list.dispatchEvent(new CustomEvent('cobalt:reorder', { bubbles: true, detail: { item, from, to } }));
  }
  list.addEventListener('click', event => {
    const button = event.target.closest('button[data-cb-move]');
    const item = itemOf(event.target);
    if (!button || !item || button.getAttribute('aria-disabled') === 'true') return;
    const up = button.dataset.cbMove === 'up';
    const neighbor = up ? item.previousElementSibling : item.nextElementSibling;
    if (neighbor) move(item, up ? neighbor : neighbor.nextElementSibling, button);
  });

  let source = null, marked = null;
  function clearMark() {
    marked?.removeAttribute('data-cb-drop');
    marked = null;
  }
  function finish() {
    clearMark();
    source?.classList.remove('cb-list-item--dragging');
    source = null;
  }
  list.addEventListener('dragstart', event => {
    if (!event.target.matches('.cb-drag-handle') || !event.dataTransfer) return;
    source = itemOf(event.target);
    if (!source) return;
    event.dataTransfer.effectAllowed = 'move';
    event.dataTransfer.setData('text/plain', '');
    source.classList.add('cb-list-item--dragging');
  });
  // 经过行时只标记落点，不重排 DOM；取消、拖出或放回原处无需回滚。
  list.addEventListener('dragover', event => {
    if (!source) return;
    const target = itemOf(event.target);
    if (!target || target === source) return clearMark();
    event.preventDefault();
    const rect = target.getBoundingClientRect();
    const side = event.clientY < rect.top + rect.height / 2 ? 'before' : 'after';
    if (marked === target && marked.dataset.cbDrop === side) return;
    clearMark();
    marked = target;
    marked.dataset.cbDrop = side;
  });
  list.addEventListener('dragleave', event => {
    if (marked && !marked.contains(event.relatedTarget)) clearMark();
  });
  list.addEventListener('drop', event => {
    if (!source) return;
    event.preventDefault();
    const item = source, target = marked;
    const after = target?.dataset.cbDrop === 'after';
    finish();
    if (target && target === itemOf(event.target)) move(item, after ? target.nextElementSibling : target);
  });
  list.addEventListener('dragend', finish);
});
