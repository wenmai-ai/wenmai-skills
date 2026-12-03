# 价格与历史趋势：keepa_trend

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `keepa_trend`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询 ASIN 的 Keepa 历史趋势（共享时间轴扁平结构）：顶层 ts 为全部指标按 UTC 自然日去重后的时间轴（秒级、升序，每日保留当日最后一个数据点）；series 为按指标组织的值数组，每个数组与 ts 等长、null 表示该指标在该日期无数据（无效 -1/N/A 点已剔除）；浮点保留 2 位小数。metrics 可选，缺省返回 price/bsr/rating/reviews/sellers，可显式传全部 15 个。日期窗口缺省近 3 个月、上限 12 个月。monthlySoldHistory 是 Keepa 子体销量快照，不是父体自然月销量，不能替代 asin_sales_trend 的 parentSales。
