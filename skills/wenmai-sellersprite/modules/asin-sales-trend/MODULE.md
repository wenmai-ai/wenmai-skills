# 月度销量趋势：asin_sales_trend

“最近半年”且未指定日期时，按当前日期之前最近六个已完成自然月设置起止月，不包含尚未结束的当前月；回答注明这六个月的范围。用户明确指定的日期范围优先。

空销量序列的简短答复只包含查询窗口和“无法判断增长或下降”的缺失说明，不复述 snapshot 中的价格、评分、评分人数或卖家，也不另加商品快照补充段落。

用户指定时间窗时，首次请求就用 `monthRange` 保留该窗口。泛指月销量时只取 `parentSales`；只有用户明确要求子体或双口径才加入 `childSales`。该窗口的所选销量序列为空、缺失或全为 null 时，直接回答“该窗口没有可用月销量数据，无法判断增长或下降”，结束本次查询。禁止第二次调用以删除窗口、扩大年份、添加子体指标或换父 ASIN；不主动建议追加 BSR、Keepa 或预测。不得归因于 Amazon 自营、BSR 模型覆盖或采集机制；响应没有给出原因时，原因就是未知。此处缺失处理优先于下面的指标说明。

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `asin_sales_trend`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询 ASIN 月度销量趋势（父体/子体双口径）。parentSales=父体月销量（该父体下所有跟卖销量之和）；childSales=子体月销量（亚马逊搜索页 'X+ bought in past month' 月度快照，搜索页显示 '-' 即无该数据）；parentSalesAmount/childSalesAmount 为对应月销售额；price/bsr/rating/reviews 为该月最后一个有效日数据点的快照值（期末值，非月均/非月合计）；月均价请用 keepa_trend metrics=[price] 取整月日数据等权平均，并注明覆盖天数。date 原样为 yyyy-MM（如 2024-09），不转每月 1 日；当前月原样透出；recentDailySales 为近 30 天逐日估算销量（以查询日为终点的滚动 30 天窗口、预测口径、日期跨自然月，勿当自然月合计使用；仅部分 ASIN 有）。只有最近一个月销量不代表以前无销量（可能系统未收录该 ASIN）。不要使用 keepa_trend 的 monthlySoldHistory 代替月度销量。
