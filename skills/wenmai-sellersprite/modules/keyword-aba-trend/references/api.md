# keyword_aba_trend API 参考

## 调用规范

ABA 趋势：关键词的 ABA 排名、搜索量与 Top3 点击/转化占比历史序列（周/月）。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_aba_trend`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keyword` | `string` | 是 | 关键词。 | — |
| `metrics` | `array<string>` | 否 | 指标白名单；缺省全量返回。 | uniqueItems=true；items.enum=["abaRank","abaSearchVolume","top3ClickShare","top3ConversionShare"] |
| `granularity` | `string` | 否 | 粒度：WEEK / MONTH；缺省 MONTH。WEEK 趋势点为 yyyy-MM-dd，MONTH 趋势点为当月 1 日 yyyy-MM-dd。 | enum=["WEEK","MONTH"] |
| `dateRange` | `object` | 否 | 日期窗口。只有用户明确要求指定历史窗口时才传；不传时基于下游最新可用数据点返回最近 1 年；响应中的 dateRange 是实际使用的窗口。 | additionalProperties=false |
| `dateRange.startDate` | `string` | 否 | 开始日期，格式 yyyy-MM-dd。只有用户明确要求指定历史窗口时才传；不要根据当前日期主动推断；不传时为下游最新可用数据点往前 1 年。 | — |
| `dateRange.endDate` | `string` | 否 | 结束日期，格式 yyyy-MM-dd。只有用户明确要求指定历史窗口时才传；不要根据当前日期主动推断；不传或晚于下游最新可用数据点时截断到最新可用数据点。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keyword":"phone case"}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_aba_trend '{"marketplace":"US","keyword":"phone case"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `keyword` | `string` | 必需 | 关键词 | — |
| `marketplace` | `string` | 必需 | 站点 | — |
| `granularity` | `string` | 必需 | 粒度；WEEK 趋势点为 yyyy-MM-dd，MONTH 趋势点为当月 1 日 yyyy-MM-dd。 | enum=["WEEK","MONTH"] |
| `dateRange` | `object` | 必需 | 实际使用的日期窗口；传入未来/未归档日期时会截断到下游最新可用数据点。 | additionalProperties=false |
| `dateRange.endDate` | `string` | 必需 | 实际使用的结束日期，格式 yyyy-MM-dd。 | — |
| `dateRange.startDate` | `string` | 必需 | 实际使用的开始日期，格式 yyyy-MM-dd。 | — |
| `metrics` | `array<string>` | 必需 | 本次返回的指标 | — |
| `series` | `object` | 必需 | 按指标键组织的 ABA 趋势序列；只包含本次选择的指标。 | additionalProperties=false |
| `series.abaRank` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.abaRank[].date` | `string` | 父对象存在时必需 | 日期，格式 yyyy-MM-dd。 | — |
| `series.abaRank[].value` | `number/null` | 父对象存在时必需 | 趋势点数值；缺失点为 null。 | — |
| `series.abaSearchVolume` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.abaSearchVolume[].date` | `string` | 父对象存在时必需 | 日期，格式 yyyy-MM-dd。 | — |
| `series.abaSearchVolume[].value` | `number/null` | 父对象存在时必需 | 趋势点数值；缺失点为 null。 | — |
| `series.top3ClickShare` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.top3ClickShare[].date` | `string` | 父对象存在时必需 | 日期，格式 yyyy-MM-dd。 | — |
| `series.top3ClickShare[].value` | `number/null` | 父对象存在时必需 | 趋势点数值；缺失点为 null。 | — |
| `series.top3ConversionShare` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.top3ConversionShare[].date` | `string` | 父对象存在时必需 | 日期，格式 yyyy-MM-dd。 | — |
| `series.top3ConversionShare[].value` | `number/null` | 父对象存在时必需 | 趋势点数值；缺失点为 null。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

ABA 趋势：关键词的 ABA 排名、搜索量与 Top3 点击/转化占比历史序列（周/月）。趋势历史仅覆盖头部排名词，长尾词可能无历史。MONTH 趋势点为归档月的 1 日 yyyy-MM-dd，与 keyword_aba_list 的月份标签是同一个月。keyword 锚点为分词 AND 精确匹配（不含词形变体），服务端已自动扩展常见单复数变体（如 mat→mats），不规则复数需配合 keyword_batch_info 交叉。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
