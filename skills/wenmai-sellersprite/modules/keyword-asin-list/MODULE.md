# 竞品流量词：keyword_asin_list

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `keyword_asin_list`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

品找词：根据 1～10 个 ASIN 查询流量关键词列表，返回每个关键词的具体指标和命中 ASIN 明细，并返回整组 ASIN 的分析状态与类型统计。用户要近30天/最新数据时使用默认 dataRange=LAST_30_DAYS，不要传 month；查历史归档月时传 dataRange=MONTH，可选传 month。未分析 ASIN 不贡献结果。analyzed=true 仅代表分析完成，不保证命中关键词；结果为空时可与 asin_coreKeyword_trend 交叉验证。词库未收录的 ASIN 返回空结果，属数据覆盖缺口，不代表该 ASIN 无流量词。用户只问「这个 ASIN 有哪些流量词 / 出词列表」时用本工具。不要用它查核心词的月度搜索量走势，那是 asin_coreKeyword_trend；也不要做 ABA 排名反查，那是 keyword_aba_list。
