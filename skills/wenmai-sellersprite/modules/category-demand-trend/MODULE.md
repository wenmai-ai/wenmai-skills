# 类目需求词趋势：category_demand_trend

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `category_demand_trend`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询类目近24个月行业需求及趋势：关键词分页（最多 2000 个，支持 page 翻页）与第 1 页默认 Top10 关键词的 24 个月历史搜索量趋势（trendList 仅第 1 页返回，page>1 时为空数组）。词池来自 top ASIN 销量拓展，可能混入跨类目或无关关键词，使用时需自行做相关性过滤。
