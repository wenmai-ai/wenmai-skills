# 按 BSR 估销量：bsr_prediction_sales

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `bsr_prediction_sales`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

根据 Amazon 指定市场下的一级类目节点和大类 BSR 排名，预测该 BSR 在当前类目中的日销量和近 30 天销量；estMonSales 为日销量 ×30 的估算口径，非逐日求和。rankSales/curveSales/linerParams 为 BSR 区间明细，需通过 includeFields 显式选择。
