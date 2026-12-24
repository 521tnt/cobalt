# 示例

三个可以直接打开的页面。它们存在的意义不是「好看」，是**证明只用类名就能搭出一个完整界面**。

| 文件 | 演示什么 |
|---|---|
| [`dashboard.html`](dashboard.html) | 完整应用外壳：导航窗格、命令栏、标签栏、指标卡、数据表格、键值侧栏 |
| [`settings.html`](settings.html) | 表单页：输入框五态、开关、单选、复选、数字框、标签输入、危险区域 |
| [`monitor.html`](monitor.html) | 单列页面：指标卡、提示条、服务表格 |
| [`task-brief.md`](task-brief.md) | 给 AI 的任务简报模板 |

## 这三个页面的 `<style>` 里有什么

只有**排版** —— 外壳栅格、页面容器、元素间距。判断标准很简单：

> 把 `<style>` 整段删掉，组件看起来应该还是对的，只是不再分栏、不再居中。

三页都没有重写任何一个组件的颜色、圆角、阴影、字号。
`cobalt.py lint` 会拦住"顺手改一下组件样式"的行为 —— 写这三页的时候我自己被拦过一次。

## 它们在 CI 里

`node browser_audit.mjs` 默认会打开这三个页面：

```
preview.html             组件全集        渲染 31 项 + 行为 162 项
examples/dashboard.html  完整应用外壳    渲染 12 项 + 行为 1 项
examples/settings.html   表单页          渲染 15 项 + 行为 0 项
examples/monitor.html    单列页面        渲染 11 项 + 行为 1 项
```

页面里没有的组件会被跳过，跳过多少会明确写出来。
想拿审计测你自己的页面：

```bash
node browser_audit.mjs --url http://你的页面
```
