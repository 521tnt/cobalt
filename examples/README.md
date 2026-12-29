# 示例

三个可以直接打开的页面。它们存在的意义不是「好看」，是**证明只用类名就能搭出一个完整界面**。

| 文件 | 演示什么 |
|---|---|
| [`dashboard.html`](dashboard.html) | 部署控制台：概览、指标、环境变量三个可切换面板；窄屏导航在内容上方单独滚动 |
| [`tabs.js`](tabs.js) | 预览页与部署控制台共用的可选配方，复制页面时保留相对路径；无需 npm 或框架 |
| [`table-selection.js`](table-selection.js) | [预览页](../preview.html)与[列表页配方](../REFERENCE.md#列表页全貌)共用的本页选择逻辑：跳过禁用行，支持全选、半选、计数与 Esc 清空 |
| [`sortable.js`](sortable.js) | [拖拽排序配方](../REFERENCE.md#拖拽排序)：只拖手柄或直接操作上移和下移按钮，移动后更新位次并发出 `cobalt:reorder` |
| [`flyout.js`](flyout.js) | [单层操作菜单](../REFERENCE.md#单层操作菜单)：方向键跳过禁用项，Tab 自然离开，Esc 返回触发按钮 |
| [`infobar.js`](infobar.js) | [可关闭的提示条](../REFERENCE.md#可关闭的提示条)：关闭后将焦点移到相邻提示或指定目标，触发 `cobalt:dismiss` |
| [`rating.js`](rating.js) | [可交互评分](../REFERENCE.md#可交互评分)：单选语义、方向键与 Home / End、悬停预览、清除并触发 `cobalt:rating` |
| [`calendar.js`](calendar.js) | [可交互日历](../REFERENCE.md#可交互日历)：月份切换、日期选择、禁用日期、键盘导航及 `cobalt:datechange` / `cobalt:monthchange` |
| [`splitter.js`](splitter.js) | [可调整窗格分隔条](../REFERENCE.md#可调整窗格分隔条)：拖动、方向键 8px / Shift 32px、双击复位及 `cobalt:resize` |
| [`settings.html`](settings.html) | 表单页：输入框五态、开关、单选、复选、数字框、标签输入、危险区域 |
| [`monitor.html`](monitor.html) | 单列页面：指标卡、提示条、服务表格 |
| [`task-brief.md`](task-brief.md) | 给 AI 的任务简报模板 |

## 这三个页面的 `<style>` 里有什么

只有**排版** —— 外壳栅格、页面容器、元素间距。判断标准很简单：

> 把 `<style>` 整段删掉，组件看起来应该还是对的，只是不再分栏、不再居中。

三页都没有重写任何一个组件的颜色、圆角、阴影、字号。
`cobalt.py lint` 会拦住"顺手改一下组件样式"的行为 —— 写这三页的时候我自己被拦过一次。

## 它们在 CI 里

`node browser_audit.mjs` 默认打开组件预览和三个应用示例。正常动效下的常规审计：

```
preview.html             组件全集        渲染 40 项 + 行为 335 项
examples/dashboard.html  完整应用外壳    渲染 12 项 + 行为 22 项
examples/settings.html   表单页          渲染 15 项 + 行为 0 项
examples/monitor.html    单列页面        渲染 11 项 + 行为 1 项
```

预览和部署控制台分别另测 390px、640px 的标签键盘导航和两倍文字边界（每页 14 项）。预览页还测强制配色、增强对比度、两倍文字、跨年日历、原生滑块、评分键鼠（12 项）、日历键鼠（9 项）、分隔条键鼠（9 项）、表格选择、排序及菜单键鼠输入（8 项）；设置页另测数字框的两倍文字。提示条关闭与焦点恢复检查覆盖预览（7 项）、控制台和监控（各 4 项）。减少动效时预览页不检查渐隐中间帧，行为断言为 334 项。

常规审计会明确列出缺失组件的跳过项。上述固定样本检查不会在 `--url` 指定的页面上执行。
想拿审计测你自己的页面：

```bash
node browser_audit.mjs --url http://你的页面
```
