# 政务热线在办积压与超期统计系统

面向热线运营人员按历史日期复盘待办规模。输入统计日与可选辖区，按区县返回当日仍在办的总数和其中已超期数，支持全市横向比较与单区县复核。

## 按历史日期回算热线积压

运行环境为 Python 3.11 或更高版本。

```sh
python portfolio/ticket_kpis.py
```

用 SQLite 回放 4 条模拟工单。回算 11 月 1 日，北区后来办结的 1 单仍算积压且超期，南区 1 单积压且未超期。指定北区后仅返回北区这 1 单。

## 实现与文档

- [查看核心源码 · ticket_kpis.py](portfolio/ticket_kpis.py)
- [Apache Superset 业务实现](superset/charts/api.py)
- [接口、输入格式与示例](portfolio/README.md)

## 开源组件与许可

Apache Superset 提供数据分析与可视化。 [Apache Superset 固定版本](https://github.com/apache/superset/tree/54a350cf6aa08a2a6d277151184c34d9d7f14e38) · [构建文档](README.upstream.md) · [许可说明](LICENSE.txt) · [NOTICE](NOTICE)
