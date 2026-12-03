# 类目分布：category_trend

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `category_trend`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询类目市场分布 / 分桶统计：销售、上架、评分、价格、卖家与 A+ 视频等。topN 为三方样本口径（默认 100），总量与全量统计存在抽样差异。industrySales 仅返回下游最新可用窗口（默认最新 12 个月），不支持按 dataMonth 回溯历史；历史月份的类目销量/销售额用 category_report_detail。只看类目内部怎么分布：销售、上架、评分、价格、卖家、A+。不要用它回答「市场大不大」这种总量问题。
