# 类目筛选对比：category_stats_list

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `category_stats_list`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

按市场规模和结构指标筛选类目统计行；dataRange 决定查近30天（默认）还是近24个月汇总数据。统计为三方样本口径（sampleCount 在近30天与近24个月均可用，默认 100），商品数与销量与亚马逊官方选品指南针全量口径不同。用于按条件筛选类目、比较多个类目。已经指定某一个类目、要看它的销量或销售额明细时，用 category_report_detail；要看价格带、评分、卖家这些内部结构时，用 category_trend；要亚马逊官方选品指南针口径时，用 category_demand_report。
