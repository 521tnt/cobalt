# 在各技术栈里使用 Cobalt

**核心事实：只需要 CSS 文件，不需要运行时。**

```html
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="components.css">
```

两个文件分工：`tokens.css` 只有变量（颜色/字号/间距/圆角/动效），
`components.css` 才是组件外观。**只引 tokens.css 会得到一堆变量和没有任何样式的元素。**

想只引一个文件：用 `dist/cobalt.css`（`python cobalt.py build` 会把两者拼好）。

两个文件都是纯 CSS，无构建、无依赖、无运行时。
下面所有栈的用法都只是"怎么把这两个文件放进去"。

---

## 纯静态 HTML

```html
<!doctype html>
<html lang="zh-CN" data-density="default">
<head>
  <meta charset="utf-8">
  <link rel="stylesheet" href="/assets/cobalt/tokens.css">
  <link rel="stylesheet" href="/assets/cobalt/components.css">
</head>
<body>
  <button class="cb-btn cb-btn--accent">部署</button>
</body>
</html>
```

把 `tokens.css` 和 `components.css` 复制进项目即可（`RECIPES.md` 里没有 CSS）。

---

## Python

### Django

```python
# settings.py
STATICFILES_DIRS = [BASE_DIR / "static"]
```

```
myapp/
└── static/
    └── cobalt/
        └── tokens.css
        └── components.css
```

```django
{# templates/base.html #}
{% load static %}
<!doctype html>
<html lang="zh-CN"
      data-theme="{{ request.COOKIES.cobalt_theme|default:'' }}"
      data-density="{{ request.COOKIES.cobalt_density|default:'default' }}">
<head>
  <link rel="stylesheet" href="{% static 'cobalt/tokens.css' %}">
  <link rel="stylesheet" href="{% static 'cobalt/components.css' %}">
</head>
```

服务端直接输出属性，**不需要防闪烁脚本**（比 JS 方案更好）。

### Flask

```python
@app.route('/')
def index():
    theme = request.cookies.get('cobalt_theme', '')
    return render_template('index.html', theme=theme)
```

```jinja
<link rel="stylesheet" href="{{ url_for('static', filename='cobalt/tokens.css') }}">
<link rel="stylesheet" href="{{ url_for('static', filename='cobalt/components.css') }}">
```

### FastAPI + Jinja2

```python
from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="static"), name="static")
```

### Streamlit / Gradio

这两个框架的样式封装较强，但可以注入：

```python
import streamlit as st

css = ""
for name in ("cobalt/tokens.css", "cobalt/components.css"):
    with open(name, encoding="utf-8") as f:
        css += f.read()
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# 再用 st.markdown 输出带 cb-* 类的 HTML
```

---

## Go

### html/template

```go
//go:embed static/cobalt/tokens.css
//go:embed static/cobalt/components.css
var staticFS embed.FS

func main() {
    http.Handle("/static/", http.FileServer(http.FS(staticFS)))
}
```

```html
{{define "head"}}
<link rel="stylesheet" href="/static/cobalt/tokens.css">
<link rel="stylesheet" href="/static/cobalt/components.css">
{{end}}

<html data-theme="{{.Theme}}" data-density="{{.Density}}">
```

### Gin / Echo / Fiber

同标准库，静态目录映射即可：

```go
r.Static("/static", "./static")
```

---

## PHP

### Laravel

```php
// resources/views/layouts/app.blade.php
<link rel="stylesheet" href="{{ asset('css/cobalt/tokens.css') }}">
<link rel="stylesheet" href="{{ asset('css/cobalt/components.css') }}">
```

```
public/css/cobalt/tokens.css
public/css/cobalt/components.css
```

配合 Vite 也可以，但**没必要**——纯 CSS 直接放 `public/` 更简单。

### WordPress

```php
// functions.php
function cobalt_enqueue() {
    wp_enqueue_style('cobalt-tokens',
        get_template_directory_uri() . '/assets/cobalt/tokens.css', [], '1.0.0');
    wp_enqueue_style('cobalt-components',
        get_template_directory_uri() . '/assets/cobalt/components.css', [], '1.0.0');
}
add_action('wp_enqueue_scripts', 'cobalt_enqueue');
```

---

## Ruby on Rails

```erb
<%# app/views/layouts/application.html.erb %>
<%= stylesheet_link_tag "cobalt/tokens", "data-turbo-track": "reload" %>
<%= stylesheet_link_tag "cobalt/components", "data-turbo-track": "reload" %>
```

```
app/assets/stylesheets/cobalt/tokens.css
app/assets/stylesheets/cobalt/components.css
```

