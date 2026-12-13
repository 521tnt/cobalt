"""公共 API 快照：把所有对外承诺的类名和变量名固定下来。

为什么需要它：
  一旦别人用了 .cb-btn，这个类名就是**契约**。改名 = 所有下游项目瞬间坏掉。
  但 AI 改代码时不会有这个意识 —— 它只看到「更合理的命名」。

机制：
  api.snapshot.json 记录当前所有公共类名/变量名。
  任何人改动后跑测试，若快照对不上 → 失败，逼他显式确认：
      python cobalt.py api --update
  并且 CONTRIBUTING 要求：快照变了就必须升版本号 + 写 CHANGELOG。
"""

import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent
SNAPSHOT = ROOT / "api.snapshot.json"


def collect() -> dict:
    """从产物里提取公共 API。"""
    comp = (ROOT / "components.css").read_text(encoding="utf-8-sig")
    toks = (ROOT / "tokens.css").read_text(encoding="utf-8-sig")

    comp_nc = re.sub(r"/\*.*?\*/", "", comp, flags=re.S)

    classes = sorted(set(re.findall(r"\.(cb-[a-zA-Z0-9_-]+)", comp_nc)))
    # 变体（--xxx）：改了不影响基础用法，但也是契约
    variants = sorted({c for c in classes if "--" in c})
    # 基础类（不含变体）。注意这包含子元素（cb-name 等），不是"组件数"
    base_classes = sorted({c for c in classes if "--" not in c})

    variables = sorted(set(re.findall(r"(--[a-z0-9-]+)\s*:", toks)))
    attrs = sorted(set(
        re.findall(r"\[(data-(?:theme|density))", comp + toks)
    ))

    return {
        "$comment": (
            "公共 API 快照。这些名字是契约 —— 改名会破坏所有下游项目。"
            "改动后必须：1) python cobalt.py api --update  2) 升版本号  3) 写 CHANGELOG"
        ),
        "version": __import__("json").loads(
            (ROOT / "tokens.json").read_text(encoding="utf-8-sig"))["$version"],
        "cssVariables": variables,
        "baseClasses": base_classes,
        "variants": variants,
        "attributes": attrs,
        "counts": {
            "cssVariables": len(variables),
            "baseClasses": len(base_classes),
            "variants": len(variants),
        },
    }


def write_snapshot():
    data = collect()
    SNAPSHOT.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8", newline="\n")
    print(f"✓ api.snapshot.json 已更新")
    print(f"  变量 {data['counts']['cssVariables']} / 基础类 {data['counts']['baseClasses']} "
          f"/ 变体 {data['counts']['variants']}")
    print(f"  版本 {data['version']}")


def check() -> tuple:
    """返回 (是否一致, 差异说明列表)。"""
    if not SNAPSHOT.exists():
        return False, ["api.snapshot.json 不存在 —— 运行 python cobalt.py api --update"]

    old = json.loads(SNAPSHOT.read_text(encoding="utf-8-sig"))
    new = collect()

    diffs = []
    for key in ("cssVariables", "baseClasses", "variants"):
        o, n = set(old.get(key, [])), set(new.get(key, []))
        removed = sorted(o - n)
        added = sorted(n - o)
        for r in removed:
            diffs.append(f"删除 {key}: {r}  ← 破坏性！下游会坏")
        for a in added:
            diffs.append(f"新增 {key}: {a}")

    return (not diffs), diffs


if __name__ == "__main__":
    if "--update" in sys.argv:
        write_snapshot()
        sys.exit(0)
    ok, diffs = check()
    if ok:
        print("✓ 公共 API 与快照一致")
        sys.exit(0)
    print("✗ 公共 API 与快照不一致：")
    for d in diffs[:30]:
        print("   " + d)
    if len(diffs) > 30:
        print(f"   … 还有 {len(diffs) - 30} 条")
    print("\n如果这是有意改动：python cobalt.py api --update")
    sys.exit(1)
