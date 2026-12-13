"""Cobalt 本地覆盖层（cobalt-local/）支持。

问题：项目引用 cobalt/ 后，本地必要的调整（换强调色、加项目专属 lint 规则）
会和上游更新冲突——每次更新都要手工重做。

解法：cobalt-local/ 永远不被上游覆盖。工具链从这里读覆盖，叠加到基线之上。

查找顺序（两处都支持，先找到先用）：
  1. <cobalt>/cobalt-local/          直接复制 cobalt/ 时用这个
  2. <cobalt>/../cobalt-local/       submodule 时用这个 ← 关键

第 2 条很重要：如果用 git submodule，cobalt/ 是别人的仓库，
在里面放东西会在 update --remote 或重新 clone 时丢失。
放在 submodule 外面（项目自己的目录）才安全。

约定：
  cobalt-local/tokens.json   局部覆盖 tokens.json（只写要改的键，深合并）
  cobalt-local/rules.json    追加/覆盖/禁用 lint 规则
"""

import json
from pathlib import Path


def find_local_dir(root: Path):
    """返回第一个存在的 cobalt-local 目录，没有则 None。"""
    candidates = [
        root / "cobalt-local",              # 直接复制场景
        root.parent / "cobalt-local",       # submodule 场景（项目自己的目录）
    ]
    for c in candidates:
        if c.is_dir():
            return c
    return None


def deep_merge(base, override):
    """深合并：override 里的 dict 递归合并，其余类型直接替换。"""
    if not isinstance(base, dict) or not isinstance(override, dict):
        return override
    out = dict(base)
    for k, v in override.items():
        if k.startswith("$") and k in out:
            continue  # 不覆盖说明性字段
        if k in out and isinstance(out[k], dict) and isinstance(v, dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_tokens_with_local(root: Path) -> tuple:
    """返回 (合并后的 tokens, 是否用了本地覆盖)。"""
    base = json.loads((root / "tokens.json").read_text(encoding="utf-8-sig"))
    d = find_local_dir(root)
    if d is None:
        return base, False
    p = d / "tokens.json"
    if not p.exists():
        return base, False
    try:
        local = json.loads(p.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        return base, False
    return deep_merge(base, local), True
