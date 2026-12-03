# ABA 趋势：keyword_aba_trend

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `keyword_aba_trend`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

ABA 趋势：关键词的 ABA 排名、搜索量与 Top3 点击/转化占比历史序列（周/月）。趋势历史仅覆盖头部排名词，长尾词可能无历史。MONTH 趋势点为归档月的 1 日 yyyy-MM-dd，与 keyword_aba_list 的月份标签是同一个月。keyword 锚点为分词 AND 精确匹配（不含词形变体），服务端已自动扩展常见单复数变体（如 mat→mats），不规则复数需配合 keyword_batch_info 交叉。
