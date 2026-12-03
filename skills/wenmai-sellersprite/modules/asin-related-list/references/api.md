# asin_related_list API 参考

## 调用规范

查询 ASIN 站内关联流量：组合购买、看了又看、相似对比、关联广告等。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `asin_related_list`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `asin` | `string` | 是 | 目标 ASIN，仅单个。只查询该 ASIN 本身的关联，不展开父体或其他子体。 | pattern="^B[0-9A-Z]{9}$" |
| `relations` | `array<string>` | 否 | 关联类型白名单；只接受 enum 缩写，不要传中文关系名；不传或为空时查全部支持的关联类型。FBT 表示 Frequently Bought Together（组合购买），基于共同购买行为，经常包含跨类目、与目标商品看似无关的商品（配件、赠品、场景性搭配等），这是该数据类型的正常特征，不代表数据质量问题，也不代表语义相似。 | maxItems=14；uniqueItems=true；items.enum=["MIB","FBT","CSI","COB","MIE","BAB","VAV","AVP","BAV","ASF","CPF","BCA","FSA","SP"] |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。 | minimum=0；maximum=3000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100；累计翻页深度（cursor+size）上限 3000。 | minimum=1；maximum=100 |
| `orderField` | `string` | 否 | 排序字段：createdTime=引流时间（默认），relationCount=关联 ASIN 数。 | enum=["createdTime","relationCount"] |
| `desc` | `boolean` | 否 | 是否降序，默认 true。 | — |
| `includeFields` | `array<string>` | 否 | 同成本输出字段裁剪；不传或为空时返回默认字段集。 | maxItems=14；uniqueItems=true；items.enum=["asin","title","highlight","brand","price","currency","rating","reviewCount","monthlySales","relations","pkgDimensions","pkgDimensionType","pkgWeight","pkgVolumeWeights"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","asin":"B08GHW4TBS","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py asin_related_list '{"marketplace":"US","asin":"B08GHW4TBS","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dataMode` | `string` | 必需 | 数据口径：关联流量仅支持近30天数据，固定为 NEAR。 | enum=["NEAR"] |
| `dataMonth` | `string/null` | 必需 | 关联流量仅支持近30天数据，固定为 null。 | — |
| `items` | `array<object>` | 必需 | 字段含义未在 schema 中说明 | — |
| `items[].asin` | `string/null` | 可选 | ASIN | — |
| `items[].title` | `string/null` | 可选 | 标题 | — |
| `items[].highlight` | `string` | 可选 | 商品副标题，有值时返回。 | — |
| `items[].brand` | `string/null` | 可选 | 品牌 | — |
| `items[].price` | `number/null` | 可选 | 当前价格 | — |
| `items[].currency` | `string/null` | 可选 | 币种 | — |
| `items[].rating` | `number/null` | 可选 | 评分 | — |
| `items[].reviewCount` | `integer/null` | 可选 | 评分人数（ratings 口径）；非文字评论数。 | — |
| `items[].monthlySales` | `integer/null` | 可选 | 月销量估算（父体/月度表口径，非 Amazon 公布子体销量） | — |
| `items[].pkgDimensions` | `string/null` | 可选 | 打包尺寸原文（数据源采集文本，含单位）；未采集时为 null。 | — |
| `items[].pkgDimensionType` | `string/null` | 可选 | 打包尺寸类型；未采集时为 null。 | — |
| `items[].pkgWeight` | `string/null` | 可选 | 打包重量原文（数据源采集文本，含单位）；未采集时为 null。 | — |
| `items[].pkgVolumeWeights` | `number/null` | 可选 | 打包体积重量；未采集或无法计算时为 null。 | — |
| `items[].relations` | `array<string>/null` | 可选 | 命中的关联类型；FBT=组合购买，基于共同购买行为，经常包含跨类目、与目标商品看似无关的商品（配件、赠品、场景性搭配等），这是该数据类型的正常特征，不代表数据质量问题，也不代表语义相似 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.truncated` | `boolean` | 可选 | 为 true 时表示名单因下游起点上限被截断，不是已经取完。 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有下一页；仅表示可继续分页，不代表应自动翻页 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；没有下一页时省略；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用 | — |
| `page.cursor` | `integer` | 可选 | 当前窗口起点 | — |
| `page.size` | `integer` | 可选 | 当前窗口大小 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询 ASIN 站内关联流量：组合购买、看了又看、相似对比、关联广告等。仅支持近30天数据，不支持历史月份。结果是 Amazon 行为关联，不代表语义相似；FBT（组合购买）基于共同购买行为，经常包含跨类目、与目标商品看似无关的商品，这是该数据类型的正常特征，不代表数据质量问题，也不代表语义相似。relations 可选，不传时查询全部关联类型。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
