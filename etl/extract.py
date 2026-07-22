"""Extract 阶段：从模拟数据源抽取原始记录。

实际项目中可替换为数据库、API 或文件读取等真实数据源。
"""

from typing import Any, Dict, List

# 模拟数据源
RAW_SOURCE: List[Dict[str, Any]] = [
    {"user_id": 1, "name": "Alice", "age": 30, "city": "Beijing", "active": "true"},
    {"user_id": 2, "name": "Bob", "age": 25, "city": "Shanghai", "active": "false"},
    {"user_id": 3, "name": "Charlie", "age": None, "city": "Shenzhen", "active": "true"},
    {"user_id": 4, "name": "", "age": 28, "city": "Hangzhou", "active": "true"},
    {"user_id": 5, "name": "Diana", "age": 35, "city": "", "active": "true"},
]


def extract() -> List[Dict[str, Any]]:
    """从数据源抽取原始记录，返回浅拷贝以避免污染源数据。"""
    return [dict(row) for row in RAW_SOURCE]


if __name__ == "__main__":
    rows = extract()
    print(f"[extract] 抽取到 {len(rows)} 条原始记录")
    for r in rows:
        print(r)
