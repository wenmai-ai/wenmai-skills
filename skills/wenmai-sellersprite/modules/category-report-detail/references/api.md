# category_report_detail API 参考

## 调用规范

查询类目报告明细：近30天（默认）为基础盘核心统计快照；近24个月为汇总指标 + 24 个月逐月明细。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `category_report_detail`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `categoryId` | `string` | 是 | 类目节点 ID 完整路径（冒号分隔，如 1055398:284507:289668:289719:3736921）；深层节点的短节点 ID 传给下游会静默查空，请先用 category_search(keyword=类目名) 获取完整路径。 | — |
| `dataRange` | `string` | 否 | 查询数据范围：LAST_30_DAYS=近30天（默认）；LAST_24_MONTHS=近24个月完整报告。 | enum=["LAST_30_DAYS","LAST_24_MONTHS"] |
| `sampleCount` | `integer` | 否 | 统计样本档位 100/200/300/400/500，默认 100；该档位决定各月 TopN 样本切分与汇总去重范围。 | minimum=100；maximum=500 |
| `topN` | `integer` | 否 | 头部 TopN 档位：3/5/10/20，默认 10；决定 competition / brandConcentration / sellerConcentration 等头部口径。仅 LAST_30_DAYS 支持。 | enum=[3,5,10,20] |
| `newReleaseNum` | `integer` | 否 | 新品定义月数，默认 3。仅 LAST_30_DAYS 支持。 | minimum=1；maximum=12 |
| `currentMonth` | `integer` | 否 | 数据归档月份 yyyyMM。只有用户明确要求指定历史月份时才传；不要根据当前日期主动推断。不传时使用近 30 天默认口径；仅 LAST_30_DAYS 支持。 | — |
| `asins` | `array<string>` | 否 | 可选 ASIN 集合（对齐下游 asins/asinSet），聚合该组 ASIN 的报告；仅 LAST_30_DAYS 支持。 | maxItems=100 |
| `language` | `string` | 否 | 类目名称语言。EN=英文原始名称，CN=中文翻译（默认）。 | enum=["EN","CN"] |
| `familyMerge` | `boolean` | 否 | 变体合并口径；仅 LAST_30_DAYS 支持。 | — |
| `includeFields` | `array<string>` | 否 | 仅用于 LAST_30_DAYS 口径的基础盘字段裁剪；不传或为空时返回全部支持字段；传入时仅返回命中的支持字段。LAST_24_MONTHS 口径不支持该参数。 | maxItems=54；uniqueItems=true；items.enum=["categoryId","name","nodePath","productCount","totalRevenue","avgRevenue","competition","newProductFeasibility","avgPrice","avgRating","currency","sampleProducts","brands","sellers","avgBsr","avgSales","avgProfit","avgSellers","avgVolume","avgWeight","avgReviews","avgReviewsIncr","sellerNationRatios","shelfDateProducts","firstShelfDate","lastShelfDate","headProducts","headAvgBsr","headAvgSales","headAvgRevenue","headAvgPrice","headAvgReviews","headAvgReviewsIncr","headAvgRating","brandConcentration","sellerConcentration","peerAvgProductConcentration","peerAvgBrandConcentration","peerAvgSellerConcentration","peerMarkets","newCount","newAvgPrice","newAvgReviews","minNewReviews","maxNewReviews","newAvgRating","newAvgSales","newAvgBsr","newAvgRevenue","newSalesRatio","totalSales","availableMonths","latestMonth","collectFlag"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","categoryId":"172282"}`

从 Skill 根目录执行 `python3 scripts/query.py category_report_detail '{"marketplace":"US","categoryId":"172282"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `periodStart` | `string` | 可选 | 数据实际覆盖的日期区间起点，格式 yyyy-MM-dd。 | — |
| `periodEnd` | `string` | 可选 | 数据实际覆盖的日期区间终点，格式 yyyy-MM-dd。 | — |
| `dataMonth` | `string/null` | 必需 | 实际使用的归档月份，格式 yyyyMM；近 30 天默认口径为 null，近 24 个月口径用 startMonth/endMonth 表示。 | — |
| `dataRange` | `string` | 必需 | 数据范围：LAST_30_DAYS / LAST_24_MONTHS。 | — |
| `categoryId` | `string` | 可选 | 类目节点 ID 路径。 | — |
| `name` | `string` | 可选 | 类目名称（末级节点）。 | — |
| `nodePath` | `array<string>` | 可选 | 类目名称路径列表。 | — |
| `productCount` | `integer` | 可选 | 商品总数；来自 MarketStatsMonthly 归档表，反映指定样本量下的去重 ASIN 数，与类目搜索/需求报告口径不同。近30天口径返回。 | — |
| `totalRevenue` | `number` | 可选 | 月总销售额；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgRevenue` | `number` | 可选 | 月均销售额；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `competition` | `number` | 可选 | 竞争度（头部商品集中度，口径随 topN 档位，默认 Top10）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newProductFeasibility` | `number` | 可选 | 新品可行性（新品占比）；近30天口径返回。 | — |
| `avgPrice` | `number` | 可选 | 平均价格；近30天口径返回。 | — |
| `avgRating` | `number` | 可选 | 平均星级；近30天口径返回。 | — |
| `currency` | `string/null` | 可选 | 币种；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `sampleProducts` | `integer/null` | 可选 | 样本商品数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `sampleStatus` | `string` | 可选 | 样本充足性。OK=样本满足 min(sampleCount, productCount)；INSUFFICIENT_SAMPLE=实际样本低于该期望，集中度/销量等聚合值不宜当全类目结论；UNKNOWN=productCount/sampleProducts 缺失，无法判断。仅 LAST_30_DAYS 口径判断。 | enum=["OK","INSUFFICIENT_SAMPLE","UNKNOWN"] |
| `brands` | `integer/null` | 可选 | 品牌数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `sellers` | `integer/null` | 可选 | 卖家数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgBsr` | `integer/null` | 可选 | 平均 BSR；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgSales` | `integer/null` | 可选 | 月均销量；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgProfit` | `number/null` | 可选 | 平均利润率；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgSellers` | `number/null` | 可选 | 平均卖家数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgVolume` | `number/null` | 可选 | 平均体积；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgWeight` | `number/null` | 可选 | 平均重量；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgReviews` | `integer/null` | 可选 | 平均评论数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `avgReviewsIncr` | `integer/null` | 可选 | 月评论平均增长数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `sellerNationRatios` | `array<object>` | 可选 | 卖家归属地占比列表；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `sellerNationRatios[].ratio` | `number/null` | 可选 | 占比。 | — |
| `sellerNationRatios[].nation` | `string/null` | 可选 | 国家名称。 | — |
| `sellerNationRatios[].code` | `string/null` | 可选 | 国家代码。 | — |
| `shelfDateProducts` | `integer/null` | 可选 | 上架时间趋势中的商品数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `firstShelfDate` | `string/null` | 可选 | 商品首次上架日期；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `lastShelfDate` | `string/null` | 可选 | 商品最新上架日期；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headProducts` | `integer/null` | 可选 | 头部 Listing 前 N 名商品样本数（N 由 topN 决定）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headAvgBsr` | `integer/null` | 可选 | 头部 Listing 前 N 名平均 BSR；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headAvgSales` | `integer/null` | 可选 | 头部 Listing 前 N 名月均销量；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headAvgRevenue` | `number/null` | 可选 | 头部 Listing 前 N 名月均销售额；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headAvgPrice` | `number/null` | 可选 | 头部 Listing 前 N 名平均价格；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headAvgReviews` | `integer/null` | 可选 | 头部 Listing 前 N 名平均评论数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headAvgReviewsIncr` | `integer/null` | 可选 | 头部 Listing 前 N 名月评论平均增长数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `headAvgRating` | `number/null` | 可选 | 头部 Listing 前 N 名平均星级；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `brandConcentration` | `number/null` | 可选 | 头部品牌集中度（口径随 topN 档位，默认 Top10 品牌销量占比）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `sellerConcentration` | `number/null` | 可选 | 头部卖家集中度（口径随 topN 档位）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `peerAvgProductConcentration` | `number/null` | 可选 | 同级类目平均头部商品集中度（对比基准）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `peerAvgBrandConcentration` | `number/null` | 可选 | 同级类目平均头部品牌集中度（对比基准）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `peerAvgSellerConcentration` | `number/null` | 可选 | 同级类目平均头部卖家集中度（对比基准）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `peerMarkets` | `integer/null` | 可选 | 同级细分市场数量（peerAvg* 基准的样本范围）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newCount` | `integer/null` | 可选 | 新品数量（newReleaseNum 定义）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newAvgPrice` | `number/null` | 可选 | 新品平均价格；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newAvgReviews` | `integer/null` | 可选 | 新品平均评论数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `minNewReviews` | `integer/null` | 可选 | 最低新品评论数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `maxNewReviews` | `integer/null` | 可选 | 最高新品评论数；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newAvgRating` | `number/null` | 可选 | 新品平均星级；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newAvgSales` | `integer/null` | 可选 | 新品月均销量；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newAvgBsr` | `integer/null` | 可选 | 新品平均 BSR；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newAvgRevenue` | `number/null` | 可选 | 新品月均销售额；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `newSalesRatio` | `number/null` | 可选 | 新品销量占比（新品总销量 / 类目总销量，0-1 小数）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `totalSales` | `integer/null` | 可选 | 类目总销量；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `availableMonths` | `array<integer>` | 可选 | 可用的归档月份列表（yyyyMM）；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `latestMonth` | `integer/null` | 可选 | 最新归档月份 yyyyMM；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `collectFlag` | `integer/null` | 可选 | 采集状态标记；仅 LAST_30_DAYS 口径按 includeFields 返回。 | — |
| `startMonth` | `integer` | 可选 | 统计起始月份 yyyyMM；近24个月口径返回。 | — |
| `endMonth` | `integer` | 可选 | 统计截至月份 yyyyMM；近24个月口径返回。 | — |
| `period` | `integer` | 可选 | 统计月份数；近24个月口径返回。 | — |
| `summary` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `summary.marketId` | `integer` | 可选 | 站点市场 ID。 | — |
| `summary.currency` | `string` | 可选 | 货币代码。 | — |
| `summary.nodeIdPath` | `string` | 可选 | 类目节点 ID 路径。 | — |
| `summary.nodeLabelPath` | `string` | 可选 | 类目名称路径（原始英文/数据源名称，未机器翻译）。 | — |
| `summary.nodeLabelPathLocale` | `string` | 可选 | 类目名称路径（本地化）。中文翻译缺失或可疑时，请优先核对 nodeLabelPath。 | — |
| `summary.ranking` | `integer` | 可选 | 排名。 | — |
| `summary.currentMonth` | `integer/null` | 可选 | 统计月份 yyyyMM。近 30 天口径为 null，210001 不是月份。 | — |
| `summary.sampleCount` | `integer` | 可选 | 各月 Top{档位} 样本按 ASIN 去重后的商品总数（跨月汇总值，非档位值、非单月样本数；单月样本数见 monthlyList[].products，仅 category_report_detail 提供）。 | — |
| `summary.totalProducts` | `integer` | 可选 | 商品总数。 | — |
| `summary.brands` | `integer` | 可选 | 品牌数。 | — |
| `summary.sellers` | `integer` | 可选 | 卖家数。 | — |
| `summary.totalSales` | `integer` | 可选 | 月总销量（类目聚合口径，不区分单个父体/子体）。 | — |
| `summary.totalRevenue` | `number` | 可选 | 月总销售额。 | — |
| `summary.avgSales` | `integer` | 可选 | 月均销量（类目聚合口径，不区分单个父体/子体）。 | — |
| `summary.avgRevenue` | `number` | 可选 | 月均销售额。 | — |
| `summary.avgPrice` | `number` | 可选 | 平均价格。 | — |
| `summary.weightedAvgPrice` | `number` | 可选 | 加权平均价格（仅近24个月口径）。 | — |
| `summary.avgBsr` | `integer` | 可选 | 平均 BSR。 | — |
| `summary.avgRatings` | `integer` | 可选 | 平均评分数（仅近24个月口径）。 | — |
| `summary.avgRating` | `number` | 可选 | 平均星级。 | — |
| `summary.avgProfit` | `number` | 可选 | 平均利润率。 | — |
| `summary.avgSellers` | `number` | 可选 | 平均卖家数（仅近24个月口径）。 | — |
| `summary.ebcRatio` | `number` | 可选 | A+ 商品占比（仅近24个月口径）。 | — |
| `summary.amzRatio` | `number` | 可选 | Amazon 自营占比（仅近24个月口径）。 | — |
| `summary.fbaRatio` | `number` | 可选 | FBA 占比（仅近24个月口径）。 | — |
| `summary.fbmRatio` | `number` | 可选 | FBM 占比（仅近24个月口径）。 | — |
| `summary.sellerNation` | `string` | 可选 | 头部样本卖家归属地 code（仅近24个月口径）。 | — |
| `summary.sellerNationLabel` | `string` | 可选 | 头部样本卖家归属地（仅近24个月口径）。 | — |
| `summary.sellerRatio` | `number` | 可选 | 头部样本卖家归属地占比（仅近24个月口径）。 | — |
| `summary.returnRatio` | `number` | 可选 | 退货率（仅近24个月口径）。 | — |
| `summary.avgReturnRatio` | `number` | 可选 | 同类目平均退货率（仅近24个月口径）。 | — |
| `summary.searchToPurchaseRatio` | `number` | 可选 | 搜索购买比（仅近24个月口径）。 | — |
| `summary.avgSearchToPurchaseRatio` | `number` | 可选 | 同类目搜索购买比（仅近24个月口径）。 | — |
| `summary.glanceViews` | `integer` | 可选 | 浏览量（仅近24个月口径）。 | — |
| `summary.avgReviews` | `integer` | 可选 | 全商品平均评论数。仅近30天口径。 | — |
| `summary.yoyGrowthRate` | `number` | 可选 | 同比增长率（小数）。两种口径。 | — |
| `summary.annualGrowthRate` | `number` | 可选 | 年增长率（小数）。仅近24个月口径。 | — |
| `summary.avgVolume` | `number` | 可选 | 平均体积。两种口径。 | — |
| `summary.avgWeight` | `number` | 可选 | 平均重量。两种口径。 | — |
| `summary.topProducts` | `integer` | 可选 | TopN 样本商品数。仅近30天口径。 | — |
| `summary.collectFlag` | `integer` | 可选 | 采集标记。仅近30天口径。 | — |
| `summary.top3AvgBsr` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3AvgSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3AvgRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top5AvgBsr` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5AvgSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5AvgRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top10AvgBsr` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10AvgSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10AvgRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top20AvgBsr` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20AvgSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20AvgRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top3ProductSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3BrandSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3SellerSales` | `integer` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3ProductRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3BrandRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3SellerRevenue` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3ProductCrn` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3BrandCrn` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top3SellerCrn` | `number` | 可选 | 头部 3 口径指标。两种口径。 | — |
| `summary.top5ProductSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5BrandSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5SellerSales` | `integer` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5ProductRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5BrandRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5SellerRevenue` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5ProductCrn` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5BrandCrn` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top5SellerCrn` | `number` | 可选 | 头部 5 口径指标。两种口径。 | — |
| `summary.top10ProductSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10BrandSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10SellerSales` | `integer` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10ProductRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10BrandRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10SellerRevenue` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10ProductCrn` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10BrandCrn` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top10SellerCrn` | `number` | 可选 | 头部 10 口径指标。两种口径。 | — |
| `summary.top20ProductSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20BrandSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20SellerSales` | `integer` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20ProductRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20BrandRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20SellerRevenue` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20ProductCrn` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20BrandCrn` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.top20SellerCrn` | `number` | 可选 | 头部 20 口径指标。两种口径。 | — |
| `summary.newCount` | `integer` | 可选 | 新品数量（近 3 个月口径）。 | — |
| `summary.newRatio` | `number` | 可选 | 新品占比（新品数 / 样本数，0-1 小数）。 | — |
| `summary.newAvgSales` | `integer` | 可选 | 新品平均销量。 | — |
| `summary.newSalesRatio` | `number` | 可选 | 新品销量占比（新品总销量 / 类目总销量，0-1 小数）。 | — |
| `monthlyList` | `array<object>` | 可选 | 逐月明细（近24个月口径返回）。 元素说明：近24个月报告的逐月明细条目。 | — |
| `monthlyList[].statMonth` | `integer` | 可选 | 统计月份 yyyyMM。 | — |
| `monthlyList[].hasDetail` | `boolean` | 可选 | 当月是否存在明细数据。 | — |
| `monthlyList[].totalSales` | `integer` | 可选 | 月总销量（类目聚合口径，不区分单个父体/子体）。 | — |
| `monthlyList[].totalRevenue` | `number` | 可选 | 月总销售额。 | — |
| `monthlyList[].avgPrice` | `number` | 可选 | 平均价格。 | — |
| `monthlyList[].weightedAvgPrice` | `number` | 可选 | 加权平均价格。 | — |
| `monthlyList[].avgBsr` | `integer` | 可选 | 平均 BSR。 | — |
| `monthlyList[].products` | `integer` | 可选 | 该月样本商品数（= 所选样本档位 TopN）。 | — |
| `monthlyList[].brands` | `integer` | 可选 | 品牌数。 | — |
| `monthlyList[].sellers` | `integer` | 可选 | 卖家数。 | — |
| `monthlyList[].avgRatings` | `integer` | 可选 | 平均评分数。 | — |
| `monthlyList[].highRatingRatio` | `number` | 可选 | 高评分产品占比。 | — |
| `monthlyList[].top3ProductCrn` | `number` | 可选 | TOP3 商品集中度。 | — |
| `monthlyList[].top10ProductCrn` | `number` | 可选 | TOP10 商品集中度。 | — |
| `monthlyList[].top20ProductCrn` | `number` | 可选 | TOP20 商品集中度。 | — |
| `monthlyList[].top3BrandCrn` | `number` | 可选 | TOP3 品牌集中度。 | — |
| `monthlyList[].top10BrandCrn` | `number` | 可选 | TOP10 品牌集中度。 | — |
| `monthlyList[].top20BrandCrn` | `number` | 可选 | TOP20 品牌集中度。 | — |
| `monthlyList[].top3SellerCrn` | `number` | 可选 | TOP3 卖家集中度。 | — |
| `monthlyList[].top10SellerCrn` | `number` | 可选 | TOP10 卖家集中度。 | — |
| `monthlyList[].top20SellerCrn` | `number` | 可选 | TOP20 卖家集中度。 | — |
| `monthlyList[].sellerTypeTrends` | `array<object>` | 可选 | 卖家类型趋势（FBA/FBM/AMZ）。 | — |
| `monthlyList[].sellerTypeTrends[].dimension` | `string` | 可选 | 维度标识。 | — |
| `monthlyList[].sellerTypeTrends[].asins` | `integer` | 可选 | ASIN 数量。 | — |
| `monthlyList[].sellerTypeTrends[].sales` | `integer` | 可选 | 月销量（类目聚合维度口径，不区分单个父体/子体）。 | — |
| `monthlyList[].sellerTypeTrends[].asinRatio` | `number` | 可选 | ASIN 数量占比。 | — |
| `monthlyList[].sellerTypeTrends[].coverageRate` | `number` | 可选 | 覆盖率。 | — |
| `monthlyList[].sellerTypeTrends[].salesRatio` | `number` | 可选 | 销量占比（类目聚合维度口径）。 | — |
| `monthlyList[].sellerTypeTrends[].efficiencyDiff` | `number` | 可选 | 效率差（销量占比-覆盖率）。 | — |
| `monthlyList[].sellerTypeTrends[].avgRatings` | `integer` | 可选 | 平均评分数。 | — |
| `monthlyList[].sellerTypeTrends[].avgRating` | `number` | 可选 | 平均星级。 | — |
| `monthlyList[].ebcVideoTrends` | `array<object>` | 可选 | A+ 视频趋势。 | — |
| `monthlyList[].ebcVideoTrends[].dimension` | `string` | 可选 | 维度标识。 | — |
| `monthlyList[].ebcVideoTrends[].asins` | `integer` | 可选 | ASIN 数量。 | — |
| `monthlyList[].ebcVideoTrends[].sales` | `integer` | 可选 | 月销量（类目聚合维度口径，不区分单个父体/子体）。 | — |
| `monthlyList[].ebcVideoTrends[].asinRatio` | `number` | 可选 | ASIN 数量占比。 | — |
| `monthlyList[].ebcVideoTrends[].coverageRate` | `number` | 可选 | 覆盖率。 | — |
| `monthlyList[].ebcVideoTrends[].salesRatio` | `number` | 可选 | 销量占比（类目聚合维度口径）。 | — |
| `monthlyList[].ebcVideoTrends[].efficiencyDiff` | `number` | 可选 | 效率差（销量占比-覆盖率）。 | — |
| `monthlyList[].ebcVideoTrends[].avgRatings` | `integer` | 可选 | 平均评分数。 | — |
| `monthlyList[].ebcVideoTrends[].avgRating` | `number` | 可选 | 平均星级。 | — |
| `monthlyList[].sellerNationTrends` | `array<object>` | 可选 | 卖家归属地趋势。 | — |
| `monthlyList[].sellerNationTrends[].dimension` | `string` | 可选 | 维度标识。 | — |
| `monthlyList[].sellerNationTrends[].asins` | `integer` | 可选 | ASIN 数量。 | — |
| `monthlyList[].sellerNationTrends[].sales` | `integer` | 可选 | 月销量（类目聚合维度口径，不区分单个父体/子体）。 | — |
| `monthlyList[].sellerNationTrends[].asinRatio` | `number` | 可选 | ASIN 数量占比。 | — |
| `monthlyList[].sellerNationTrends[].coverageRate` | `number` | 可选 | 覆盖率。 | — |
| `monthlyList[].sellerNationTrends[].salesRatio` | `number` | 可选 | 销量占比（类目聚合维度口径）。 | — |
| `monthlyList[].sellerNationTrends[].efficiencyDiff` | `number` | 可选 | 效率差（销量占比-覆盖率）。 | — |
| `monthlyList[].sellerNationTrends[].avgRatings` | `integer` | 可选 | 平均评分数。 | — |
| `monthlyList[].sellerNationTrends[].avgRating` | `number` | 可选 | 平均星级。 | — |
| `monthlyList[].publishDateTrends` | `array<object>` | 可选 | 上架时长趋势。 | — |
| `monthlyList[].publishDateTrends[].dimension` | `string` | 可选 | 维度标识。 | — |
| `monthlyList[].publishDateTrends[].asins` | `integer` | 可选 | ASIN 数量。 | — |
| `monthlyList[].publishDateTrends[].sales` | `integer` | 可选 | 月销量（类目聚合维度口径，不区分单个父体/子体）。 | — |
| `monthlyList[].publishDateTrends[].asinRatio` | `number` | 可选 | ASIN 数量占比。 | — |
| `monthlyList[].publishDateTrends[].coverageRate` | `number` | 可选 | 覆盖率。 | — |
| `monthlyList[].publishDateTrends[].salesRatio` | `number` | 可选 | 销量占比（类目聚合维度口径）。 | — |
| `monthlyList[].publishDateTrends[].efficiencyDiff` | `number` | 可选 | 效率差（销量占比-覆盖率）。 | — |
| `monthlyList[].publishDateTrends[].avgRatings` | `integer` | 可选 | 平均评分数。 | — |
| `monthlyList[].publishDateTrends[].avgRating` | `number` | 可选 | 平均星级。 | — |
| `monthlyList[].ratingTrends` | `array<object>` | 可选 | 评分值分布趋势。 | — |
| `monthlyList[].ratingTrends[].dimension` | `string` | 可选 | 维度标识。 | — |
| `monthlyList[].ratingTrends[].asins` | `integer` | 可选 | ASIN 数量。 | — |
| `monthlyList[].ratingTrends[].sales` | `integer` | 可选 | 月销量（类目聚合维度口径，不区分单个父体/子体）。 | — |
| `monthlyList[].ratingTrends[].asinRatio` | `number` | 可选 | ASIN 数量占比。 | — |
| `monthlyList[].ratingTrends[].coverageRate` | `number` | 可选 | 覆盖率。 | — |
| `monthlyList[].ratingTrends[].salesRatio` | `number` | 可选 | 销量占比（类目聚合维度口径）。 | — |
| `monthlyList[].ratingTrends[].efficiencyDiff` | `number` | 可选 | 效率差（销量占比-覆盖率）。 | — |
| `monthlyList[].ratingTrends[].avgRatings` | `integer` | 可选 | 平均评分数。 | — |
| `monthlyList[].ratingTrends[].avgRating` | `number` | 可选 | 平均星级。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询类目报告明细：近30天（默认）为基础盘核心统计快照；近24个月为汇总指标 + 24 个月逐月明细。只查一个已知类目的报告明细。不要拿它筛选类目，那是 category_stats_list；不要拿它看分桶结构，那是 category_trend。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
