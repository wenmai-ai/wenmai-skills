# keyword_asin_list API 参考

## 调用规范

品找词：根据 1～10 个 ASIN 查询流量关键词列表，返回每个关键词的具体指标和命中 ASIN 明细，并返回整组 ASIN 的分析状态与类型统计。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_asin_list`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `asins` | `array<string>` | 是 | ASIN 集合，1～20 个；服务端去重。只统计传入的当前 ASIN，不会自动展开父体下的其他子体。 | minItems=1；maxItems=20 |
| `dataRange` | `string` | 否 | 时间范围。LAST_30_DAYS=滚动近30天（默认）；MONTH=归档自然月快照。LAST_30_DAYS 禁止传 month；MONTH 可不传 month（返回最新归档月），或传 yyyyMM 指定归档月。不要用 month 表达近30天。 | enum=["LAST_30_DAYS","MONTH"]；default="LAST_30_DAYS" |
| `month` | `string` | 否 | dataRange=MONTH 时使用的归档月份，格式 yyyyMM。dataRange=MONTH 且不传 month 时返回最新归档月；dataRange=LAST_30_DAYS 时禁止传。不要根据当前日期主动推断 month。 | pattern="^\\d{6}$" |
| `trafficWordType` | `array<string>` | 否 | 流量词类型过滤。参数名固定为 trafficWordType（单数是历史命名），值必须是字符串数组，例如 ["ORGANIC","ADS"]；数组内多值 OR。不传表示不过滤；只影响 items，不影响 summary.typeStats。不要传 trafficWordTypes。只统计本次传入的 ASIN（当前变体），不展开同父体的其他子体；整组流量份额只覆盖这些 ASIN。 | minItems=1；maxItems=16；uniqueItems=true；items.enum=["ORGANIC","ADS","AMAZON_CHOICE","EDITORIAL_RECOMMENDATION","FOUR_STAR","HIGHLY_RATED","SPONSOR_BRAND","SPONSOR_VIDEO","PRIMARY","PRECISE","PRECISE_LONG_TAIL","EFFECTIVE","CONVERSION_EXCELLENT","CONVERSION_STABLE","CONVERSION_LOST","INVALID"] |
| `orderField` | `string` | 否 | 排序字段。trafficShare=组级流量份额，默认；searches=月搜索量；relationAsin=命中的输入 ASIN 数；searchesRank=ABA 排名；purchases=月购买量；purchaseRate=购买率；spr=SPR；titleDensity=标题密度；products=商品数；supplyDemandRatio=供需比；adProducts=近7天广告竞品数；monopolyClickRate=点击集中度；bid=PPC 竞价。 | enum=["trafficShare","searches","relationAsin","searchesRank","purchases","purchaseRate","spr","titleDensity","products","supplyDemandRatio","adProducts","monopolyClickRate","bid"] |
| `variationScope` | `string` | 否 | 变体范围。CURRENT=只查传入的 ASIN，默认；ALL_VARIATIONS=先展开同父体下全部变体再反查；BEST_SELLING_VARIATIONS=先换成畅销变体再反查。 | enum=["CURRENT","ALL_VARIATIONS","BEST_SELLING_VARIATIONS"] |
| `orderDesc` | `boolean` | 否 | 是否降序；入参是 orderDesc，不是 desc。不传时 true。 | — |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0；cursor + size 不能超过 3000。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |
| `includeFields` | `array<string>` | 否 | items 输出字段裁剪。不传或为空时返回默认字段集；只影响 items，不影响 summary 和 page。只传调用方需要的字段。 | minItems=1；maxItems=26；uniqueItems=true；items.enum=["keyword","searchVolume","searchesRank","trafficShare","trafficWordTypes","purchases","purchaseRate","clicks","impressions","products","supplyDemandRatio","bid","ppc","avgPrice","avgRating","avgReviews","titleDensity","spr","monopolyClickRate","adProducts","updatedTime","bestRank","bestAdRank","matchedAsins","clickShareRate","conversionShareRate"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","asins":["B08GHW4TBS"],"page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_asin_list '{"marketplace":"US","asins":["B08GHW4TBS"],"page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `snapshotTime` | `string/null` | 可选 | 查询响应生成时间，不是归档数据生成时间。 | — |
| `periodStart` | `string/null` | 可选 | 统计窗口起始时间。LAST_30_DAYS 为 now-30d；MONTH 为归档月首日。 | — |
| `items` | `array<object>` | 必需 | 关键词具体数据列表。 | — |
| `items[].keyword` | `string` | 可选 | 关键词。 | — |
| `items[].searchVolume` | `integer` | 可选 | 月度搜索量估算；dataRange 只决定关键词集合/快照，不把该字段改成近30天搜索量。 | — |
| `items[].searchesRank` | `integer` | 可选 | 各命中 ASIN 中最优的周搜索量排名（数值越小越优）。 | — |
| `items[].trafficShare` | `number` | 可选 | 该词在整组 ASIN 上的流量合计 / 整组 ASIN 全部词总流量（0-1 小数）；分母不受 trafficWordType 过滤影响。 | — |
| `items[].trafficWordTypes` | `array<string>` | 可选 | 命中的 16 类流量词类型。 | — |
| `items[].purchases` | `integer` | 可选 | 该词在该 ASIN 行上的原始购买量；多 ASIN 时取最大值，不代表按 ASIN 相加。 | — |
| `items[].purchaseRate` | `number` | 可选 | 购买率（0-1 小数；多 ASIN 命中时取最大值）。 | — |
| `items[].clicks` | `integer` | 可选 | 该词在该 ASIN 行上的原始点击量；多 ASIN 时取最大值，不代表按 ASIN 相加。 | — |
| `items[].impressions` | `integer` | 可选 | 该词在该 ASIN 行上的原始曝光量；多 ASIN 时取最大值，不代表按 ASIN 相加。 | — |
| `items[].products` | `integer` | 可选 | 关键词搜索结果中的商品/竞品数；多 ASIN 命中时取最大值。 | — |
| `items[].supplyDemandRatio` | `number` | 可选 | 供需比；多 ASIN 命中时取最大值。 | — |
| `items[].bid` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `items[].bid.value` | `number` | 可选 | 建议竞价（站点货币）。 | — |
| `items[].bid.min` | `number` | 可选 | 建议竞价下限（站点货币）。 | — |
| `items[].bid.max` | `number` | 可选 | 建议竞价上限（站点货币）。 | — |
| `items[].ppc` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `items[].ppc.phrase` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `items[].ppc.phrase.min` | `number` | 可选 | PPC 竞价下限（站点货币）。 | — |
| `items[].ppc.phrase.max` | `number` | 可选 | PPC 竞价上限（站点货币）。 | — |
| `items[].ppc.phrase.value` | `number` | 可选 | PPC 竞价（站点货币）。 | — |
| `items[].ppc.exact` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `items[].ppc.exact.min` | `number` | 可选 | PPC 竞价下限（站点货币）。 | — |
| `items[].ppc.exact.max` | `number` | 可选 | PPC 竞价上限（站点货币）。 | — |
| `items[].ppc.exact.value` | `number` | 可选 | PPC 竞价（站点货币）。 | — |
| `items[].ppc.broad` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `items[].ppc.broad.min` | `number` | 可选 | PPC 竞价下限（站点货币）。 | — |
| `items[].ppc.broad.max` | `number` | 可选 | PPC 竞价上限（站点货币）。 | — |
| `items[].ppc.broad.value` | `number` | 可选 | PPC 竞价（站点货币）。 | — |
| `items[].avgPrice` | `number` | 可选 | 平均商品价（站点货币）；多 ASIN 命中时取最大值。 | — |
| `items[].avgRating` | `number` | 可选 | 平均评分；多 ASIN 命中时取最大值。 | — |
| `items[].avgReviews` | `integer` | 可选 | 平均评分数；多 ASIN 命中时取最大值。 | — |
| `items[].titleDensity` | `number` | 可选 | 关键词在商品标题中的精确密度；多 ASIN 命中时取最大值。 | — |
| `items[].spr` | `integer` | 可选 | CPR/SPR 估算值，表示进入自然首页所需的目标销量周期。 | — |
| `items[].monopolyClickRate` | `number` | 可选 | Top3 点击集中度/点击垄断度（0-1 小数）。 | — |
| `items[].adProducts` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `items[].adProducts.last1d` | `integer` | 可选 | 近 1 天广告竞品数。 | — |
| `items[].adProducts.last7d` | `integer` | 可选 | 近 7 天广告竞品数。 | — |
| `items[].adProducts.last30d` | `integer` | 可选 | 近 30 天广告竞品数。 | — |
| `items[].updatedTime` | `string` | 可选 | 关键词分析快照更新时间。 | — |
| `items[].bestRank` | `integer` | 可选 | 多 ASIN 下最优自然排名。 | — |
| `items[].bestAdRank` | `integer` | 可选 | 多 ASIN 下最优广告排名；无广告排名时不输出。 | — |
| `items[].clickShareRate` | `number` | 可选 | 点击份额（0-1 小数）；当前 keyword_asin_list 分页链路通常不填充。 | — |
| `items[].conversionShareRate` | `number` | 可选 | 转化份额（0-1 小数）；当前 keyword_asin_list 分页链路通常不填充。 | — |
| `items[].matchedAsins` | `array<object>` | 可选 | 该关键词命中的输入 ASIN 明细。 | — |
| `items[].matchedAsins[].asin` | `string` | 可选 | 命中的输入 ASIN。 | — |
| `items[].matchedAsins[].rank` | `integer` | 可选 | 该 ASIN 在该 keyword 下的自然排名。 | — |
| `items[].matchedAsins[].adRank` | `integer/null` | 可选 | 该 ASIN 在该 keyword 下的广告排名；无广告排名时为 null。 | — |
| `items[].matchedAsins[].adRankTime` | `string/null` | 可选 | 广告排名更新时间。 | — |
| `items[].matchedAsins[].trafficShare` | `number` | 可选 | 该 ASIN 在该 keyword 下的流量占比。 | — |
| `items[].matchedAsins[].searchVolume` | `integer` | 可选 | keyword 级搜索量。 | — |
| `items[].matchedAsins[].clicks` | `integer` | 可选 | 该 ASIN 的点击量。 | — |
| `items[].matchedAsins[].impressions` | `integer` | 可选 | 该 ASIN 的曝光量。 | — |
| `items[].matchedAsins[].purchases` | `integer` | 可选 | 该 ASIN 的购买量。 | — |
| `items[].matchedAsins[].purchaseRate` | `number` | 可选 | 该 ASIN 的购买率。 | — |
| `items[].matchedAsins[].top3ClickingRate` | `number` | 可选 | 该 ASIN 的 Top3 点击率。 | — |
| `items[].matchedAsins[].top3ConversionRate` | `number` | 可选 | 该 ASIN 的 Top3 转化率。 | — |
| `items[].matchedAsins[].naturalRatio` | `number/null` | 可选 | 该 ASIN 在该 keyword 下的自然流量占比（0-1 小数；按该词在该 ASIN 下的流量分布计算，缺失时为 null）。 | — |
| `items[].matchedAsins[].adRatio` | `number/null` | 可选 | 该 ASIN 在该 keyword 下的广告流量占比（0-1 小数；按该词在该 ASIN 下的流量分布计算，缺失时为 null）。 | — |
| `items[].matchedAsins[].imageUrl` | `string/null` | 可选 | 命中 ASIN 的商品缩略图。 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.truncated` | `boolean` | 可选 | 为 true 时表示名单因下游起点上限被截断，不是已经取完。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页。 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；无下一页时不返回；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用。 | — |
| `page.cursor` | `integer` | 可选 | 当前 offset 起点。 | — |
| `page.size` | `integer` | 可选 | 每页条数。 | — |
| `periodEnd` | `string/null` | 可选 | 统计窗口结束时间。LAST_30_DAYS 为 now；MONTH 为归档月末。 | — |
| `summary` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `summary.asins` | `array<object>` | 必需 | 每个输入 ASIN 的分析状态。 | — |
| `summary.asins[].asin` | `string` | 必需 | 输入 ASIN。 | — |
| `summary.asins[].analyzed` | `boolean` | 必需 | 当前 dataRange/dataMonth 下是否已有可用分析快照；LAST_30_DAYS 表示近30天口径。 | — |
| `summary.allAnalyzed` | `boolean` | 必需 | 当前 dataRange/dataMonth 下所有输入 ASIN 是否均已分析。 | — |
| `summary.analyzedAsinCount` | `integer` | 必需 | 已分析 ASIN 数量。 | — |
| `summary.keywordCount` | `integer` | 可选 | 已分析 ASIN 集合命中的 distinct keyword 数量。 | — |
| `summary.typeStats` | `object` | 可选 | 整组命中关键词的类型统计；对应当前 dataRange/dataMonth，不受 trafficWordType 过滤影响。 | additionalProperties=false |
| `summary.typeStats.month` | `string/null` | 可选 | MONTH 口径的统计月份 yyyyMM；LAST_30_DAYS 时省略。顶层 dataMonth 是权威口径。 | — |
| `summary.typeStats.natural` | `integer` | 可选 | 自然搜索词数量。 | — |
| `summary.typeStats.ac` | `integer` | 可选 | Amazon Choice 词数量。 | — |
| `summary.typeStats.er` | `integer` | 可选 | Editorial Recommendation 词数量。 | — |
| `summary.typeStats.fourStar` | `integer` | 可选 | Four Star 词数量。 | — |
| `summary.typeStats.hr` | `integer` | 可选 | Highly Rated 词数量。 | — |
| `summary.typeStats.sponsorBrand` | `integer` | 可选 | Sponsor Brand 词数量。 | — |
| `summary.typeStats.sponsorVideo` | `integer` | 可选 | Sponsor Video 词数量。 | — |
| `summary.typeStats.sp` | `integer` | 可选 | SP 广告词数量。 | — |
| `summary.typeStats.primary` | `integer` | 可选 | 主要流量词数量。 | — |
| `summary.typeStats.precise` | `integer` | 可选 | 精准流量词数量。 | — |
| `summary.typeStats.preciseLongTail` | `integer` | 可选 | 精准长尾词数量。 | — |
| `summary.typeStats.effectiveConversion` | `integer` | 可选 | 有效转化词数量。 | — |
| `summary.typeStats.conversionGood` | `integer` | 可选 | 转化优质词数量。 | — |
| `summary.typeStats.conversionStable` | `integer` | 可选 | 转化平稳词数量。 | — |
| `summary.typeStats.conversionLost` | `integer` | 可选 | 转化流失词数量。 | — |
| `summary.typeStats.invalid` | `integer` | 可选 | 无效曝光词数量。 | — |
| `summary.organicShare` | `number` | 可选 | 自然词数量占 keywordCount 的比例（0-1 小数）。 | — |
| `summary.adShare` | `number` | 可选 | 至少命中任一广告类型的关键词数量占 keywordCount 的比例（0-1 小数）。 | — |
| `dataMonth` | `string/null` | 可选 | MONTH 口径的归档月份 yyyyMM；LAST_30_DAYS 为 null。 | — |
| `dataRange` | `string` | 必需 | 实际查询维度：LAST_30_DAYS=滚动近30天；MONTH=数据归档月。 | enum=["LAST_30_DAYS","MONTH"] |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

品找词：根据 1～10 个 ASIN 查询流量关键词列表，返回每个关键词的具体指标和命中 ASIN 明细，并返回整组 ASIN 的分析状态与类型统计。用户要近30天/最新数据时使用默认 dataRange=LAST_30_DAYS，不要传 month；查历史归档月时传 dataRange=MONTH，可选传 month。未分析 ASIN 不贡献结果。analyzed=true 仅代表分析完成，不保证命中关键词；结果为空时可与 asin_coreKeyword_trend 交叉验证。词库未收录的 ASIN 返回空结果，属数据覆盖缺口，不代表该 ASIN 无流量词。用户只问「这个 ASIN 有哪些流量词 / 出词列表」时用本工具。不要用它查核心词的月度搜索量走势，那是 asin_coreKeyword_trend；也不要做 ABA 排名反查，那是 keyword_aba_list。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
