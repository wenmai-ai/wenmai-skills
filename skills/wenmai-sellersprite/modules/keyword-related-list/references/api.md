# keyword_related_list API 参考

## 调用规范

词找词：根据种子关键词扩展相关关键词列表，返回搜索量、购买量、购买率、竞争度、PPC 竞价、SPR 等指标。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_related_list`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `seedKeyword` | `string` | 是 | 种子词。 | — |
| `searchVolume` | `object` | 否 | 搜索量区间。 | additionalProperties=false |
| `searchVolume.min` | `integer` | 否 | 最小值。 | — |
| `searchVolume.max` | `integer` | 否 | 最大值。 | — |
| `purchaseVolume` | `object` | 否 | 购买量区间。 | additionalProperties=false |
| `purchaseVolume.min` | `integer` | 否 | 最小值。 | — |
| `purchaseVolume.max` | `integer` | 否 | 最大值。 | — |
| `purchaseRate` | `object` | 否 | 购买率区间。 | additionalProperties=false |
| `purchaseRate.min` | `number` | 否 | 最小值。 | — |
| `purchaseRate.max` | `number` | 否 | 最大值。 | — |
| `wordCount` | `object` | 否 | 词长区间（单词个数）。 | additionalProperties=false |
| `wordCount.min` | `integer` | 否 | 最小值。 | — |
| `wordCount.max` | `integer` | 否 | 最大值。 | — |
| `competition` | `object` | 否 | 竞争度区间（商品数口径）。 | additionalProperties=false |
| `competition.min` | `integer` | 否 | 最小值。 | — |
| `competition.max` | `integer` | 否 | 最大值。 | — |
| `ppcBid` | `object` | 否 | PPC 竞价区间。 | additionalProperties=false |
| `ppcBid.min` | `number` | 否 | 最小值。 | — |
| `ppcBid.max` | `number` | 否 | 最大值。 | — |
| `relevancy` | `object` | 否 | 相关度区间。 | additionalProperties=false |
| `relevancy.min` | `number` | 否 | 最小值。 | — |
| `relevancy.max` | `number` | 否 | 最大值。 | — |
| `spr` | `object` | 否 | SPR 区间。 | additionalProperties=false |
| `spr.min` | `integer` | 否 | 最小值。 | — |
| `spr.max` | `integer` | 否 | 最大值。 | — |
| `titleDensity` | `object` | 否 | 标题密度区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `titleDensity.min` | `integer` | 否 | 最小值。 | — |
| `titleDensity.max` | `integer` | 否 | 最大值。 | — |
| `supplyDemandRatio` | `object` | 否 | 供需比区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `supplyDemandRatio.min` | `number` | 否 | 最小值。 | — |
| `supplyDemandRatio.max` | `number` | 否 | 最大值。 | — |
| `adProducts` | `object` | 否 | 广告商品数区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `adProducts.min` | `integer` | 否 | 最小值。 | — |
| `adProducts.max` | `integer` | 否 | 最大值。 | — |
| `searchRank` | `object` | 否 | 搜索排名区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `searchRank.min` | `integer` | 否 | 最小值。 | — |
| `searchRank.max` | `integer` | 否 | 最大值。 | — |
| `avgPrice` | `object` | 否 | 命中商品均价区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `avgPrice.min` | `number` | 否 | 最小值。 | — |
| `avgPrice.max` | `number` | 否 | 最大值。 | — |
| `avgRating` | `object` | 否 | 命中商品平均评分区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `avgRating.min` | `number` | 否 | 最小值。 | — |
| `avgRating.max` | `number` | 否 | 最大值。 | — |
| `avgReviewCount` | `object` | 否 | 命中商品平均评论数区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `avgReviewCount.min` | `integer` | 否 | 最小值。 | — |
| `avgReviewCount.max` | `integer` | 否 | 最大值。 | — |
| `clicks` | `object` | 否 | 点击量区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `clicks.min` | `integer` | 否 | 最小值。 | — |
| `clicks.max` | `integer` | 否 | 最大值。 | — |
| `impressions` | `object` | 否 | 曝光量区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `impressions.min` | `integer` | 否 | 最小值。 | — |
| `impressions.max` | `integer` | 否 | 最大值。 | — |
| `monopolyClickRate` | `object` | 否 | 点击集中度区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `monopolyClickRate.min` | `number` | 否 | 最小值。 | — |
| `monopolyClickRate.max` | `number` | 否 | 最大值。 | — |
| `searchesGrowth` | `object` | 否 | 搜索量增长率区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `searchesGrowth.min` | `number` | 否 | 最小值。 | — |
| `searchesGrowth.max` | `number` | 否 | 最大值。 | — |
| `yearlyGrowthRate` | `object` | 否 | 年度增长率区间。可通过 includeFields 在同一次调用返回。 | additionalProperties=false |
| `yearlyGrowthRate.min` | `number` | 否 | 最小值。 | — |
| `yearlyGrowthRate.max` | `number` | 否 | 最大值。 | — |
| `includeKeywords` | `array<string>` | 否 | 包含关键词过滤。 | maxItems=20 |
| `excludeKeywords` | `array<string>` | 否 | 排除关键词过滤。 | maxItems=20 |
| `keywordBidMatchType` | `string` | 否 | 竞价匹配类型过滤。 | — |
| `departments` | `array<string>` | 否 | 类目节点路径过滤（对齐下游 departmentList）。 | maxItems=20 |
| `amazonChoice` | `boolean` | 否 | 是否 Amazon's Choice 过滤。 | — |
| `extensiveMatch` | `boolean` | 否 | 是否广泛匹配。可通过 includeFields 在同一次调用返回。 | — |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |
| `orderField` | `string` | 否 | 排序字段（下游 KeywordMinerOrderColumns.orderField），缺省 searches；relevancy 映射下游 code 21。 | enum=["searches","purchases","purchase_rate","products","supply_demand_ratio","latest1daysAds","bid","titleDensityExact","cprExact","avg_price","monopoly_click_rate","avg_rating","avg_reviews","relevancy","adProducts7","rank","clicks","impressions","goods_value","cvsShareRate","searches_growth","yearly_growth_rate"] |
| `desc` | `boolean` | 否 | 是否降序，默认 true。 | — |
| `includeFields` | `array<string>` | 否 | 仅控制输出字段，不能传过滤字段；不传或为空时返回默认字段集，可用值以 items.enum 为准。 | maxItems=41；uniqueItems=true；items.enum=["keyword","keywordCn","keywordJp","month","amazonChoice","searchVolume","purchaseVolume","purchaseRate","competition","ppcBid","wordCount","spr","relevancy","titleDensity","supplyDemandRatio","avgPrice","avgRating","adProducts","monopolyClickRate","clicks","impressions","avgReviewCount","searchRank","searchWeeklyRank","searchesGrowth","yearlyGrowthRate","cvsShareRate","bidMin","bidMax","phrasePpc","minPhrasePpc","maxPhrasePpc","broadPpc","minBroadPpc","maxBroadPpc","exactPpc","minExactPpc","maxExactPpc","departments","trends","topAsins"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","seedKeyword":"phone case","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_related_list '{"marketplace":"US","seedKeyword":"phone case","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `items` | `array<object>` | 必需 | 字段含义未在 schema 中说明 | — |
| `items[].keyword` | `string/null` | 可选 | 关键词 | — |
| `items[].keywordCn` | `string/null` | 可选 | 关键词中文。 | — |
| `items[].keywordJp` | `string/null` | 可选 | 关键词日文。 | — |
| `items[].month` | `string/null` | 可选 | 搜索月份，格式以数据源为准。 | — |
| `items[].amazonChoice` | `boolean/null` | 可选 | 是否亚马逊推荐词。 | — |
| `items[].resultStatus` | `string/null` | 可选 | 逐条结果状态：success=命中；PARTIAL=命中但缺关键指标（如搜索量和购买率均为空）。 | — |
| `items[].searchVolume` | `integer/null` | 可选 | 搜索量 | — |
| `items[].purchaseVolume` | `integer/null` | 可选 | 购买量 | — |
| `items[].purchaseRate` | `number/null` | 可选 | 购买率（小数，0.0059 表示 0.59%） | — |
| `items[].competition` | `integer/null` | 可选 | 竞争度（商品数口径） | — |
| `items[].ppcBid` | `number/null` | 可选 | PPC 竞价 | — |
| `items[].wordCount` | `integer/null` | 可选 | 词长 | — |
| `items[].spr` | `integer/null` | 可选 | SPR | — |
| `items[].relevancy` | `number/null` | 可选 | 相关度评分（下游 KeywordMiner relevancy）；分值含义以数据源口径为准，缺失时为 null。 | — |
| `items[].titleDensity` | `integer/null` | 可选 | 标题密度。 | — |
| `items[].supplyDemandRatio` | `number/null` | 可选 | 供需比。 | — |
| `items[].avgPrice` | `number/null` | 可选 | 相关商品均价。 | — |
| `items[].avgRating` | `number/null` | 可选 | 相关商品平均评分。 | — |
| `items[].adProducts` | `integer/null` | 可选 | 广告竞品数。 | — |
| `items[].monopolyClickRate` | `number/null` | 可选 | 点击集中度（小数）。 | — |
| `items[].clicks` | `integer/null` | 可选 | 点击量。 | — |
| `items[].impressions` | `integer/null` | 可选 | 曝光量。 | — |
| `items[].avgReviewCount` | `integer/null` | 可选 | 相关商品平均评论数。 | — |
| `items[].searchRank` | `integer/null` | 可选 | 搜索排名。 | — |
| `items[].searchWeeklyRank` | `integer/null` | 可选 | 周搜索排名。 | — |
| `items[].searchesGrowth` | `number/null` | 可选 | 搜索量增长率（小数）。 | — |
| `items[].yearlyGrowthRate` | `number/null` | 可选 | 年度增长率（小数）。 | — |
| `items[].cvsShareRate` | `number/null` | 可选 | 转化份额（小数）。 | — |
| `items[].bidMin` | `number/null` | 可选 | PPC 竞价下限。 | — |
| `items[].bidMax` | `number/null` | 可选 | PPC 竞价上限。 | — |
| `items[].phrasePpc` | `number/null` | 可选 | 词组匹配 PPC 当前值。 | — |
| `items[].minPhrasePpc` | `number/null` | 可选 | 词组匹配 PPC 下限。 | — |
| `items[].maxPhrasePpc` | `number/null` | 可选 | 词组匹配 PPC 上限。 | — |
| `items[].broadPpc` | `number/null` | 可选 | 广泛匹配 PPC 当前值。 | — |
| `items[].minBroadPpc` | `number/null` | 可选 | 广泛匹配 PPC 下限。 | — |
| `items[].maxBroadPpc` | `number/null` | 可选 | 广泛匹配 PPC 上限。 | — |
| `items[].exactPpc` | `number/null` | 可选 | 精准匹配 PPC 当前值。 | — |
| `items[].minExactPpc` | `number/null` | 可选 | 精准匹配 PPC 下限。 | — |
| `items[].maxExactPpc` | `number/null` | 可选 | 精准匹配 PPC 上限。 | — |
| `items[].departments` | `array<object>/null` | 可选 | 关键词所属类目。 | — |
| `items[].departments[].code` | `string/null` | 可选 | 类目代码。 | — |
| `items[].departments[].label` | `string/null` | 可选 | 类目名称。 | — |
| `items[].trends` | `array<object>/null` | 可选 | 月度搜索趋势。 | — |
| `items[].trends[].month` | `string/null` | 可选 | 趋势月份。 | — |
| `items[].trends[].search` | `integer/null` | 可选 | 该月搜索量。 | — |
| `items[].trends[].searchRank` | `integer/null` | 可选 | 该月搜索排名。 | — |
| `items[].topAsins` | `array<object>/null` | 可选 | 关键词下的头部 ASIN，来源为下游 gkDatas。 | — |
| `items[].topAsins[].asin` | `string/null` | 可选 | ASIN。 | — |
| `items[].topAsins[].imageUrl` | `string/null` | 可选 | 商品图片。 | — |
| `items[].topAsins[].price` | `number/null` | 可选 | 价格。 | — |
| `items[].topAsins[].ratings` | `integer/null` | 可选 | 评分数。 | — |
| `items[].topAsins[].rating` | `number/null` | 可选 | 评分。 | — |
| `items[].topAsins[].title` | `string/null` | 可选 | 商品标题。 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.truncated` | `boolean` | 可选 | 为 true 时表示名单因下游起点上限被截断，不是已经取完。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；没有下一页时省略；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用 | — |
| `page.cursor` | `integer` | 可选 | 当前窗口起点 | — |
| `page.size` | `integer` | 可选 | 当前窗口大小 | — |
| `total` | `integer/null` | 可选 | 扩词结果总条数。 | — |
| `dataMonth` | `string/null` | 可选 | 数据统计月份 yyyyMM。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

词找词：根据种子关键词扩展相关关键词列表，返回搜索量、购买量、购买率、竞争度、PPC 竞价、SPR 等指标。只在用户要相关词、扩词、找更多词时调用。只问种子词自己的当前指标用 keyword_batch_info，问它的历史走势用 keyword_trend。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
