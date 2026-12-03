# keyword_google_trend API 参考

## 调用规范

查询关键词的 Google Trends 搜索热度序列（Web / Shopping）。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_google_trend`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keyword` | `string` | 是 | 关键词。 | — |
| `gprop` | `string` | 否 | Google 搜索来源，缺省 WEB。 | enum=["WEB","SHOPPING"] |
| `dateRange` | `object` | 否 | 查询日期窗口；跨度最长 5 年。 | additionalProperties=false |
| `dateRange.endDate` | `string` | 否 | 结束日期，格式 yyyy-MM-dd；缺省为当前日期。 | — |
| `dateRange.startDate` | `string` | 否 | 开始日期，格式 yyyy-MM-dd；缺省为当前日期 - 5 年。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keyword":"phone case"}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_google_trend '{"marketplace":"US","keyword":"phone case"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `keyword` | `string` | 必需 | 关键词 | — |
| `marketplace` | `string` | 必需 | 站点 | — |
| `link` | `string/null` | 可选 | Google 趋势页面链接。下游没有时为 null。 | — |
| `gprop` | `string` | 必需 | 搜索来源 | — |
| `requestedStartDate` | `string` | 必需 | 请求窗口起点，格式 yyyy-MM-dd。 | — |
| `requestedEndDate` | `string` | 必需 | 请求窗口终点，格式 yyyy-MM-dd。 | — |
| `coverageStartDate` | `string/null` | 必需 | 有效非空数据的实际覆盖起点；无有效数据时为 null。 | — |
| `coverageEndDate` | `string/null` | 必需 | 有效非空数据的实际覆盖终点；无有效数据时为 null。 | — |
| `dataStatus` | `string` | 必需 | OK=采样点都有值，且最后一点距请求终点不超过 14 天；PARTIAL=窗口内有明确缺数的采样点；TRUNCATED=最后有效点早于请求终点超过 14 天；NO_DATA=无有效数据。周频缺日不算缺失。 | enum=["OK","PARTIAL","TRUNCATED","NO_DATA"] |
| `nonNullPointCount` | `integer` | 必需 | 有效数据点数量。 | — |
| `nullPointCount` | `integer` | 必需 | 窗口内下游明确返回但没有热度的采样点数量，不包括未采样的日历天。 | — |
| `coverageRate` | `number/null` | 必需 | 有效采样点 / 窗口内实际采样点，0-1 小数；不按日历天数计算。 | — |
| `series` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `series.interest` | `array<object>` | 必需 | Google Trends 热度序列。 | — |
| `series.interest[].date` | `string` | 必需 | 日期，格式 yyyy-MM-dd。 | — |
| `series.interest[].value` | `integer/null` | 必需 | 热度指数。series 只包含有数值的采样点，不把周频数据补成每天一个 null。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询关键词的 Google Trends 搜索热度序列（Web / Shopping）。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
