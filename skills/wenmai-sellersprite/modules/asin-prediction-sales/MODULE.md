# 近期日销量估算：asin_prediction_sales

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `asin_prediction_sales`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询 ASIN 近 14 个月的逐日与逐月销量、销售额、价格和 BSR 估算（含今天，不预测今天之后）。不传 days 返回全部逐日；传入 days 时下游只计算这 N 天。
