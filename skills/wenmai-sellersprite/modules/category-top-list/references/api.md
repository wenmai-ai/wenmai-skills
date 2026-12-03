# category_top_list API 参考

## 调用规范

查询类目市场 TopN 集中度排名：头部商品、品牌或卖家。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `category_top_list`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `categoryId` | `string` | 是 | 类目节点 ID 完整路径（冒号分隔，如 1055398:284507:289668:289719:3736921）；一级部门节点为单段。深层节点的短节点 ID 会静默查空，请先用 category_search(keyword=类目名) 获取完整路径。 | — |
| `dimension` | `string` | 是 | 排名维度。 | enum=["product","brand","seller"] |
| `dataMonth` | `string` | 否 | 数据归档月份，格式 yyyyMM。只有用户明确要求指定历史月份时才传；不要根据当前日期主动推断。不传或传入未归档月份时，服务端返回最新可用数据。响应中的 dataMonth 是实际使用的月份。 | pattern="^\\d{6}$" |
| `topN` | `integer` | 否 | TopN 数量，缺省 10。 | minimum=1；maximum=100 |
| `newProductMonths` | `integer` | 否 | 新品判定阈值（月）；不传不区分新品。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","categoryId":"172282","dimension":"product"}`

从 Skill 根目录执行 `python3 scripts/query.py category_top_list '{"marketplace":"US","categoryId":"172282","dimension":"product"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dataMonth` | `string` | 必需 | 实际使用的归档月份，格式 yyyyMM。 | — |
| `periodStart` | `string` | 必需 | 排名数据实际覆盖的日期区间起点，格式 yyyy-MM-dd。 | — |
| `periodEnd` | `string` | 必需 | 排名数据实际覆盖的日期区间终点，格式 yyyy-MM-dd。 | — |
| `dimension` | `string` | 必需 | 排名维度。 | — |
| `items` | `array<object>` | 必需 | TopN 排名列表。 | — |
| `items[].brand` | `string` | 可选 | 品牌名；仅品牌维度返回。 | — |
| `items[].sellerName` | `string` | 可选 | 卖家名；仅卖家维度返回。 | — |
| `items[].asin` | `string` | 可选 | ASIN，仅商品维度。 | — |
| `items[].title` | `string` | 可选 | 标题，仅商品维度。 | — |
| `items[].highlight` | `string` | 可选 | 商品副标题，仅商品维度有值时返回。 | — |
| `items[].imageUrl` | `string` | 可选 | 主图链接，仅商品维度。 | — |
| `items[].ranking` | `integer` | 可选 | 排名。 | — |
| `items[].products` | `integer` | 可选 | 商品数。 | — |
| `items[].newProducts` | `integer` | 可选 | 新品数。 | — |
| `items[].newSales` | `integer` | 可选 | 周期内新品销量（类目聚合口径）。 | — |
| `items[].newSalesRatio` | `number` | 可选 | 周期内新品销量占比（类目聚合口径）。 | — |
| `items[].avgPrice` | `number` | 可选 | 均价。 | — |
| `items[].rating` | `number` | 可选 | 评分。 | — |
| `items[].reviews` | `integer` | 可选 | 评分人数（ratings 口径）；多源回退（详情采集值优先，其次月度统计列），null 表示两源均无数据，0 表示两源确认无评论；非文字评论数（with reviews 另见 totalReview 能力规划）。 | — |
| `items[].sales` | `integer` | 可选 | 月销量；商品维度为父体/Listing 口径，品牌/卖家维度为聚合口径。 | — |
| `items[].revenue` | `number` | 可选 | 月销售额；商品维度为父体/Listing 口径，品牌/卖家维度为聚合口径。 | — |
| `items[].salesShare` | `number` | 可选 | 销量占比（父体/Listing 或品牌/卖家聚合口径，视 dimension 而定）。 | — |
| `items[].revenueShare` | `number` | 可选 | 销售额占比。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询类目市场 TopN 集中度排名：头部商品、品牌或卖家。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
