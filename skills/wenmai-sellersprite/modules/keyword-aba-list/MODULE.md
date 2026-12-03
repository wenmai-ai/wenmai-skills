# ABA 搜索词：keyword_aba_list

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `keyword_aba_list`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

ABA 关键词查询：正向查询使用 keyword 或 includeKeywords；反向查询使用 asins。includeKeywords 多值 OR，非空时覆盖 keyword，不能与 asins 同时使用。只有用户明确说 ABA、搜索词排名或 ABA 反查时才用。普通「这个 ASIN 的流量词」用 keyword_asin_list，核心词月趋势用 asin_coreKeyword_trend。不要传 conversionType：转化类型只是反查结果上的标签，不是筛选条件。
