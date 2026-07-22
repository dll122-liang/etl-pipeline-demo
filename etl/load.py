"""Load 阶段：将转换后的数据写入目标 (CSV + 控制台)。"""

import csv
import os
from typing import Any, Dict, List

OUTPUT_DIR = "output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "loaded.csv")
FIELDNAMES = ["user_id", "name", "age", "city", "is_active"]


def load(rows: List[Dict[str, Any]]) -> str:
    """将数据写入 CSV 并打印到控制台，返回写入的文件路径。"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    print(f"[load] 共写入 {len(rows)} 条记录到 {OUTPUT_FILE}")
    for r in rows:
        print(r)
    return OUTPUT_FILE


if __name__ == "__main__":
    from etl.extract import extract
    from etl.transform import transform

    load(transform(extract()))
