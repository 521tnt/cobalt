// 可选配方：只处理当前表格中显式标记且可用的行复选框。排序不改变选择。
document.querySelectorAll('.cb-datagrid[data-cb-selection]').forEach(grid => {
  const all = grid.querySelector(':scope > table > thead [data-cb-all]');
  const bar = grid.querySelector(':scope > .cb-bulkbar');
  const count = bar?.querySelector('[data-cb-count]');
  const clear = bar?.querySelector('[data-cb-clear]');
  if (!all || !count || !clear) return;

  const row = 'input[type="checkbox"][data-cb-row]';
  function sync(check) {
    const boxes = grid.querySelectorAll(`:scope > table > tbody > tr > td > label > ${row}`);
    let enabled = 0, selected = 0;
    for (const box of boxes) {
      const active = box.matches(':enabled');
      if (active) {
        enabled++;
        if (check !== undefined) box.checked = check;
        if (box.checked) selected++;
      }
      // 仅派生视觉标记；不为普通 tr 编造选择语义，也不用父选择器。
      box.closest('tr').toggleAttribute('data-cb-checked', active && box.checked);
    }
    all.disabled = !enabled;
    all.checked = selected > 0 && selected === enabled;
    all.indeterminate = selected > 0 && selected < enabled;
    count.textContent = `已选 ${selected} 项`;
    bar.hidden = selected === 0;
  }

  grid.addEventListener('change', event => {
    if (event.target === all) sync(all.checked);
    else if (event.target.matches(row) && event.target.closest('.cb-datagrid') === grid) sync();
  });
  function cancel() {
    const returnFocus = bar.contains(document.activeElement);
    sync(false);
    if (returnFocus) all.focus();
  }
  clear.addEventListener('click', cancel);
  grid.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || event.defaultPrevented || bar.hidden || event.target.closest('.cb-datagrid') !== grid) return;
    if (event.target !== all && !event.target.matches(row) && !bar.contains(event.target)) return;
    event.preventDefault();
    cancel();
  });
  // reset 事件先于浏览器恢复 checked，等重置完成再读取。
  all.form?.addEventListener('reset', () => requestAnimationFrame(() => sync()));
  sync();
});
