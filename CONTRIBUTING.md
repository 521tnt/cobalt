# 贡献指南

> **这份文档是写给 AI 和人类共同看的。**
> 如果你是 AI，被要求「改进 Cobalt」，从这里开始，按 §5 的流程走。

---

## 1. 先理解这个仓库是什么

Cobalt 是**一个组件库**，被多个项目通过 git submodule 或直接复制引用。

这意味着：**你改的一行 CSS，可能同时影响十几个项目的线上界面。**

所以这里比普通仓库多两道门禁：**公共 API 快照** 和 **全套自检**。

---

## 2. 三条铁律

### 铁律一：`cb-*` 类名和 `--*` 变量名是契约

一旦发布，别人就在用。改名、删除 = 所有下游项目瞬间坏掉。

`api.snapshot.json` 记录了全部公共名字。你改动后如果没更新快照，测试会失败。

如果你**确实**要改名，那是一次 **major 版本**，必须：
1. 升 `tokens.json` 的 `$version` 主版本号
2. 在 `CHANGELOG.md` 里写「BREAKING: xxx 改名为 yyy」
3. 在 PR 描述里明确说明

### 铁律二：组件样式只能存在于 `components.css`

不要在任何 `.md` 文档里写组件 CSS，也不要在示例页里重写 `.cb-*`。

两套定义必然漂移 —— 这是这个仓库历史上犯过的错（`RECIPES.md` 曾有 545 行重复的组件 CSS，已删除）。

自检会检查这一点。

### 铁律三：改完必须跑自检，全绿才能提交

```bash
python cobalt.py test
```

111 项检查，任何一项红都不许提交。CI 会再跑一遍。

---

## 3. 四种改动场景

### A. 修一个视觉 bug（最常见）

比如「危险按钮悬停时看不见」。改 `components.css`：

```css
/* 危险按钮必须显式定义 hover/active。
   否则 .cb-btn:hover（优先级 0,2,0）会盖掉 .cb-btn--danger（0,1,0），
   背景被换成半透明的 control-fill-secondary，配浅色文字会几乎看不见。 */
.cb-btn--danger:hover  { background: var(--system-critical-hover); }
.cb-btn--danger:active { background: var(--system-critical-active); }
```

如果需要的颜色 token 不存在，**先在 `tokens.json` 里加**，然后：

```bash
python extract_core.py
python adapt.py web
python cobalt.py test
```

版本：**patch**（1.0.0 → 1.0.1）

### B. 加一个新组件

1. 在 `components.css` 里按现有分节写（类名统一 `cb-` 前缀，只用 `var(--token)`）
2. 状态按 `SPEC.md` §4.2 的分类表实现 —— 按钮类五态齐全，输入类没有 Pressed，
   只读展示只有 Rest / Focus。**不是所有控件都要五态。**
3. 在 `COMPONENTS.md` 里补一条说明（含 HTML 结构）
4. 加到 `preview.html` 里能看到
5. 跑自检

版本：**minor**（1.0.0 → 1.1.0）

### C. 改 token 值

只改 `tokens.json`，然后重新生成。**不要手改 `tokens.css`**（它是产物）。

版本：通常 **patch**；如果是整体换色板，**minor**

### D. 加一个新平台适配

见 `PLATFORMS.md` §3。加 `platform/xxx.json` + `adapt.py` 里一个生成器函数。

版本：**minor**

---

## 4. 不要做的事

| ❌ | 为什么 |
|---|---|
| 改 `.cb-*` 类名 | 破坏所有下游。见铁律一 |
| 在文档里写组件 CSS | 制造第二份真相。见铁律二 |
| 手改 `tokens.css` / `core.json` | 它们是产物，下次生成会被覆盖 |
| 用 `filter: brightness()` 做悬停 | 不可控，会破坏对比度（历史上踩过） |
| 在 `components.css` 里硬编码颜色 | 自检会失败 |
| 引入 npm 依赖 | Cobalt 的原则是零依赖 |
| 在仓库根加 `AGENTS.md` | 那会污染引用它的下游项目 |
| 裸写 `subprocess.run(...)` 不加超时 | 卡死的子进程会永远等下去，CI 上表现为「跑很久然后被取消」，什么也说明不了。用 `run_cmd()`，默认 120 秒超时 |
| `transition: all` / `:has()` / 裸通配 `*` / `filter:` / `will-change` | 性能守则，检查 63 禁止（`> *` 这种直接子元素除外） |

---

