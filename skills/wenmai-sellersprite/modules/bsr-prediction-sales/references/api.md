# bsr_prediction_sales API 参考

## 调用规范

根据 Amazon 指定市场下的一级类目节点和大类 BSR 排名，预测该 BSR 在当前类目中的日销量和近 30 天销量；estMonSales 为日销量 ×30 的估算口径，非逐日求和。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `bsr_prediction_sales`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `categoryId` | `string` | 是 | 一级类目节点 id，查产品类目返回。 | — |
| `bsr` | `integer` | 是 | 大类 BSR 排名，1 到 10000000。 | minimum=1；maximum=10000000 |
| `includeFields` | `array<string>` | 否 | 按 includeFields 裁剪输出。不传或为空时返回默认字段：marketplace、categoryId、categoryLabel、bsr、estDailySales、estMonSales、rankItems。rankSales、curveSales、linerParams 为 BSR 区间明细，需显式选择。 | maxItems=10；uniqueItems=true；items.enum=["marketplace","categoryId","categoryLabel","bsr","estDailySales","estMonSales","rankSales","rankItems","curveSales","linerParams"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","categoryId":"172282","bsr":1}`

从 Skill 根目录执行 `python3 scripts/query.py bsr_prediction_sales '{"marketplace":"US","categoryId":"172282","bsr":1}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 可选 | 站点代码。 | — |
| `categoryId` | `string` | 可选 | 一级类目节点 id。 | — |
| `categoryLabel` | `string/null` | 可选 | 类目名称。下游没有时为 null。 | — |
| `bsr` | `integer` | 可选 | 查询的大类 BSR 排名。 | — |
| `estDailySales` | `number/null` | 可选 | 预测日销量（估算口径）。 | — |
| `estMonSales` | `number/null` | 可选 | 预测近 30 天销量（下游口径为 estDailySales × 30，非逐日求和）。 | — |
| `rankSales` | `object/null` | 可选 | xgboost 排序销量曲线；BSR 范围 [bsr-1000, bsr+1000]，最小 1。 key 为 BSR（字符串），value 为该 BSR 的预测日销量；未选择该字段或无数据时为 null。 | additionalProperties={"type":"number"} |
| `rankItems` | `array<object>/null` | 可选 | 附近 BSR 的日销和月销，按 BSR 升序。无数据时为 null。 | — |
| `rankItems[].estDailySales` | `number/null` | 可选 | 该 BSR 的预测日销。 | — |
| `rankItems[].estMonthSales` | `number/null` | 可选 | 该 BSR 的预测月销，口径为日销 × 30。 | — |
| `rankItems[].bsr` | `integer` | 可选 | 附近 BSR。 | — |
| `curveSales` | `object/null` | 可选 | curve 排序销量曲线；范围同 rankSales。 key 为 BSR（字符串），value 为该 BSR 的预测日销量；未选择该字段或无数据时为 null。 | additionalProperties={"type":"number"} |
| `linerParams` | `array<number>/null` | 可选 | 一次函数参考线参数 [w, b]，daily_sales = w * daily_bsr + b。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

根据 Amazon 指定市场下的一级类目节点和大类 BSR 排名，预测该 BSR 在当前类目中的日销量和近 30 天销量；estMonSales 为日销量 ×30 的估算口径，非逐日求和。rankSales/curveSales/linerParams 为 BSR 区间明细，需通过 includeFields 显式选择。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
