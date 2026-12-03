# 竞品广告洞察：ads_insights_lookup

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `ads_insights_lookup`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询单个 ASIN（服务端展开变体）的 SP 广告洞察：广告活动、广告组与历史热度。