Rails 的 asset pipeline 会直接处理纯 CSS，无需配置。

---

## C# / .NET

### Razor Pages / MVC

```html
<link rel="stylesheet" href="~/css/cobalt/tokens.css">
<link rel="stylesheet" href="~/css/cobalt/components.css">
```

```
wwwroot/css/cobalt/tokens.css
wwwroot/css/cobalt/components.css
```

### Blazor

```razor
@* wwwroot/index.html 或 _Layout.cshtml *@
<link rel="stylesheet" href="css/cobalt/tokens.css" />
<link rel="stylesheet" href="css/cobalt/components.css" />
```

Blazor 组件里用 `class` 而非内联样式：

```razor
<button class="cb-btn cb-btn--accent" @onclick="Deploy">部署</button>
```

---

## Java

### Spring Boot + Thymeleaf

```html
<link rel="stylesheet" th:href="@{/css/cobalt/tokens.css}">
<link rel="stylesheet" th:href="@{/css/cobalt/components.css}">
```

```
src/main/resources/static/css/cobalt/tokens.css
src/main/resources/static/css/cobalt/components.css
```

### JSP

```jsp
<link rel="stylesheet" href="${pageContext.request.contextPath}/css/cobalt/tokens.css">
<link rel="stylesheet" href="${pageContext.request.contextPath}/css/cobalt/components.css">
```

---

## JavaScript / TypeScript

### 原生 / Vite

```js
import './cobalt/tokens.css'
import './cobalt/components.css'
```

### React

```jsx
import './cobalt/tokens.css'
import './cobalt/components.css'

export function DeployButton({ onClick }) {
  return (
    <button className="cb-btn cb-btn--accent" onClick={onClick}>
      部署
    </button>
  )
}
```

配合 CSS Modules：

```jsx
import styles from './DeployButton.module.css'
// module.css 内部仍然引用 var(--token)，不要写死值
```

### Vue

```vue
<script setup>
import './cobalt/tokens.css'
import './cobalt/components.css'
</script>

<template>
  <button class="cb-btn cb-btn--accent">部署</button>
</template>
```

### Svelte

```svelte
<script>
  import './cobalt/tokens.css'
  import './cobalt/components.css'
</script>

<button class="cb-btn cb-btn--accent">部署</button>
```

### Tailwind

`dist/tailwind.config.js` 由 `tokens.json` 生成，映射到 CSS 变量：

```js
import cobalt from './cobalt/dist/tailwind.config.js'

export default {
  theme: { extend: { ...cobalt.theme.extend } },
  content: ['./src/**/*.{js,ts,jsx,tsx,vue,svelte}'],
}
```

```html
<button class="bg-accent text-accent-on-accent rounded-control h-control px-3">部署</button>
```

> **Tailwind 只映射到 `var(--token)`，不写死色值**——否则主题切换失效。

---

## 桌面 / 移动

### Electron / Tauri

同 Web，两个 CSS 直接引入。窗口背景用 `var(--solid-background-base)`。

### React Native

`tokens.json` 里的值可以直接消费：

```js
import tokens from './cobalt/tokens.json'

export const theme = {
  accent: tokens.light.accentFillColorDefault,
  bg: tokens.light.solidBackgroundFillColorBase,
  text: tokens.light.textFillColorPrimary,
  radius: { control: 4, overlay: 8 },
}
```

注意：RN 不支持 CSS 变量与 `backdrop-filter`，亚克力改用实色 `tokens.light.acrylicBackgroundFillColorBase`。

### Flutter

```dart
// 由 tokens.json 生成的 Dart 常量
class CobaltTokens {
  static const accentDefault = Color(0xFF005FB8);
  static const bgBase = Color(0xFFF3F3F3);
  static const radiusControl = 4.0;
}
```

### 游戏引擎（UE / Unity / Godot）

取 `tokens.json` 的色值，但**放弃阴影与亚克力**（渲染管线不同）。
焦点环改用 2px 实色描边；字号整体放大 1.2 倍（视距更远）。详见 `SPEC.md` §10。

---

## 一句话总结

| 你的栈 | 需要做什么 |
|---|---|
| 任何 Web 栈 | `<link tokens.css>` + `<link components.css>`（或单文件 `dist/cobalt.css`） |
| 需要 Tailwind | 引入 `dist/tailwind.config.js` |
| 需要 Figma | 导入 `dist/figma-variables.json` |
| 原生 / 移动 / 游戏 | 读 `tokens.json` 的色值 |
| **改 token** | 编辑 `tokens.json`，然后**用任意语言**重新生成 |

**没有任何一种情况需要你引入 Node 依赖。**
