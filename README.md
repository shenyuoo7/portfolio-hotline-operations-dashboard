# 政务热线在办积压与超期统计系统

面向热线运营人员按历史日期复盘待办规模。输入统计日与可选辖区，按区县返回当日仍在办的总数和其中已超期数，支持全市横向比较与单区县复核。

**[查看核心源码 · `ticket_kpis.py`](portfolio/ticket_kpis.py)**

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python portfolio/ticket_kpis.py
```

## 验证范围

用 SQLite 回放 4 条模拟工单。回算 11 月 1 日，北区后来办结的 1 单仍算积压且超期，南区 1 单积压且未超期。指定北区后仅返回北区这 1 单。

[输入格式、接口说明与更多用法](portfolio/README.md)

## 接口与来源

本仓库包含 superset 工程快照，本页介绍的实现位于 `portfolio/`。[原工程说明](README.upstream.md) · [来源与对应版本](portfolio/UPSTREAM.md)
