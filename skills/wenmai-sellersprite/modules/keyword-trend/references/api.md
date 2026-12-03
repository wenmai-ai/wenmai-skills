# keyword_trend API 参考

## 调用规范

查询单个关键词的平台基础趋势：搜索量、购买量、购买率及增长率派生指标。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keyword_trend`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keyword` | `string` | 是 | 关键词。 | — |
| `metrics` | `array<string>` | 是 | 趋势指标，至少一个，不允许重复。searchVolume 序列开头到首个非 0 值之前的月份值为 null（收录前月份，下游逐月填 0 已置空），中段 0 为真实值；词库未收录的词直接报错，不返回全 0 序列。 | minItems=1；maxItems=6；uniqueItems=true；items.enum=["searchVolume","purchaseVolume","purchaseRate","yearlyGrowth","chainGrowth","threeMonthGrowth"] |
| `dateRange` | `object` | 否 | 查询日期窗口；月度粒度按自然月取整。两者同时缺省时基于下游最新可用月份返回最近 36 个自然月；响应中的 dateRange 是实际使用的窗口。 | additionalProperties=false |
| `dateRange.endDate` | `string` | 否 | 结束日期，格式 yyyy-MM-dd。只有用户明确要求指定历史窗口时才传；不要根据当前日期主动推断；不传或晚于下游最新可用月份时截断到最新可用月份。 | — |
| `dateRange.startDate` | `string` | 否 | 开始日期，格式 yyyy-MM-dd。只有用户明确要求指定历史窗口时才传；不要根据当前日期主动推断；不传时为下游最新可用月份往前 36 个自然月。 | — |
| `granularity` | `string` | 否 | 粒度，缺省 MONTH。 | enum=["MONTH"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keyword":"phone case","metrics":["searchVolume"]}`

从 Skill 根目录执行 `python3 scripts/query.py keyword_trend '{"marketplace":"US","keyword":"phone case","metrics":["searchVolume"]}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dateRange` | `object` | 必需 | 实际使用的月度窗口；传入未来/未归档日期时会截断到下游最新可用数据点。 | additionalProperties=false |
| `dateRange.endDate` | `string` | 必需 | 实际使用的结束月份，格式 yyyy-MM。 | — |
| `dateRange.startDate` | `string` | 必需 | 实际使用的开始月份，格式 yyyy-MM。 | — |
| `keywordJp` | `string/null` | 可选 | 关键词日文翻译。下游没有时为 null。 | — |
| `granularity` | `string` | 必需 | 粒度 | enum=["MONTH"] |
| `marketplace` | `string` | 必需 | 站点 | — |
| `keyword` | `string` | 必需 | 关键词 | — |
| `series` | `object` | 必需 | 按指标键组织的趋势序列；只包含本次选择的指标。 | additionalProperties=false |
| `series.searchVolume` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.searchVolume[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM。 | — |
| `series.searchVolume[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.purchaseVolume` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.purchaseVolume[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM。 | — |
| `series.purchaseVolume[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.purchaseRate` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.purchaseRate[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM。 | — |
| `series.purchaseRate[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.yearlyGrowth` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.yearlyGrowth[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM。 | — |
| `series.yearlyGrowth[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.chainGrowth` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.chainGrowth[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM。 | — |
| `series.chainGrowth[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.threeMonthGrowth` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.threeMonthGrowth[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM。 | — |
| `series.threeMonthGrowth[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `keywordCn` | `string/null` | 可选 | 关键词中文翻译。下游没有时为 null。 | — |
| `metrics` | `array<string>` | 必需 | 本次返回的指标 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询单个关键词的平台基础趋势：搜索量、购买量、购买率及增长率派生指标。purchaseRate 为小数（0.0059 表示 0.59%），与 keyword_batch_info / keyword_related_list 同口径。词库未收录的词直接报错（关键词未被月度统计词库收录），不会返回全 0 序列；searchVolume 序列开头到首个非 0 值之前的月份值为 null（收录前月份）。只查一个词的月度序列。只问当月指标时不要查趋势，用 keyword_batch_info；不要用它做扩词。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
