# category_search API 参考

## 调用规范

查询类目树、类目节点和命中类目；不承担市场商品列表与类目筛选。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `category_search`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keyword` | `string` | 否 | 类目名或产品词，缺省不做关键词过滤。按类目名检索是获取完整节点路径的推荐方式（返回的 categoryId 即完整路径）。 | — |
| `categoryId` | `string` | 否 | 类目节点 ID 完整路径，传入时返回其子类目。深层节点的短节点 ID 无法解析；其他类目工具传短节点 ID 会静默查空。 | — |
| `includeSubcategories` | `boolean` | 否 | 是否包含子类目；缺省包含子类目。 | — |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keyword":"phone case","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py category_search '{"marketplace":"US","keyword":"phone case","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.truncated` | `boolean` | 可选 | 为 true 时表示名单因下游起点上限被截断，不是已经取完。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；没有下一页时省略；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用 | — |
| `page.cursor` | `integer` | 可选 | 字段含义未在 schema 中说明 | — |
| `page.size` | `integer` | 可选 | 字段含义未在 schema 中说明 | — |
| `items` | `array<object>` | 必需 | 字段含义未在 schema 中说明 | — |
| `items[].categoryId` | `string/null` | 可选 | 类目节点 ID 完整路径（可直接用作其他类目工具的 categoryId）。 | — |
| `items[].name` | `string/null` | 可选 | 类目名称 | — |
| `items[].nodePath` | `array<string>/null` | 可选 | 类目路径 | — |
| `items[].productCount` | `integer/null` | 可选 | 类目搜索节点的商品数量（来自 bsr_sales_nearly 表，反映近30天快照的在售商品数，与类目报告/需求报告的商品数口径不同） | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询类目树、类目节点和命中类目；不承担市场商品列表与类目筛选。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
