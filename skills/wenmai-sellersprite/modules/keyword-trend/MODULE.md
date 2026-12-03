# 关键词趋势：keyword_trend

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `keyword_trend`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询单个关键词的平台基础趋势：搜索量、购买量、购买率及增长率派生指标。purchaseRate 为小数（0.0059 表示 0.59%），与 keyword_batch_info / keyword_related_list 同口径。词库未收录的词直接报错（关键词未被月度统计词库收录），不会返回全 0 序列；searchVolume 序列开头到首个非 0 值之前的月份值为 null（收录前月份）。只查一个词的月度序列。只问当月指标时不要查趋势，用 keyword_batch_info；不要用它做扩词。
