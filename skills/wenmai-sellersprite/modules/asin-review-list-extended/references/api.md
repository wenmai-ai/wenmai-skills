# asin_review_list_extended API 参考

## 调用规范

扩展版 ASIN 评论查询，默认返回最多 500 条；支持 limit 指定 1~500 条。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `asin_review_list_extended`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `asin` | `string` | 是 | 父体或子体 ASIN；服务端归一到父体，评论数据仅支持父体维度，不返回指定子体的独立评论。 | — |
| `star` | `array<integer>` | 否 | 精确星级过滤，可多选；不传不过滤。 | minItems=1；maxItems=5；uniqueItems=true；items.enum=[1,2,3,4,5] |
| `hasMedia` | `boolean` | 否 | true=有图片或视频；false=无图片且无视频；不传不过滤。 | — |
| `purchased` | `boolean` | 否 | VP/实际购买过滤。true=只要已购买，false=只要未购买；不传不过滤。 | — |
| `vine` | `boolean` | 否 | Vine 评论过滤。true=只要 Vine，false=排除 Vine；不传不过滤。 | — |
| `dateFrom` | `string` | 否 | 评论日期下界，格式 yyyy-MM-dd，含当天；不传不过滤。 | pattern="^\\d{4}-\\d{2}-\\d{2}$" |
| `dateTo` | `string` | 否 | 评论日期上界，格式 yyyy-MM-dd，含当天；不传不过滤。 | pattern="^\\d{4}-\\d{2}-\\d{2}$" |
| `offset` | `integer` | 否 | 翻页起点，默认 0。与 limit 一起使用，下一页 offset 加上本次 limit。最大 5000。 | minimum=0；maximum=5000 |
| `sort` | `string` | 否 | 排序方式，默认 DATE_DESC。 | enum=["DATE_DESC","DATE_ASC","STAR_DESC","STAR_ASC","HELPFUL_DESC","HELPFUL_ASC"] |
| `sku` | `string` | 否 | 款式/SKU 关键词过滤；对评论的 skus 数组做大小写不敏感包含匹配，例如 Silver、Color: Silver；不传不过滤。 | — |
| `limit` | `integer` | 否 | 返回条数，默认 500，最大 500；常用于批量获取 TopN 评论。 | minimum=1；maximum=500 |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","asin":"B08GHW4TBS","limit":5}`

从 Skill 根目录执行 `python3 scripts/query.py asin_review_list_extended '{"marketplace":"US","asin":"B08GHW4TBS","limit":5}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 必需 | 站点 | — |
| `asin` | `string` | 必需 | 原样返回调用方输入的 ASIN。 | — |
| `parentAsin` | `string/null` | 必需 | 归一化后的父体 ASIN；父体无法解析时为 null。 | — |
| `returnedReviewCount` | `integer` | 必需 | 本次实际返回评论数 | — |
| `returnedSkuMatchedReviewCount` | `integer/null` | 可选 | 请求指定 sku 时本次实际返回的匹配评论数；不是该 sku 在父体下的全量匹配总数。未指定 sku 时为 null。 | — |
| `retrievedAt` | `string` | 可选 | 本次 MCP 检索时间；不是抓取完成时间。 | — |
| `collectedAt` | `string/null` | 可选 | 下游最近一次成功采集评论的时间；从未采集时为 null。 | — |
| `coverageStartDate` | `string/null` | 可选 | 本次返回评论中最早的评论日期。 | — |
| `coverageEndDate` | `string/null` | 可选 | 本次返回评论中最晚的评论日期。 | — |
| `collectionStatus` | `string` | 可选 | 父体评论采集状态。NOT_COLLECTED=未采集；PARTIAL=部分采集；COMPLETE=采集完成；FETCHING=采集中；STALE=采集完成但覆盖日期落后超过30天；NO_REVIEWS=已采集但无评论。 | enum=["NOT_COLLECTED","PARTIAL","COMPLETE","FETCHING","STALE","NO_REVIEWS"] |
| `totalStoredReviewCount` | `integer/null` | 可选 | 下游当前已落库的父体评论总数。 | — |
| `reviews` | `array<object>` | 必需 | 评论列表，最多 500 条。 | maxItems=500 |
| `reviews[].reviewId` | `string` | 可选 | 评论唯一 ID；主题分类、引用和去重都必须保留该 ID。 | — |
| `reviews[].date` | `string` | 可选 | 评论日期，格式 yyyy-MM-dd。 | — |
| `reviews[].star` | `integer/null` | 可选 | 星级，1～5；解析失败或缺失时为 null。 | — |
| `reviews[].title` | `string` | 可选 | 评论标题。 | — |
| `reviews[].content` | `string` | 可选 | 评论内容。 | — |
| `reviews[].author` | `string` | 可选 | 评论人。 | — |
| `reviews[].purchased` | `boolean` | 可选 | 是否已购买。 | — |
| `reviews[].vine` | `boolean` | 可选 | 是否 Vine 评论。 | — |
| `reviews[].helpful` | `integer` | 可选 | helpful 数。 | — |
| `reviews[].images` | `array<any>/null` | 可选 | 评论图片链接列表；无图片评论时为 null。 | — |
| `reviews[].videos` | `array<any>/null` | 可选 | 评论视频链接列表；无视频评论时为 null。 | — |
| `reviews[].skus` | `array<any>/null` | 可选 | 购买规格，如 Size: 8 Rolls；无规格时为 null。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

扩展版 ASIN 评论查询，默认返回最多 500 条；支持 limit 指定 1~500 条。可能耗时约 2 分钟。仅在用户明确要求扩展版或更完整评论数据时调用，并返回采集时间、覆盖区间与采集状态。空结果不计费。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
