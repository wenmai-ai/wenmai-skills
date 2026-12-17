# 扩展评论：asin_review_list_extended

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `asin_review_list_extended`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

扩展版 ASIN 评论实时查询，默认返回最多 500 条；支持 `page`、`size`（1~500）、`sortField`、`sortOrder`（不支持 `star`、`limit`、`offset` 等过滤参数）。仅在用户明确要求扩展版或更完整评论数据时调用。空结果不计费。
