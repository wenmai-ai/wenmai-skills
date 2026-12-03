# ads_insights_lookup API 参考

## 调用规范

查询单个 ASIN（服务端展开变体）的 SP 广告洞察：广告活动、广告组与历史热度。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `ads_insights_lookup`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `asin` | `string` | 是 | 单个 ASIN；可传父体或任一子体，服务端会展开变体。 | — |
| `interval` | `string` | 否 | 统计粒度，缺省 MONTH；下游当前暂不支持 DAY。 | enum=["WEEK","MONTH"] |
| `months` | `integer` | 否 | 回溯月数，缺省 3；仅在未传 startDate/endDate 时生效。 | minimum=1；maximum=12 |
| `campaignId` | `string` | 否 | 广告活动 ID 过滤；入参是 campaignId，不是 campaign。 | — |
| `adId` | `string` | 否 | 广告组 ID 过滤；入参是 adId，不是 adGroup 或 adGroupId。 | — |
| `type` | `string` | 否 | 广告类型过滤。 | — |
| `variation` | `string` | 否 | 变体过滤。 | — |
| `startDate` | `string` | 否 | 自定义日期窗口起点（yyyy-MM-dd）；与 endDate 同时传入时日期优先生效，months 被忽略，实际窗口在响应无法回显时以本参数为准。 | — |
| `endDate` | `string` | 否 | 自定义日期窗口终点（yyyy-MM-dd）。 | — |
| `combination` | `boolean` | 否 | 是否合并展示同一广告活动（按 campaignId 聚合），默认 false。 | — |
| `desc` | `boolean` | 否 | 广告组排序开关（排序键由下游内部决定），缺省 false。 | — |
| `page` | `object` | 否 | 广告组分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","asin":"B08GHW4TBS","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py ads_insights_lookup '{"marketplace":"US","asin":"B08GHW4TBS","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `campaigns` | `array<object>` | 必需 | 广告活动列表。 | — |
| `campaigns[].campaignId` | `string` | 可选 | 广告活动 ID。 | — |
| `campaigns[].type` | `string` | 可选 | 广告类型。 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.truncated` | `boolean` | 可选 | 为 true 时表示名单因下游起点上限被截断，不是已经取完。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页。 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；无下一页时不返回；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用。 | — |
| `page.cursor` | `integer` | 可选 | 当前 offset 起点。 | — |
| `page.size` | `integer` | 可选 | 每页条数。 | — |
| `marketplace` | `string` | 必需 | 站点 | — |
| `groups` | `array<object>` | 必需 | 当前页广告组列表。 | — |
| `groups[].adId` | `string` | 可选 | 广告组 ID。 | — |
| `groups[].campaignId` | `string` | 可选 | 广告活动 ID。 | — |
| `groups[].asin` | `string` | 可选 | 关联 ASIN。 | — |
| `groups[].asinImage` | `string` | 可选 | ASIN 主图。 | — |
| `groups[].type` | `string` | 可选 | 广告类型。 | — |
| `groups[].totalCount` | `integer` | 可选 | 累计关键词数量。 | — |
| `groups[].startDate` | `string` | 可选 | 最早抓取日期。 | — |
| `groups[].lastEffectiveDate` | `string` | 可选 | 最近有效日期。 | — |
| `groups[].firstEffectiveDate` | `string` | 可选 | 最早有效日期。 | — |
| `groups[].history` | `array<object>` | 可选 | 历史周期数据。 | — |
| `groups[].history[].beginDate` | `string` | 可选 | 周期开始日期。 | — |
| `groups[].history[].dateLabel` | `string` | 可选 | 下游日期标签。 | — |
| `groups[].history[].keywordsCount` | `integer` | 可选 | 投放关键词数量。 | — |
| `groups[].history[].endDate` | `string` | 可选 | 周期结束日期。 | — |
| `interval` | `string` | 必需 | 统计粒度 | — |
| `asin` | `string` | 必需 | 输入的单个 ASIN | — |
| `summary` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `summary.campaignCount` | `integer` | 必需 | 广告活动总数。 | — |
| `summary.adCount` | `integer` | 必需 | 广告组总数。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询单个 ASIN（服务端展开变体）的 SP 广告洞察：广告活动、广告组与历史热度。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
