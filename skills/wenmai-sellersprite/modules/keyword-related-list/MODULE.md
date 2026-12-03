# 相关词扩展：keyword_related_list

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `keyword_related_list`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

词找词：根据种子关键词扩展相关关键词列表，返回搜索量、购买量、购买率、竞争度、PPC 竞价、SPR 等指标。只在用户要相关词、扩词、找更多词时调用。只问种子词自己的当前指标用 keyword_batch_info，问它的历史走势用 keyword_trend。
