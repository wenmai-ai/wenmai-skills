# asin_prediction_sales API 参考

## 调用规范

查询 ASIN 近 14 个月的逐日与逐月销量、销售额、价格和 BSR 估算（含今天，不预测今天之后）。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `asin_prediction_sales`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `asin` | `string` | 是 | ASIN。 | pattern="^B[0-9A-Z]{9}$" |
| `days` | `integer` | 否 | 可选。缺省返回近 14 个月全部逐日，起点是 13 个月前的月初，含今天。传入时下游只计算含今天在内的最近 N 天，范围 1 到 460。没有估算的日期销量为空。 | minimum=1；maximum=460 |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","asin":"B08GHW4TBS"}`

从 Skill 根目录执行 `python3 scripts/query.py asin_prediction_sales '{"marketplace":"US","asin":"B08GHW4TBS"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `asin` | `string` | 必需 | ASIN | — |
| `days` | `integer` | 必需 | 实际返回的逐日条数，等于 daily 的长度。未传 days 时是近 14 个月窗口内的日点数；传入 days 时不超过该值，且下游只计算这 N 天。销量为空的日期也计入。 | — |
| `dateRange` | `object/null` | 必需 | 实际返回的估算日期窗口；无估算点时为 null。 | additionalProperties=false |
| `dateRange.endDate` | `string` | 可选 | 返回窗口结束日期，格式 yyyy-MM-dd。 | — |
| `dateRange.startDate` | `string` | 可选 | 返回窗口开始日期，格式 yyyy-MM-dd。 | — |
| `daily` | `array<object>` | 必需 | 字段含义未在 schema 中说明 | — |
| `daily[].date` | `string` | 必需 | 自然日，格式 yyyy-MM-dd。窗口含今天，不是未来日期。 | — |
| `daily[].predictedSales` | `number/null` | 必需 | 该日估算销量。无估算时为 null，不是 -1；不预测今天之后；按请求 ASIN 口径，不自动聚合父体全部变体。 | — |
| `daily[].price` | `number/null` | 必需 | 该日估算价格。无估算时为 null，不是 -1。 | — |
| `daily[].amount` | `number/null` | 必需 | 该日估算销售额。无估算时为 null，不是 -1。 | — |
| `daily[].bsr` | `integer/null` | 必需 | 该日估算 BSR。无估算时为 null，不是 -1。 | — |
| `monthly` | `array<object>` | 必需 | 自然月估算序列，按月份升序，日期 yyyy-MM。只覆盖本次下游计算窗口：不传 days 时约为 14 个月，传入 days 时只含这 N 天所跨的月份。无估算或下游 -1 时为 null，不是 -1。 | — |
| `monthly[].date` | `string` | 必需 | 自然月，格式 yyyy-MM。 | — |
| `monthly[].sales` | `number/null` | 可选 | 该月估算销量。无估算或下游 -1 时为 null，不是 -1。 | — |
| `monthly[].amount` | `number/null` | 可选 | 该月估算销售额。无估算或下游 -1 时为 null，不是 -1。换算口径与日销售额相同。 | — |
| `monthly[].price` | `number/null` | 可选 | 该月估算均价。无估算或下游 -1 时为 null，不是 -1。 | — |
| `snapshot` | `object` | 必需 | 商品快照。标题、品牌、主图、评分、评分数、上架日期和类目路径来自 AsinService；categoryId 与 categoryLabel 来自预测类目。不含销量趋势。 | additionalProperties=false |
| `snapshot.asin` | `string` | 必需 | ASIN | — |
| `snapshot.title` | `string/null` | 可选 | 标题 | — |
| `snapshot.brand` | `string/null` | 可选 | 品牌 | — |
| `snapshot.imageUrl` | `string/null` | 可选 | 主图 URL | — |
| `snapshot.rating` | `number/null` | 可选 | 评分 | — |
| `snapshot.ratings` | `integer/null` | 可选 | 评分数，来自 reviews，不是带文字的评论数。 | — |
| `snapshot.availableDate` | `string/null` | 可选 | 上架日期，格式 yyyy-MM-dd。 | — |
| `snapshot.category` | `string/null` | 可选 | nodeLabelPath 的第一段。 | — |
| `snapshot.categoryId` | `string/null` | 可选 | 预测类目节点 id，来自下游 cid。 | — |
| `snapshot.categoryLabel` | `string/null` | 可选 | 预测类目名称，来自下游 cid。 | — |
| `snapshot.nodeIdPath` | `string/null` | 可选 | 类目节点路径 | — |
| `snapshot.nodeLabelPath` | `string/null` | 可选 | 类目名称路径 | — |
| `snapshot.subcategories` | `array<object>/null` | 可选 | 子类目排名。无数据时为 null。 | — |
| `snapshot.subcategories[].rank` | `integer/null` | 可选 | 子类目排名 | — |
| `snapshot.subcategories[].code` | `string/null` | 可选 | 子类目节点 | — |
| `snapshot.subcategories[].label` | `string/null` | 可选 | 子类目名称 | — |
| `summary` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `summary.avgDailySales` | `number/null` | 可选 | 日均估算销量。只统计销量非空的日期，不预测今天之后；按请求 ASIN 口径。 | — |
| `summary.totalPredictedSales` | `number/null` | 可选 | 本次返回的逐日估算销量求和。销量为空的日期不计入，不预测今天之后；按请求 ASIN 口径。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询 ASIN 近 14 个月的逐日与逐月销量、销售额、价格和 BSR 估算（含今天，不预测今天之后）。不传 days 返回全部逐日；传入 days 时下游只计算这 N 天。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