## 5. 提交流程（AI 照这个走）

```bash
# 1. 拿到代码
git clone <repo> cobalt && cd cobalt

# 2. 改之前先确认基线是绿的
python cobalt.py test

# 3. 做改动（见 §3 的场景）

# 4. 按 §3 更新 tokens.json 的 $version、VERSION 和 CHANGELOG（含索引）

# 5. 重新生成产物、参考文档和带版本号的快照，核对公开名字没有意外变化
python cobalt.py build
python gen_reference.py
python cobalt.py api --update

# 6. 全量验证（含正常 / 减少动效下的系统配色和两倍文字浏览器检查）
python cobalt.py verify

# 7. 提交
git add -A
git commit -m "fix(button): 危险按钮补齐 hover/active，修复悬停不可见"
git push origin <你的分支>
```

然后开 PR。**CI 会跑同一套检查**，红了不会合并。

提交信息用约定式：`fix(...)` / `feat(...)` / `docs(...)` / `BREAKING CHANGE: ...`

---

## 6. 在下游项目里发现问题怎么办

**这是最容易做错的地方。** 两种路径，选错会造成「每个项目各自打补丁、永远合不回来」。

### 路径 A：只对你这个项目成立 → 放 `cobalt-local/`

比如「我们项目的表格必须 14px 字号」——那是项目偏好，不是通用缺陷。

```bash
cp -r local-template cobalt-local
```

往 `cobalt-local/` 里写覆盖。**这个目录永远不会被上游更新覆盖**，也不需要 PR。

### 路径 B：对所有人都是缺陷 → 提 PR

比如「危险按钮悬停后看不见」——那是组件库的 bug，所有项目都会遇到。

走 §5 的流程提 PR。修完之后，所有项目 `git submodule update --remote` 就都好了。

**判断标准**：如果这个改动会让另一个不相关的项目也变好 → 路径 B。

---

## 7. 什么 PR 会被拒

- 自检没全绿
- 改了 API 但没升版本 / 没写 CHANGELOG
- 在文档里加了组件 CSS
- 组件库出现硬编码颜色
- 为了让测试通过而修改测试（而不是修实现）
- 加了 `cobalt-ignore` 却没写理由

---

## 8. 仓库结构速查

```
components.css     ★ 组件外观。改动最频繁的地方
tokens.css         产物（由 tokens.json 生成，别手改）
tokens.json        唯一事实来源：色值/字号/间距/动效
names.json         命名映射（WinUI 名 → 中立键名）
rules.json         lint 规则（数据驱动）
api.snapshot.json  ★ 公共 API 契约，改动后要 --update
cobalt.py          工具链：test / lint / build / api / rules
extract_core.py    产物：core.json（跨平台内核）
adapt.py           产物：各平台输出
smoke.py           运行时体检（资源可达、类名存在）
preview.html       所有组件的可视化预览
examples/          用法示例（零手写样式的完整页面）
```

---

## 9. 自检包含什么

跑 `python cobalt.py test`，111 项。

省事版：`python cobalt.py verify` —— 一次跑完自检 + 规范检查 + Node 交叉验证
+ 浏览器审计（4 个页面）。缺工具会跳过并写出来，不算静默通过。
改一个组件时只想看相关的几条：`python cobalt.py test --only 文档`
（`--only` 只过滤输出、不跳过执行，所以项数会变但耗时不变）。
卡在哪一段：`python cobalt.py test --timing`。

浏览器审计与 Node 交叉检查使用系统临时目录。修改浏览器启动或退出流程时，分别验证正常退出、启动失败、页面断言失败；确认只回收本次创建的配置，不影响同目录下其他运行的文件。指定 `--keep` 时失败截图应仍可读取。启动失败回归不依赖安装浏览器。

- token 完整性、亮暗对称、间距 4 倍数、圆角上限
- 产物与源同步（`tokens.css` ↔ `tokens.json`）
- 组件库：括号平衡、变量可解析、零硬编码、关键组件齐备
- **示例页零手写组件外观**
- linter 能抓到故意写坏的代码（不漏报）
- `cobalt-ignore` 行为正确
- 文档里每个 `var(--token)` 都真实存在
- **公共 API 与快照一致**
- `cobalt-local/` 覆盖机制
- 非 Web 平台产物（色彩空间往返无损、降级都有理由）
- 所有 HTML 引用的资源存在、所有类名有定义

---

## 10. 许可证

贡献即同意以本仓库的许可证（见 `LICENSE`）发布。
