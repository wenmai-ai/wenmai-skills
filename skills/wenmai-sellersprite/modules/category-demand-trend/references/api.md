# category_demand_trend API 参考

## 调用规范

查询类目近24个月行业需求及趋势：关键词分页（最多 2000 个，支持 page 翻页）与第 1 页默认 Top10 关键词的 24 个月历史搜索量趋势（trendList 仅第 1 页返回，page>1 时为空数组）。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `category_demand_trend`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `categoryId` | `string` | 是 | 类目节点 ID 完整路径（冒号分隔，如 1055398:284507:289668:289719:3736921）；深层节点的短节点 ID 传给下游会静默查空，请先用 category_search(keyword=类目名) 获取完整路径。 | — |
| `sampleCount` | `integer` | 否 | 样本档位 100/200/300/400/500，默认 100。 | minimum=100；maximum=500 |
| `page` | `integer` | 否 | 关键词列表页码，默认 1；page>1 时返回纯关键词列表（trendList 为空数组）。 page*size <= 3000；每次调用只返回一页。hasNextPage 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才递增 page。 | minimum=1；maximum=3000 |
| `size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |
| `marketPeriod` | `string` | 否 | 市场周期编码：N/I/D/S1..S12，可选，用于筛选关键词。 | — |
| `includeKeywords` | `string` | 否 | 包含关键词；这是一个字符串，不是数组。多个用英文逗号分隔，按 OR 模糊匹配，可选。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","categoryId":"172282"}`

从 Skill 根目录执行 `python3 scripts/query.py category_demand_trend '{"marketplace":"US","categoryId":"172282"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `keywordPage` | `object` | 必需 | 左侧关键词分页（默认第一页）。 | additionalProperties=false |
| `keywordPage.page` | `integer` | 可选 | 当前页码。 | — |
| `keywordPage.size` | `integer` | 可选 | 每页条数。 | — |
| `keywordPage.total` | `integer` | 可选 | 关键词总数（最多 2000）。 | — |
| `keywordPage.hasNextPage` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动递增 page。 | — |
| `keywordPage.items` | `array<object>` | 可选 | 关键词列表。 | — |
| `keywordPage.items[].keyword` | `string` | 可选 | 关键词。 | — |
| `keywordPage.items[].keywordCn` | `string` | 可选 | 关键词中文。 | — |
| `keywordPage.items[].keywordJp` | `string` | 可选 | 关键词日文。 | — |
| `keywordPage.items[].searches` | `integer` | 可选 | 最近30天月搜索量，用于默认排序。 | — |
| `keywordPage.items[].marketPeriod` | `string` | 可选 | 市场周期编码：N/I/D/S1..S12。 | — |
| `keywordPage.items[].trendList` | `array<object>` | 可选 | 近24个月历史搜索量趋势；仅第 1 页（或缺省 page）返回，page>1 的翻页页为空数组。 | — |
| `keywordPage.items[].trendList[].month` | `integer` | 可选 | 月份 yyyyMM。 | — |
| `keywordPage.items[].trendList[].searches` | `integer` | 可选 | 搜索量。 | — |
| `trendList` | `array<object>` | 必需 | 右侧默认展示的 Top10 关键词及近24个月历史搜索量趋势。 | — |
| `trendList[].keyword` | `string` | 可选 | 关键词。 | — |
| `trendList[].keywordCn` | `string` | 可选 | 关键词中文。 | — |
| `trendList[].keywordJp` | `string` | 可选 | 关键词日文。 | — |
| `trendList[].searches` | `integer` | 可选 | 最近30天月搜索量，用于默认排序。 | — |
| `trendList[].marketPeriod` | `string` | 可选 | 市场周期编码：N/I/D/S1..S12。 | — |
| `trendList[].trendList` | `array<object>` | 可选 | 近24个月历史搜索量趋势；仅第 1 页（或缺省 page）返回，page>1 的翻页页为空数组。 | — |
| `trendList[].trendList[].month` | `integer` | 可选 | 月份 yyyyMM。 | — |
| `trendList[].trendList[].searches` | `integer` | 可选 | 搜索量。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询类目近24个月行业需求及趋势：关键词分页（最多 2000 个，支持 page 翻页）与第 1 页默认 Top10 关键词的 24 个月历史搜索量趋势（trendList 仅第 1 页返回，page>1 时为空数组）。词池来自 top ASIN 销量拓展，可能混入跨类目或无关关键词，使用时需自行做相关性过滤。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
