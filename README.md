# etl-pipeline-demo

ETL 流程演示项目 —— 通过 GitHub 全流程开发演练 (Issue → Branch → PR → Merge) 沉淀的项目经验。

## 项目简介

实现一个最小可运行的 ETL 数据管道，演示经典的 **Extract → Transform → Load** 三阶段分离模式：

- **Extract**：从数据源抽取原始记录
- **Transform**：清洗、字段映射、派生字段
- **Load**：写入目标（CSV 文件 + 控制台）

## 目录结构

```
etl-pipeline-demo/
├── etl/
│   ├── __init__.py      # 包入口
│   ├── extract.py       # Extract 阶段
│   ├── transform.py     # Transform 阶段
│   ├── load.py          # Load 阶段
│   └── main.py          # ETL 编排入口
├── output/              # 运行时产出（已 gitignore）
├── .gitignore
└── README.md
```

## 快速开始

```bash
# 一键运行完整 ETL 流程
python -m etl.main
```

运行后将在 `output/loaded.csv` 生成清洗后的数据，并在控制台打印执行摘要。

## 各阶段独立调用

```bash
python -m etl.extract       # 仅抽取
python -m etl.transform     # 抽取 + 清洗
python -m etl.load          # 抽取 + 清洗 + 加载
```

## 开发流程

本项目用于演示标准 GitHub 协作流程：

1. 创建 Issue 描述任务 (#1)
2. 从 `main` 切出 `feature/etl-skeleton` 分支
3. 在分支上提交代码
4. 发起 Pull Request 并关联 Issue (`Closes #1`)
5. 合并 PR，Issue 自动关闭

## 技术栈

- Python 3.8+
- 标准库（无第三方依赖）
