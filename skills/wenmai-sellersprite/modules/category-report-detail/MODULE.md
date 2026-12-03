# 类目报告：category_report_detail

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `category_report_detail`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询类目报告明细：近30天（默认）为基础盘核心统计快照；近24个月为汇总指标 + 24 个月逐月明细。只查一个已知类目的报告明细。不要拿它筛选类目，那是 category_stats_list；不要拿它看分桶结构，那是 category_trend。
