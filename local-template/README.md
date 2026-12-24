# cobalt-local/ —— 你自己的一层

## 为什么需要它

你把这套东西拷进项目后，会立刻遇到两个矛盾：

1. **我需要改点东西**（换强调色、项目有自己的规矩），但下次上游更新会覆盖掉
2. **我踩了个坑**，修好了，但 AI 过一会儿又犯同样的错

`cobalt-local/` 同时解决这两个。

## 放在哪 —— 这一步很容易做错

工具链会按顺序找两个位置，先找到先用：

| 引用方式 | `cobalt-local/` 放在 |
|---|---|
| **直接复制** `cobalt/` 到项目 | `你的项目/cobalt/cobalt-local/` |
| **git submodule** | ⚠️ `你的项目/cobalt-local/`（**子模块外面**） |

**为什么 submodule 必须放外面**：`cobalt/` 是别人的仓库，你在里面放文件，
`git submodule update --remote` 或重新 clone 时就没了。放项目自己目录才安全。

```
你的项目/
├── cobalt/               ← submodule（别人的仓库，随时会被更新）
│   ├── tokens.css
│   ├── components.css
│   └── ...
└── cobalt-local/         ← 你的，上游永远碰不到 ✓
    ├── tokens.json
    └── rules.json
```

（直接复制的方式两个位置都能找到，但**放外面同样更安全**，建议统一放外面。）

`cobalt.py`、`extract_core.py` 启动时会自动叠加 `cobalt-local/` 里的东西。
**没有这个目录也照常工作**——它完全可选。

---

## 用法一：覆盖 token

`cobalt-local/tokens.json` 只写要改的键，会**深合并**到 `tokens.json` 之上：

```json
{
  "light": {
    "accentFillColorDefault": "#0078D4",
    "accentFillColorSecondary": "rgba(0,120,212,0.90)"
  }
}
```

改完重新生成产物：

```bash
python cobalt/extract_core.py
python cobalt/adapt.py web
```

> **这需要工具链在项目里**（submodule 或直接复制 `cobalt/` 目录）。
> 如果项目是 `python cobalt.py init` 装的（只有 `cobalt.css`，没有 `cobalt.py`），
> 这一层不会被读取 —— 换强调色用仓库里的
> `python cobalt.py build --accent '#0078D4'`，再 `python cobalt.py init 你的项目 --update`。

---

## 用法二：加 lint 规则

**这是解决「AI 反复犯同一个错」的关键。**

AI 修完一个 bug 就忘了。但如果你把那个 bug 变成一条规则，它想重犯时 linter 立刻拦住。

`cobalt-local/rules.json`：

```json
{
  "disable": ["page-uses-density-tokens"],

  "rules": [
    {
      "id": "no-raw-px-in-spacing",
      "severity": "warning",
      "message": "本项目不允许写死间距，必须用 var(--space-N)",
      "pattern": "\\b(?:margin|padding)\\s*:\\s*\\d+px"
    }
  ]
}
```

规则格式和 `cobalt/rules.json` 完全一致，字段说明在那个文件的 `$ruleFormat` 里。

### 三种操作

| 想做什么 | 怎么写 |
|---|---|
| **追加**新规则 | `rules` 数组里加一条，`id` 用新的 |
| **覆盖**内置规则 | `rules` 里用相同的 `id` |
| **禁用**内置规则 | `disable: ["rule-id"]`，或规则里加 `"enabled": false` |

### 规则能表达什么

绝大多数"某处不该出现什么"都能用正则表达。常用的字段：

```json
{
  "id": "rule-id",
  "severity": "error",
  "message": "给人看的一句话",
  "hint": "怎么改",
  "pattern": "要匹配的正则",

  "unlessMatch": ["本行也命中这些就跳过"],
  "unlessFile": ["文件名命中则整个文件跳过"],
  "unlessSelector": ["所在 CSS 选择器命中则跳过"],

  "capture": 1,
  "compare": { "op": "gt", "value": 8 },

  "contextLines": 4,
  "contextRequire": "box-shadow"
}
```

**做数值比较**（如"圆角不得超过 8px"）用 `capture` + `compare`：

```json
{
  "id": "no-radius-over-8",
  "pattern": "border-radius\\s*:\\s*(\\d+(?:\\.\\d+)?)px",
  "capture": 1,
  "compare": { "op": "gt", "value": 8, "butLessThan": 999 }
}
```

**要求上下文**（如"outline: none 附近必须有 box-shadow"）用 `contextLines`：

```json
{
  "pattern": "outline\\s*:\\s*(none|0)\\b",
  "contextLines": 4,
  "contextRequire": "box-shadow"
}
```

**整文件检查**（如"有表格就必须有 tabular-nums"）用 `scope: file`：

```json
{
  "scope": "file",
  "when": "<table|.datagrid",
  "require": "tabular-nums"
}
```

---

## 让 AI 也遵守你的本地规则

`cobalt-local/rules.json` 里的规则会和内置规则**一起生效**。AI 跑
`python cobalt/cobalt.py lint` 时，你的规则也会拦住它。

所以流程变成：

```
AI 犯了个错 → 你发现 → 你加一条规则到 cobalt-local/rules.json
                          ↓
              AI 再犯 → lint 报错 → AI 自己改掉
                          ↓
              这个问题从此不会再出现
```

**不需要等我发布新版本。**

---

## 更新上游时怎么不冲突

用 git submodule（推荐）：

```bash
# 首次
git submodule add <cobalt仓库> cobalt

# 更新（拉取我的修复，cobalt-local/ 岿然不动）
git submodule update --remote cobalt
```

因为你所有本地改动都在 `cobalt-local/` 里，而它**不在 submodule 的范围内**
（它是你项目自己的目录），所以更新永远不冲突。

如果不想用 submodule，也可以把 `cobalt/` 整个提交进你的仓库，
更新时只覆盖基线文件（`tokens.json` / `rules.json` / `*.py` / `*.md`），
跳过 `cobalt-local/`。
