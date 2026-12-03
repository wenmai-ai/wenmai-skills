# category_stats_list API 参考

## 调用规范

按市场规模和结构指标筛选类目统计行；dataRange 决定查近30天（默认）还是近24个月汇总数据。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `category_stats_list`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `categoryId` | `string` | 是 | 类目节点 ID 完整路径（冒号分隔，如 1055398:284507:289668:289719:3736921）；深层节点的短节点 ID 传给下游会静默查空，请先用 category_search(keyword=类目名) 获取完整路径。 | — |
| `dataRange` | `string` | 否 | 查询数据范围：LAST_30_DAYS=近30天（默认）；LAST_24_MONTHS=近24个月。 | enum=["LAST_30_DAYS","LAST_24_MONTHS"] |
| `departmentKeyword` | `string` | 否 | 类目名关键词。 | — |
| `language` | `string` | 否 | 类目名称语言。EN=英文原始名称，CN=中文翻译（默认）。 | enum=["EN","CN"] |
| `sampleCount` | `integer` | 否 | 统计样本档位 100/200/300/400/500，默认 100；该档位决定各月 TopN 样本切分与汇总去重范围。LAST_30_DAYS 与 LAST_24_MONTHS 均支持。 | minimum=100；maximum=500 |
| `sellerNation` | `string` | 否 | 卖家所属地过滤。 | — |
| `orderField` | `string` | 否 | 排序字段（下游统计列名，snake_case），缺省 total_sales。LAST_30_DAYS 支持 total_products/brands/sellers/total_sales/total_revenue/avg_sales/avg_revenue/avg_price/avg_reviews/avg_rating/avg_bsr/avg_volume/avg_weight/avg_profit/yoy_growth_rate/ranking/top_products/top3_avg_*/top5_avg_*/top10_avg_*/l1\|l3\|l6\|l12_new_avg_rating；LAST_24_MONTHS 支持 total_products/brands/sellers/total_sales/total_revenue/avg_sales/annual_growth_rate/yoy_growth_rate/avg_revenue/avg_price/weighted_avg_price/avg_bsr/avg_ratings/avg_rating/avg_volume/avg_weight/avg_profit/avg_sellers/ebc_ratio/amz_ratio/fba_ratio/fbm_ratio。 | enum=["total_products","brands","sellers","total_sales","total_revenue","avg_sales","avg_revenue","avg_price","avg_reviews","avg_rating","avg_bsr","avg_volume","avg_weight","avg_profit","yoy_growth_rate","ranking","top_products","top3_avg_bsr","top3_avg_sales","top3_avg_revenue","top5_avg_bsr","top5_avg_sales","top5_avg_revenue","top10_avg_bsr","top10_avg_sales","top10_avg_revenue","l1_new_avg_rating","l3_new_avg_rating","l6_new_avg_rating","l12_new_avg_rating","annual_growth_rate","weighted_avg_price","avg_ratings","avg_sellers","ebc_ratio","amz_ratio","fba_ratio","fbm_ratio"] |
| `desc` | `boolean` | 否 | 是否降序，默认 true。 | — |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |
| `totalProducts` | `object` | 否 | 商品总数区间过滤。两种口径均支持。 | additionalProperties=false |
| `totalProducts.min` | `number` | 否 | 最小值。 | — |
| `totalProducts.max` | `number` | 否 | 最大值。 | — |
| `avgSales` | `object` | 否 | 平均销量区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `avgSales.min` | `number` | 否 | 最小值。 | — |
| `avgSales.max` | `number` | 否 | 最大值。 | — |
| `avgRevenue` | `object` | 否 | 平均销售额区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `avgRevenue.min` | `number` | 否 | 最小值。 | — |
| `avgRevenue.max` | `number` | 否 | 最大值。 | — |
| `avgPrice` | `object` | 否 | 平均价格区间过滤。两种口径均支持。 | additionalProperties=false |
| `avgPrice.min` | `number` | 否 | 最小值。 | — |
| `avgPrice.max` | `number` | 否 | 最大值。 | — |
| `avgRating` | `object` | 否 | 平均星级区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `avgRating.min` | `number` | 否 | 最小值。 | — |
| `avgRating.max` | `number` | 否 | 最大值。 | — |
| `avgBsr` | `object` | 否 | 平均 BSR 区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `avgBsr.min` | `number` | 否 | 最小值。 | — |
| `avgBsr.max` | `number` | 否 | 最大值。 | — |
| `avgWeight` | `object` | 否 | 平均重量区间过滤。两种口径均支持。 | additionalProperties=false |
| `avgWeight.min` | `number` | 否 | 最小值。 | — |
| `avgWeight.max` | `number` | 否 | 最大值。 | — |
| `avgProfit` | `object` | 否 | 平均利润区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `avgProfit.min` | `number` | 否 | 最小值。 | — |
| `avgProfit.max` | `number` | 否 | 最大值。 | — |
| `brands` | `object` | 否 | 品牌数区间过滤。两种口径均支持。 | additionalProperties=false |
| `brands.min` | `number` | 否 | 最小值。 | — |
| `brands.max` | `number` | 否 | 最大值。 | — |
| `sellers` | `object` | 否 | 卖家数区间过滤。两种口径均支持。 | additionalProperties=false |
| `sellers.min` | `number` | 否 | 最小值。 | — |
| `sellers.max` | `number` | 否 | 最大值。 | — |
| `avgSellers` | `object` | 否 | 平均卖家数区间过滤。两种口径均支持。 | additionalProperties=false |
| `avgSellers.min` | `number` | 否 | 最小值。 | — |
| `avgSellers.max` | `number` | 否 | 最大值。 | — |
| `sellerRatio` | `object` | 否 | 国别卖家占比区间过滤（sellerNation 对应国家的卖家占比）。两种口径均支持。 | additionalProperties=false |
| `sellerRatio.min` | `number` | 否 | 最小值。 | — |
| `sellerRatio.max` | `number` | 否 | 最大值。 | — |
| `amzRatio` | `object` | 否 | 自营占比区间过滤。两种口径均支持。 | additionalProperties=false |
| `amzRatio.min` | `number` | 否 | 最小值。 | — |
| `amzRatio.max` | `number` | 否 | 最大值。 | — |
| `ebcRatio` | `object` | 否 | A+ 页面占比区间过滤。两种口径均支持。 | additionalProperties=false |
| `ebcRatio.min` | `number` | 否 | 最小值。 | — |
| `ebcRatio.max` | `number` | 否 | 最大值。 | — |
| `fbaProportion` | `object` | 否 | FBA 占比区间过滤。两种口径均支持。 | additionalProperties=false |
| `fbaProportion.min` | `number` | 否 | 最小值。 | — |
| `fbaProportion.max` | `number` | 否 | 最大值。 | — |
| `fbmRatio` | `object` | 否 | FBM 占比区间过滤。两种口径均支持。 | additionalProperties=false |
| `fbmRatio.min` | `number` | 否 | 最小值。 | — |
| `fbmRatio.max` | `number` | 否 | 最大值。 | — |
| `newProportion` | `object` | 否 | 新品占比区间过滤。两种口径均支持。 | additionalProperties=false |
| `newProportion.min` | `number` | 否 | 最小值。 | — |
| `newProportion.max` | `number` | 否 | 最大值。 | — |
| `brandConcentration` | `object` | 否 | 头部品牌集中度区间过滤（头部 3 品牌销量份额；部分归档表为 top5 口径）。两种口径均支持。 | additionalProperties=false |
| `brandConcentration.min` | `number` | 否 | 最小值。 | — |
| `brandConcentration.max` | `number` | 否 | 最大值。 | — |
| `productConcentration` | `object` | 否 | 头部商品集中度区间过滤（头部 3 商品口径；部分归档表为 top5）。两种口径均支持。 | additionalProperties=false |
| `productConcentration.min` | `number` | 否 | 最小值。 | — |
| `productConcentration.max` | `number` | 否 | 最大值。 | — |
| `sellerConcentration` | `object` | 否 | 头部卖家集中度区间过滤（头部 3 卖家口径；部分归档表为 top5）。两种口径均支持。 | additionalProperties=false |
| `sellerConcentration.min` | `number` | 否 | 最小值。 | — |
| `sellerConcentration.max` | `number` | 否 | 最大值。 | — |
| `headListingAvgSales` | `object` | 否 | 头部商品平均销量区间过滤。两种口径均支持。 | additionalProperties=false |
| `headListingAvgSales.min` | `number` | 否 | 最小值。 | — |
| `headListingAvgSales.max` | `number` | 否 | 最大值。 | — |
| `headListingAvgRevenue` | `object` | 否 | 头部商品平均销售额区间过滤。两种口径均支持。 | additionalProperties=false |
| `headListingAvgRevenue.min` | `number` | 否 | 最小值。 | — |
| `headListingAvgRevenue.max` | `number` | 否 | 最大值。 | — |
| `headListingAvgBsr` | `object` | 否 | 头部商品平均 BSR 区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `headListingAvgBsr.min` | `number` | 否 | 最小值。 | — |
| `headListingAvgBsr.max` | `number` | 否 | 最大值。 | — |
| `newAvgSales` | `object` | 否 | 新品销量区间过滤。LAST_30_DAYS 为新品平均销量；LAST_24_MONTHS 实际过滤新品总销量，注意口径差异。 | additionalProperties=false |
| `newAvgSales.min` | `number` | 否 | 最小值。 | — |
| `newAvgSales.max` | `number` | 否 | 最大值。 | — |
| `newAvgRevenue` | `object` | 否 | 新品销售额区间过滤。LAST_30_DAYS 为新品平均销售额；LAST_24_MONTHS 实际过滤新品总销售额，注意口径差异。 | additionalProperties=false |
| `newAvgRevenue.min` | `number` | 否 | 最小值。 | — |
| `newAvgRevenue.max` | `number` | 否 | 最大值。 | — |
| `newAvgPrice` | `object` | 否 | 新品价格区间过滤。LAST_30_DAYS 为新品平均价；LAST_24_MONTHS 为新品加权均价。 | additionalProperties=false |
| `newAvgPrice.min` | `number` | 否 | 最小值。 | — |
| `newAvgPrice.max` | `number` | 否 | 最大值。 | — |
| `newAvgRating` | `object` | 否 | 新品平均星级区间过滤。两种口径均支持。 | additionalProperties=false |
| `newAvgRating.min` | `number` | 否 | 最小值。 | — |
| `newAvgRating.max` | `number` | 否 | 最大值。 | — |
| `newAvgReviews` | `object` | 否 | 新品平均评论数区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `newAvgReviews.min` | `number` | 否 | 最小值。 | — |
| `newAvgReviews.max` | `number` | 否 | 最大值。 | — |
| `newSalesRatio` | `object` | 否 | 新品销量占比区间过滤。两种口径均支持。 | additionalProperties=false |
| `newSalesRatio.min` | `number` | 否 | 最小值。 | — |
| `newSalesRatio.max` | `number` | 否 | 最大值。 | — |
| `returnRatio` | `object` | 否 | 退货率区间过滤。仅 LAST_24_MONTHS 支持。 | additionalProperties=false |
| `returnRatio.min` | `number` | 否 | 最小值。 | — |
| `returnRatio.max` | `number` | 否 | 最大值。 | — |
| `totalSales` | `object` | 否 | 类目总销量区间过滤。两种口径均支持。 | additionalProperties=false |
| `totalSales.min` | `number` | 否 | 最小值。 | — |
| `totalSales.max` | `number` | 否 | 最大值。 | — |
| `totalRevenue` | `object` | 否 | 类目总销售额区间过滤。两种口径均支持。 | additionalProperties=false |
| `totalRevenue.min` | `number` | 否 | 最小值。 | — |
| `totalRevenue.max` | `number` | 否 | 最大值。 | — |
| `yoyGrowthRate` | `object` | 否 | 同比增长率区间过滤（小数，0.15 表示 15%）。两种口径均支持。 | additionalProperties=false |
| `yoyGrowthRate.min` | `number` | 否 | 最小值。 | — |
| `yoyGrowthRate.max` | `number` | 否 | 最大值。 | — |
| `annualGrowthRate` | `object` | 否 | 年增长率区间过滤。仅 LAST_24_MONTHS 支持。 | additionalProperties=false |
| `annualGrowthRate.min` | `number` | 否 | 最小值。 | — |
| `annualGrowthRate.max` | `number` | 否 | 最大值。 | — |
| `avgVolume` | `object` | 否 | 平均体积区间过滤。两种口径均支持。 | additionalProperties=false |
| `avgVolume.min` | `number` | 否 | 最小值。 | — |
| `avgVolume.max` | `number` | 否 | 最大值。 | — |
| `avgReviews` | `object` | 否 | 全商品平均评论数区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `avgReviews.min` | `number` | 否 | 最小值。 | — |
| `avgReviews.max` | `number` | 否 | 最大值。 | — |
| `newCount` | `object` | 否 | 新品数量区间过滤。仅 LAST_30_DAYS 支持。 | additionalProperties=false |
| `newCount.min` | `number` | 否 | 最小值。 | — |
| `newCount.max` | `number` | 否 | 最大值。 | — |
| `sellerNations` | `array<string>` | 否 | 卖家归属地多值过滤，如 ["CN","US"]。 | — |
| `tags` | `array<string>` | 否 | 类目标签过滤。仅 LAST_24_MONTHS 支持。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","categoryId":"172282","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py category_stats_list '{"marketplace":"US","categoryId":"172282","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dataRange` | `string` | 必需 | 数据范围：LAST_30_DAYS / LAST_24_MONTHS。 | — |
| `items` | `array<object>` | 必需 | 类目统计行；字段为两种口径的并集，未命中口径的字段为 null。 | — |
| `items[].marketId` | `integer` | 可选 | 站点市场 ID。 | — |
| `items[].currency` | `string` | 可选 | 货币代码。 | — |
| `items[].nodeIdPath` | `string` | 可选 | 类目节点 ID 路径。 | — |
| `items[].nodeLabelPath` | `string` | 可选 | 类目名称路径（原始英文/数据源名称，未机器翻译）。 | — |
| `items[].nodeLabelPathLocale` | `string` | 可选 | 类目名称路径（本地化）。中文翻译缺失或可疑时，请优先核对 nodeLabelPath。 | — |
| `items[].ranking` | `integer` | 可选 | 排名。 | — |
| `items[].currentMonth` | `integer/null` | 可选 | 统计月份 yyyyMM。近 30 天口径为 null，210001 不是月份。 | — |
| `items[].sampleCount` | `integer` | 可选 | 各月 Top{档位} 样本按 ASIN 去重后的商品总数（跨月汇总值，非档位值、非单月样本数；单月样本数见 monthlyList[].products，仅 category_report_detail 提供）。 | — |
| `items[].totalProducts` | `integer` | 可选 | 商品总数。 | — |
| `items[].brands` | `integer` | 可选 | 品牌数。 | — |
| `items[].sellers` | `integer` | 可选 | 卖家数。 | — |
| `items[].totalSales` | `integer` | 可选 | 月总销量（类目聚合口径，不区分单个父体/子体）。 | — |
| `items[].totalRevenue` | `number` | 可选 | 月总销售额。 | — |
| `items[].avgSales` | `integer` | 可选 | 月均销量（类目聚合口径，不区分单个父体/子体）。 | — |
| `items[].avgRevenue` | `number` | 可选 | 月均销售额。 | — |
| `items[].avgPrice` | `number` | 可选 | 平均价格。 | — |
| `items[].weightedAvgPrice` | `number` | 可选 | 加权平均价格（仅近24个月口径）。 | — |
| `items[].avgBsr` | `integer` | 可选 | 平均 BSR。 | — |
| `items[].avgRatings` | `integer` | 可选 | 平均评分数（仅近24个月口径）。 | — |
| `items[].avgRating` | `number` | 可选 | 平均星级。 | — |
| `items[].avgProfit` | `number` | 可选 | 平均利润率。 | — |
| `items[].avgSellers` | `number` | 可选 | 平均卖家数（仅近24个月口径）。 | — |
| `items[].ebcRatio` | `number` | 可选 | A+ 商品占比（仅近24个月口径）。 | — |
| `items[].amzRatio` | `number` | 可选 | Amazon 自营占比（仅近24个月口径）。 | — |
| `items[].fbaRatio` | `number` | 可选 | FBA 占比（仅近24个月口径）。 | — |
| `items[].fbmRatio` | `number` | 可选 | FBM 占比（仅近24个月口径）。 | — |
| `items[].sellerNation` | `string` | 可选 | 头部样本卖家归属地 code（仅近24个月口径）。 | — |
| `items[].sellerNationLabel` | `string` | 可选 | 头部样本卖家归属地（仅近24个月口径）。 | — |
| `items[].sellerRatio` | `number` | 可选 | 头部样本卖家归属地占比（仅近24个月口径）。 | — |
| `items[].returnRatio` | `number` | 可选 | 退货率（仅近24个月口径）。 | — |
| `items[].avgReturnRatio` | `number` | 可选 | 同类目平均退货率（仅近24个月口径）。 | — |
| `items[].searchToPurchaseRatio` | `number` | 可选 | 搜索购买比（仅近24个月口径）。 | — |
| `items[].avgSearchToPurchaseRatio` | `number` | 可选 | 同类目搜索购买比（仅近24个月口径）。 | — |
| `items[].glanceViews` | `integer` | 可选 | 浏览量（仅近24个月口径）。 | — |
| `items[].avgReviews` | `integer` | 可选 | 全商品平均评论数。仅近30天口径。 | — |
| `items[].yoyGrowthRate` | `number` | 可选 | 同比增长率（小数）。两种口径。 | — |
| `items[].annualGrowthRate` | `number` | 可选 | 年增长率（小数）。仅近24个月口径。 | — |
| `items[].avgVolume` | `number` | 可选 | 平均体积。两种口径。 | — |
| `items[].avgWeight` | `number` | 可选 | 平均重量。两种口径。 | — |
| `items[].topProducts` | `integer` | 可选 | TopN 样本商品数。仅近30天口径。 | — |
| `items[].collectFlag` | `integer` | 可选 | 采集标记。仅近30天口径。 | — |
| `items[].top3AvgBsr` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3AvgSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3AvgRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top5AvgBsr` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5AvgSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5AvgRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top10AvgBsr` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10AvgSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10AvgRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top20AvgBsr` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20AvgSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20AvgRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top3ProductSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3BrandSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3SellerSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3ProductRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3BrandRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3SellerRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3ProductCrn` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3BrandCrn` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top3SellerCrn` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `items[].top5ProductSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5BrandSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5SellerSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5ProductRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5BrandRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5SellerRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5ProductCrn` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5BrandCrn` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top5SellerCrn` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `items[].top10ProductSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10BrandSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10SellerSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10ProductRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10BrandRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10SellerRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10ProductCrn` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10BrandCrn` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top10SellerCrn` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `items[].top20ProductSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20BrandSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20SellerSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20ProductRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20BrandRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20SellerRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20ProductCrn` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20BrandCrn` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].top20SellerCrn` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `items[].newCount` | `integer` | 可选 | 新品数量（近 3 个月口径）。 | — |
| `items[].newRatio` | `number` | 可选 | 新品占比（新品数 / 样本数，0-1 小数）。 | — |
| `items[].newAvgSales` | `integer` | 可选 | 新品平均销量。 | — |
| `items[].newSalesRatio` | `number` | 可选 | 新品销量占比（新品总销量 / 类目总销量，0-1 小数）。 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.cursor` | `integer` | 可选 | 当前 offset。 | — |
| `page.size` | `integer` | 可选 | 每页条数。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页。 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页 offset；没有下一页时为 null；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用。 | — |
| `page.truncated` | `boolean` | 可选 | 每次返回；true 表示名单因下游起点上限被截断，不是已经取完；false 表示未因深度上限截断。 | — |
| `periodStart` | `string` | 可选 | 数据实际覆盖的日期区间起点，格式 yyyy-MM-dd。 | — |
| `periodEnd` | `string` | 可选 | 数据实际覆盖的日期区间终点，格式 yyyy-MM-dd。 | — |
| `sampleCount` | `integer/null` | 可选 | 本次请求的样本档位（如 100/200/300/400/500）。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

按市场规模和结构指标筛选类目统计行；dataRange 决定查近30天（默认）还是近24个月汇总数据。统计为三方样本口径（sampleCount 在近30天与近24个月均可用，默认 100），商品数与销量与亚马逊官方选品指南针全量口径不同。用于按条件筛选类目、比较多个类目。已经指定某一个类目、要看它的销量或销售额明细时，用 category_report_detail；要看价格带、评分、卖家这些内部结构时，用 category_trend；要亚马逊官方选品指南针口径时，用 category_demand_report。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
