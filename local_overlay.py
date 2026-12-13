"""Cobalt 本地覆盖层（cobalt-local/）支持。

问题：项目拷走 cobalt/ 后，本地必要的调整（换强调色、加一条项目专属 lint 规则）
会和上游更新冲突——每次更新都要手工重做。

解法：cobalt-local/ 永远不被上游覆盖。cobalt.py / adapt.py / extract_core.py
都从这里读覆盖，然后叠加到基线之上。

约定：
  cobalt-local/tokens.json   局部覆盖 tokens.json（只写要改的键，深合并）
  cobalt-local/rules.json    追加/覆盖/禁用 lint 规则
"""

import json
from pathlib import Path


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
    base = json.loads((root / "tokens.json").read_text(encoding="utf-8"))
    local_path = root / "cobalt-local" / "tokens.json"
    if not local_path.exists():
        return base, False
    try:
        local = json.loads(local_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return base, False
    return deep_merge(base, local), True
