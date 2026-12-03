# keyword_conversion_analysis API 参考

## 调用规范

分析关键词的 PPC 点击、转化、ACOS、CPA、竞价等广告口径指标。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_conversion_analysis`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keyword` | `string` | 是 | 关键词。 | — |
| `timeType` | `string` | 是 | 分析周期口径。 | enum=["WEEK","90D"] |
| `matchType` | `string` | 否 | 关键词匹配方式，缺省 PHRASE。 | enum=["PHRASE","BROAD"] |
| `bidMatchType` | `string` | 否 | 竞价匹配类型过滤。 | — |
| `customAvgProductPrice` | `number` | 否 | 自定义商品均价。 | — |
| `nicheMarkets` | `array<string>` | 否 | 细分市场过滤。 | maxItems=20 |
| `includeKeywords` | `array<string>` | 否 | 包含词过滤；不是批量入口，不要传 keywords。 | maxItems=20 |
| `excludeKeywords` | `array<string>` | 否 | 排除词过滤。 | maxItems=20 |
| `searches` | `object` | 否 | 搜索量区间。 | additionalProperties=false |
| `searches.min` | `integer` | 否 | 最小值。 | — |
| `searches.max` | `integer` | 否 | 最大值。 | — |
| `clicks` | `object` | 否 | 点击量区间。 | additionalProperties=false |
| `clicks.min` | `integer` | 否 | 最小值。 | — |
| `clicks.max` | `integer` | 否 | 最大值。 | — |
| `purchases` | `object` | 否 | 购买量区间。 | additionalProperties=false |
| `purchases.min` | `integer` | 否 | 最小值。 | — |
| `purchases.max` | `integer` | 否 | 最大值。 | — |
| `searchConvRate` | `object` | 否 | 搜索转化率区间。 | additionalProperties=false |
| `searchConvRate.min` | `number` | 否 | 最小值。 | — |
| `searchConvRate.max` | `number` | 否 | 最大值。 | — |
| `clickConvRate` | `object` | 否 | 点击转化率区间。 | additionalProperties=false |
| `clickConvRate.min` | `number` | 否 | 最小值。 | — |
| `clickConvRate.max` | `number` | 否 | 最大值。 | — |
| `ppc` | `object` | 否 | PPC 竞价区间。 | additionalProperties=false |
| `ppc.min` | `number` | 否 | 最小值。 | — |
| `ppc.max` | `number` | 否 | 最大值。 | — |
| `cpa` | `object` | 否 | CPA 区间。 | additionalProperties=false |
| `cpa.min` | `number` | 否 | 最小值。 | — |
| `cpa.max` | `number` | 否 | 最大值。 | — |
| `productPrice` | `object` | 否 | 商品价格区间。 | additionalProperties=false |
| `productPrice.min` | `number` | 否 | 最小值。 | — |
| `productPrice.max` | `number` | 否 | 最大值。 | — |
| `acos` | `object` | 否 | ACOS 区间。 | additionalProperties=false |
| `acos.min` | `number` | 否 | 最小值。 | — |
| `acos.max` | `number` | 否 | 最大值。 | — |
| `clickingRate` | `object` | 否 | 点击率区间。 | additionalProperties=false |
| `clickingRate.min` | `number` | 否 | 最小值。 | — |
| `clickingRate.max` | `number` | 否 | 最大值。 | — |
| `conversionRate` | `object` | 否 | 转化率区间。 | additionalProperties=false |
| `conversionRate.min` | `number` | 否 | 最小值。 | — |
| `conversionRate.max` | `number` | 否 | 最大值。 | — |
| `phraseCount` | `object` | 否 | 词组数区间。 | additionalProperties=false |
| `phraseCount.min` | `integer` | 否 | 最小值。 | — |
| `phraseCount.max` | `integer` | 否 | 最大值。 | — |
| `budget` | `object` | 否 | 建议预算区间。 | additionalProperties=false |
| `budget.min` | `number` | 否 | 最小值。 | — |
| `budget.max` | `number` | 否 | 最大值。 | — |
| `orderField` | `string` | 否 | 排序字段：searches/clicks/purchases/searchConvRate/clickConvRate/clickingRate/avgProductPrice；ppc/cpa/acos/budget 需同时指定 bidMatchType，否则下游回退 searches。 | enum=["searches","clicks","purchases","searchConvRate","clickConvRate","clickingRate","avgProductPrice","ppc","cpa","acos","budget"] |
| `desc` | `boolean` | 否 | 是否降序，默认 true。 | — |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keyword":"phone case","timeType":"WEEK","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_conversion_analysis '{"marketplace":"US","keyword":"phone case","timeType":"WEEK","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `items` | `array<object>` | 必需 | 关键词转化分析行。 | — |
| `items[].keyword` | `string` | 可选 | 关键词。 | — |
| `items[].searches` | `integer` | 可选 | 搜索量。 | — |
| `items[].clicks` | `integer` | 可选 | 点击量。 | — |
| `items[].purchases` | `integer` | 可选 | 购买量。 | — |
| `items[].searchConvRate` | `number` | 可选 | 搜索转化率。 | — |
| `items[].clickConvRate` | `number` | 可选 | 点击转化率。 | — |
| `items[].clickingRate` | `number` | 可选 | 点击率。 | — |
| `items[].conversionRate` | `number` | 可选 | 转化率。 | — |
| `items[].phrasePpc` | `number` | 可选 | 词组匹配 PPC。 | — |
| `items[].exactPpc` | `number` | 可选 | 精准匹配 PPC。 | — |
| `items[].broadPpc` | `number` | 可选 | 广泛匹配 PPC。 | — |
| `items[].phraseCpa` | `number` | 可选 | 词组匹配 CPA。 | — |
| `items[].exactCpa` | `number` | 可选 | 精准匹配 CPA。 | — |
| `items[].broadCpa` | `number` | 可选 | 广泛匹配 CPA。 | — |
| `items[].phraseAcos` | `number` | 可选 | 词组匹配 ACOS。 | — |
| `items[].exactAcos` | `number` | 可选 | 精准匹配 ACOS。 | — |
| `items[].broadAcos` | `number` | 可选 | 广泛匹配 ACOS。 | — |
| `items[].avgProductPrice` | `number` | 可选 | 商品均价。 | — |
| `items[].phraseBudget` | `number` | 可选 | 词组匹配建议预算。 | — |
| `items[].exactBudget` | `number` | 可选 | 精准匹配建议预算。 | — |
| `items[].broadBudget` | `number` | 可选 | 广泛匹配建议预算。 | — |
| `items[].phraseCount` | `integer` | 可选 | 词组数量。 | — |
| `items[].dateCycle` | `string` | 可选 | 数据周期。 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.truncated` | `boolean` | 可选 | 为 true 时表示名单因下游起点上限被截断，不是已经取完。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页。 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；无下一页时不返回；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用。 | — |
| `page.cursor` | `integer` | 可选 | 当前 offset 起点。 | — |
| `page.size` | `integer` | 可选 | 每页条数。 | — |
| `resultStatus` | `string/null` | 可选 | 整体查询状态：success=有数据；no_data=无匹配结果。 | enum=["success","no_data",null] |
| `message` | `string/null` | 可选 | 无数据时的说明。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

分析关键词的 PPC 点击、转化、ACOS、CPA、竞价等广告口径指标。searches 为所选时间窗（WEEK/90D）的估算值，与 keyword_trend 的月度口径不同源不同窗，绝对值不可比；可靠的是转化率/CPA/竞价类指标。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
