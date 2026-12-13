## 改了什么

<!-- 一句话。例：危险按钮补齐 hover/active，修复悬停不可见 -->

## 类型

- [ ] PATCH —— 修视觉缺陷 / 调值 / 改文档
- [ ] MINOR —— 新增组件 / 变体 / token / 平台
- [ ] MAJOR —— 重命名或删除公共类名/变量（**会破坏所有下游**）

## 检查清单

- [ ] `python cobalt.py test` 全绿
- [ ] 如果动了公共 API：已 `python cobalt.py api --update`
- [ ] 已升 `VERSION` 和 `tokens.json` 的 `$version`（且两者一致）
- [ ] 已在 `CHANGELOG.md` 加了对应版本的一节
- [ ] 新增组件已加进 `preview.html`
- [ ] 组件样式**只**写在 `components.css`（没有在文档里重复定义）

## 如果是 MAJOR

<!-- 说明：为什么非改不可？有没有别名能兼容旧名字？下游怎么迁移？ -->

## 说明

<!-- 任何需要 reviewer 知道的事。踩过的坑、做过的取舍。 -->
