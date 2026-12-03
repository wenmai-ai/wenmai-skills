# ASIN 核心词趋势：asin_coreKeyword_trend

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `asin_coreKeyword_trend`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询 ASIN 核心流量词（流量占比 TopN，默认 5）的月度搜索量趋势。词库未收录的 ASIN 返回空结果，属数据覆盖缺口；只在用户要看核心词每个月搜索量怎么变时调用。要完整流量词列表用 keyword_asin_list；要 ABA 排名或 ABA 反查用 keyword_aba_list。
