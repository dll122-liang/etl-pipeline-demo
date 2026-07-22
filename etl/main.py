"""ETL 编排入口：串联 extract → transform → load 三阶段。"""

from typing import Any, Dict

from etl.extract import extract
from etl.load import load
from etl.transform import transform


def run_etl() -> Dict[str, Any]:
    """运行完整 ETL 流程，返回执行摘要。"""
    print("=" * 40)
    print("ETL 流程开始")
    print("=" * 40)

    raw = extract()
    print(f"[etl] extract 完成，原始记录数: {len(raw)}")

    cleaned = transform(raw)
    print(f"[etl] transform 完成，有效记录数: {len(cleaned)}")

    output_path = load(cleaned)
    print(f"[etl] load 完成，输出文件: {output_path}")

    summary = {
        "raw_count": len(raw),
        "cleaned_count": len(cleaned),
        "output_path": output_path,
    }
    print("=" * 40)
    print(f"ETL 流程结束。摘要: {summary}")
    return summary


if __name__ == "__main__":
    run_etl()
