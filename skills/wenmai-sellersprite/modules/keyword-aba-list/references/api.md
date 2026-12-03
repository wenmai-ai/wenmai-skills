# keyword_aba_list API 参考

## 调用规范

ABA 关键词查询：正向查询使用 keyword 或 includeKeywords；反向查询使用 asins。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_aba_list`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 否 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keyword` | `string` | 否 | 正向锚点：关键词筛选。 | — |
| `asins` | `array<string>` | 否 | 反向锚点：批量 ASIN 反查，最多 20 个。只统计传入的当前 ASIN，不展开父体或其他子体。 | maxItems=20 |
| `searchModel` | `integer` | 否 | 可选的榜单过滤：1 热门 / 2 异动 / 3 持续增长 / 4 快速飙升 / 5 潜力 / 6 长尾；不传则不过滤，返回全部匹配关键词（按搜索频率排名升序稳定分页）。 | enum=[1,2,3,4,5,6] |
| `departments` | `array<string>` | 否 | 正向类目过滤。 | — |
| `dateType` | `string` | 否 | 周期类型：WEEK / MONTH；缺省 MONTH。MONTH 支持自定义 yyyyMM 历史月份。 | enum=["WEEK","MONTH"] |
| `date` | `string` | 否 | dateType=WEEK 时为当周周六 yyyyMMdd；dateType=MONTH 时为 yyyyMM。不传时使用最新可用周期；不要根据当前日期主动推断未来周期。MONTH 显式传入尚未归档的月份时，服务端回退默认月表查询，结果可能为空。 | pattern="^(\\d{6}\|\\d{8})$" |
| `searches` | `object` | 否 | 搜索量区间。 | additionalProperties=false |
| `searches.min` | `integer` | 否 | 最小值。 | — |
| `searches.max` | `integer` | 否 | 最大值。 | — |
| `searchRank` | `object` | 否 | 搜索排名区间。 | additionalProperties=false |
| `searchRank.min` | `integer` | 否 | 最小值。 | — |
| `searchRank.max` | `integer` | 否 | 最大值。 | — |
| `rankGrowthRate` | `object` | 否 | 排名增长率区间；0-1 小数，排名提升为正、下降为负。 | additionalProperties=false |
| `rankGrowthRate.min` | `number` | 否 | 最小值。 | — |
| `rankGrowthRate.max` | `number` | 否 | 最大值。 | — |
| `monopolyClickRate` | `object` | 否 | 点击集中度区间。 | additionalProperties=false |
| `monopolyClickRate.min` | `number` | 否 | 最小值。 | — |
| `monopolyClickRate.max` | `number` | 否 | 最大值。 | — |
| `clicks` | `object` | 否 | 点击量区间。 | additionalProperties=false |
| `clicks.min` | `integer` | 否 | 最小值。 | — |
| `clicks.max` | `integer` | 否 | 最大值。 | — |
| `impressions` | `object` | 否 | 曝光量区间。 | additionalProperties=false |
| `impressions.min` | `integer` | 否 | 最小值。 | — |
| `impressions.max` | `integer` | 否 | 最大值。 | — |
| `conversionRate` | `object` | 否 | 转化率区间。 | additionalProperties=false |
| `conversionRate.min` | `number` | 否 | 最小值。 | — |
| `conversionRate.max` | `number` | 否 | 最大值。 | — |
| `wordCount` | `object` | 否 | 词长区间（单词个数）。 | additionalProperties=false |
| `wordCount.min` | `integer` | 否 | 最小值。 | — |
| `wordCount.max` | `integer` | 否 | 最大值。 | — |
| `spr` | `object` | 否 | SPR 区间。 | additionalProperties=false |
| `spr.min` | `integer` | 否 | 最小值。 | — |
| `spr.max` | `integer` | 否 | 最大值。 | — |
| `titleDensity` | `object` | 否 | 标题密度区间。 | additionalProperties=false |
| `titleDensity.min` | `integer` | 否 | 最小值。 | — |
| `titleDensity.max` | `integer` | 否 | 最大值。 | — |
| `excludeKeywords` | `array<string>` | 否 | 排除关键词过滤。 | maxItems=20 |
| `keywordBidMatchType` | `string` | 否 | 竞价匹配类型过滤。 | — |
| `exactFlag` | `boolean` | 否 | 是否精确匹配。 | — |
| `movementMarket` | `boolean` | 否 | 是否异动市场。 | — |
| `includeKeywords` | `array<string>` | 否 | 正向锚点或包含关键词过滤；多值 OR，命中任一；非空时覆盖 keyword；不能与 asins 同时使用；最多 20 项。 | minItems=1；maxItems=20；uniqueItems=true |
| `rankGrowthValue` | `integer` | 否 | 搜索排名增长量过滤；相对上一周期，排名提升为正、下降为负。 | — |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keyword":"phone case","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_aba_list '{"marketplace":"US","keyword":"phone case","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dateType` | `string` | 必需 | 实际命中的周期类型。 | enum=["WEEK","MONTH"] |
| `date` | `string` | 必需 | 实际命中的周期；WEEK 为 yyyyMMdd，MONTH 为 yyyyMM。 | — |
| `items` | `array<object>` | 必需 | 字段含义未在 schema 中说明 | — |
| `items[].keyword` | `string/null` | 可选 | 关键词 | — |
| `items[].keywordCn` | `string/null` | 可选 | 关键词中文。 | — |
| `items[].keywordJp` | `string/null` | 可选 | 关键词日文。 | — |
| `items[].departments` | `array<string>/null` | 可选 | 关键词所属部门。 | — |
| `items[].searches` | `integer/null` | 可选 | 搜索量 | — |
| `items[].purchases` | `integer/null` | 可选 | 购买量 | — |
| `items[].purchaseRate` | `number/null` | 可选 | 购买率 | — |
| `items[].searchRank` | `integer/null` | 可选 | 搜索排名 | — |
| `items[].searchRankGrowthValue` | `integer/null` | 可选 | 搜索排名增长量：排名提升为正，下降为负。 | — |
| `items[].searchRankGrowthRate` | `number/null` | 可选 | 搜索排名增长率：按上一期排名归一；提升为正，如 0.25 表示提升 25%；下降为负，大幅下降时可能低于 -1。 | — |
| `items[].clicks` | `integer/null` | 可选 | 点击量 | — |
| `items[].impressions` | `integer/null` | 可选 | 展示量 | — |
| `items[].monopolyClickRate` | `number/null` | 可选 | 点击集中度 | — |
| `items[].cvsShareRate` | `number/null` | 可选 | 转化份额（小数）。 | — |
| `items[].titleDensityExact` | `integer/null` | 可选 | 标题密度精确值。 | — |
| `items[].cprExact` | `integer/null` | 可选 | CPR 精确值。 | — |
| `items[].avgPrice` | `number/null` | 可选 | 平均价格（站点货币）。 | — |
| `items[].top3Asins` | `array<object>` | 可选 | ABA 点击前三 ASIN 明细（周/月表 n1-n3 口径）：各 ASIN 的点击份额与转化份额，逐个相加应与 top3 聚合值/点击集中度对齐；不足三个时为实际条数。 | — |
| `items[].top3Asins[].asin` | `string/null` | 可选 | ABA 点击前三 ASIN。 | — |
| `items[].top3Asins[].title` | `string/null` | 可选 | 商品标题；部分历史月份可能为 null。 | — |
| `items[].top3Asins[].imageUrl` | `string/null` | 可选 | 商品图片；部分历史月份可能为 null。 | — |
| `items[].top3Asins[].clickShare` | `number/null` | 可选 | 该 ASIN 的 ABA 点击份额。 | — |
| `items[].top3Asins[].conversionShare` | `number/null` | 可选 | 该 ASIN 的 ABA 转化份额。 | — |
| `items[].clickShareRate` | `number/null` | 可选 | 点击分享率；仅 ASIN 反查锚点返回 | — |
| `items[].conversionShareRate` | `number/null` | 可选 | 转化分享率；仅 ASIN 反查锚点返回 | — |
| `items[].conversionType` | `string/null` | 可选 | 反查结果上的转化类型标签，不是查询条件。下游分页后才计算，不能用来保证本页已按类型滤全。 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.truncated` | `boolean` | 可选 | 为 true 时表示名单因下游起点上限被截断，不是已经取完。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；没有下一页时省略；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用 | — |
| `page.cursor` | `integer` | 可选 | 当前窗口起点 | — |
| `page.size` | `integer` | 可选 | 当前窗口大小 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

ABA 关键词查询：正向查询使用 keyword 或 includeKeywords；反向查询使用 asins。includeKeywords 多值 OR，非空时覆盖 keyword，不能与 asins 同时使用。只有用户明确说 ABA、搜索词排名或 ABA 反查时才用。普通「这个 ASIN 的流量词」用 keyword_asin_list，核心词月趋势用 asin_coreKeyword_trend。不要传 conversionType：转化类型只是反查结果上的标签，不是筛选条件。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
