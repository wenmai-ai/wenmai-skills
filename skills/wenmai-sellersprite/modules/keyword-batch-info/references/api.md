# keyword_batch_info API 参考

## 调用规范

简短竞争分析的回答边界：只列数据月份、搜索量、商品数、平均评论数、竞价，以及“这些指标显示竞争压力较大”或“仅凭这些指标不足以判断”的有限判断。不要输出选品或投放策略，不把通用词称为品牌词，不把平均评论数改称头部评论壁垒，不给没有定义的“最高等级”等评级，不添加邀请继续查询的结尾。

未指定月份时省略 month，只提交用户关键词和站点；不根据当前日期补上个月。响应月份就是本次可用数据范围，即使早于当前月，也不改月份再次调用，不猜测归档周期或下次可用日期。

用户只问搜索量和竞争、要求简短时，注明响应 `month`，只报 `searchVolume`、`products`、`avgReviews`、`bid` 及一句基于这些指标的竞争判断，不主动扩词或追问。商品数不是曝光量：`products` 与 `impressions` 不可混用，不编造未返回的数字；`avgReviews` 是平均评论数，不自行改成头部评论数。没有明确口径时，不把点击集中度解释成前三名占比。这些快照指标不能据此断言利润或广告回报，也不能单凭购买率证明真实订单；判断与平台返回值分开表达。

批量查询关键词当月基础指标快照（≤20 词）；不存在的词不返回。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_batch_info`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keywords` | `array<string>` | 是 | 关键词列表，1 到 20 个。 | minItems=1；maxItems=20；uniqueItems=true |
| `month` | `string` | 否 | 数据归档月份，格式 yyyyMM。仅当用户明确要求指定历史月份时才传；不要根据当前日期主动推断。不传时使用服务端默认当前链路。传入未归档月份时，服务端会归一化到最新可用历史月份，响应中的 month 是实际使用的月份。 | pattern="^\\d{6}$" |
| `orderField` | `string` | 否 | 排序字段（下游 KeywordMinerOrderColumns.orderField），缺省 searches；relevancy 映射下游 code 21。 | enum=["searches","purchases","purchase_rate","products","supply_demand_ratio","latest1daysAds","bid","titleDensityExact","cprExact","avg_price","monopoly_click_rate","avg_rating","avg_reviews","relevancy","adProducts7","rank","clicks","impressions","goods_value","cvsShareRate","searches_growth","yearly_growth_rate"] |
| `desc` | `boolean` | 否 | 是否降序，默认 true。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keywords":["phone case"]}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_batch_info '{"marketplace":"US","keywords":["phone case"]}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `month` | `string/null` | 必需 | 实际使用的关键词归档月份，格式 yyyyMM；未传 month 时为 null，表示服务端默认当前链路。 | — |
| `items` | `array<object>` | 必需 | 字段含义未在 schema 中说明 | — |
| `items[].keyword` | `string/null` | 可选 | 关键词 | — |
| `items[].resultStatus` | `string/null` | 可选 | 逐条结果状态：success=命中并返回数据；no_data=未命中占位行。 | enum=["success","no_data"] |
| `items[].searchVolume` | `integer/null` | 可选 | 搜索量 | — |
| `items[].purchaseVolume` | `integer/null` | 可选 | 购买量 | — |
| `items[].purchaseRate` | `number/null` | 可选 | 购买率（小数，0.0059 表示 0.59%） | — |
| `items[].weeklySearchRank` | `integer/null` | 可选 | 周搜索排名 | — |
| `items[].products` | `integer/null` | 可选 | 商品数 | — |
| `items[].supplyDemandRatio` | `number/null` | 可选 | 供需比 | — |
| `items[].bid` | `number/null` | 可选 | PPC 竞价（自然口径当前值） | — |
| `items[].monopolyClickRate` | `number/null` | 可选 | 点击集中度 | — |
| `items[].clicks` | `integer/null` | 可选 | 点击量 | — |
| `items[].impressions` | `integer/null` | 可选 | 曝光量 | — |
| `items[].avgPrice` | `number/null` | 可选 | 平均价格 | — |
| `items[].avgReviews` | `integer/null` | 可选 | 平均评论数 | — |
| `items[].avgRating` | `number/null` | 可选 | 平均星级 | — |
| `items[].wordCount` | `integer/null` | 可选 | 词单词数 | — |
| `items[].cvsShareRate` | `number/null` | 可选 | 转化份额 | — |
| `items[].bidMin` | `number/null` | 可选 | PPC 竞价下限 | — |
| `items[].bidMax` | `number/null` | 可选 | PPC 竞价上限 | — |
| `items[].phrasePpc` | `number/null` | 可选 | 词组匹配 PPC 当前值 | — |
| `items[].minPhrasePpc` | `number/null` | 可选 | 词组匹配 PPC 下限 | — |
| `items[].maxPhrasePpc` | `number/null` | 可选 | 词组匹配 PPC 上限 | — |
| `items[].broadPpc` | `number/null` | 可选 | 广泛匹配 PPC 当前值 | — |
| `items[].minBroadPpc` | `number/null` | 可选 | 广泛匹配 PPC 下限 | — |
| `items[].maxBroadPpc` | `number/null` | 可选 | 广泛匹配 PPC 上限 | — |
| `items[].exactPpc` | `number/null` | 可选 | 精准匹配 PPC 当前值 | — |
| `items[].minExactPpc` | `number/null` | 可选 | 精准匹配 PPC 下限 | — |
| `items[].maxExactPpc` | `number/null` | 可选 | 精准匹配 PPC 上限 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

批量查询关键词当月基础指标快照（≤20 词）；不存在的词不返回。用户问「这个词现在搜索量、购买率多少」时用本工具。要看过去几个月怎么变，用 keyword_trend；要扩出相关词，用 keyword_related_list。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
