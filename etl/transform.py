"""Transform 阶段：清洗、字段映射与派生。"""

from typing import Any, Dict, List


def _is_valid(row: Dict[str, Any]) -> bool:
    """过滤无效行：name 与 city 非空，age 为有效正整数。"""
    name = str(row.get("name", "")).strip()
    city = str(row.get("city", "")).strip()
    age = row.get("age")
    return bool(name) and bool(city) and isinstance(age, int) and age > 0


def transform(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """对原始记录做清洗与字段映射，返回标准结构。"""
    cleaned: List[Dict[str, Any]] = []
    for row in rows:
        if not _is_valid(row):
            continue
        cleaned.append(
            {
                "user_id": row["user_id"],
                "name": row["name"].strip(),
                "age": int(row["age"]),
                "city": row["city"].strip(),
                # 派生字段：将字符串 'true'/'false' 归一化为布尔值
                "is_active": str(row.get("active", "")).lower() == "true",
            }
        )
    return cleaned


if __name__ == "__main__":
    from etl.extract import extract

    cleaned = transform(extract())
    print(f"[transform] 清洗后剩余 {len(cleaned)} 条记录")
    for r in cleaned:
        print(r)
