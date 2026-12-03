# asin_detail API 参考

## 调用规范

只查名称、目前价格和评分时，`includeFields` 使用 `["title","price","currency","rating","recordUpdatedAt"]`，并说明记录日期。`resultStatus` 只属于响应，不能加入 `includeFields`；请求字段只从请求表的枚举选择，不能从响应表反推。未要求优惠时不追加 coupon 或其他指标。

按 1～20 个 ASIN 批量查询商品基础详情，包括标题、品牌、价格、评分、销量、BSR、变体等信息。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `asin_detail`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `asins` | `array<string>` | 是 | 待查询的 ASIN 列表，1～20 个。 | minItems=1；maxItems=20；uniqueItems=true；items.pattern="^B[0-9A-Z]{9}$" |
| `marketplace` | `string` | 是 | 站点代码。 | enum=["DE","AE","IN","JP","IT","MX","FR","ES","BR","AU","UK","US","CA"] |
| `includeFields` | `array<string>` | 否 | 同成本输出字段裁剪；不传或为空时返回默认字段集。 | maxItems=42；uniqueItems=true；items.enum=["asin","marketplace","title","highlight","brand","categoryId","categoryPath","price","currency","rating","reviewCount","totalReview","bsr","seller","fulfillment","parentAsin","dimensions","weight","availableDate","recordUpdatedAt","variationList","imageUrl","zoomImageUrl","bullets","overviews","badges","lqs","coupon","subcategories","asinUrl","brandUrl","bsrId","bsrLabel","firstRatingDate","primePrice","deliveryPrice","questions","variantRatings","variantReviews","sellers","skuList","createdTime"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"asins":["B08GHW4TBS"],"marketplace":"US"}`

从 Skill 根目录执行 `python3 scripts/query.py asin_detail '{"asins":["B08GHW4TBS"],"marketplace":"US"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `items` | `array<object>` | 必需 | 字段含义未在 schema 中说明 | — |
| `items[].bsr` | `integer/null` | 可选 | BSR | — |
| `items[].seller` | `object` | 可选 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `items[].seller.type` | `string/null` | 可选 | 下游 SellerType：AMZ、FBA、FBM、NA | enum=["AMZ","FBA","FBM","NA"] |
| `items[].seller.name` | `string/null` | 可选 | 卖家名称 | — |
| `items[].seller.id` | `string/null` | 可选 | Buy Box 卖家 ID | — |
| `items[].parentAsin` | `string/null` | 可选 | 父 ASIN；无父体或未采集时为 null。 | — |
| `items[].variantReviews` | `integer/null` | 可选 | 变体评论数份额（子体 reviews）；未采集时为 null。 | — |
| `items[].skuList` | `array<string>/null` | 可选 | SKU 列表；未采集时为 null。 | — |
| `items[].rating` | `number/null` | 可选 | 评分 | — |
| `items[].questions` | `integer/null` | 可选 | 问答数量；未采集时为 null。 | — |
| `items[].availableDate` | `string/null` | 可选 | 上架日期，格式 yyyy-MM-dd；缺失时用 firstReviewDate 填充。 | — |
| `items[].title` | `string/null` | 可选 | 标题 | — |
| `items[].recordUpdatedAt` | `string/null` | 可选 | 详情记录最后更新时间，格式 yyyy-MM-dd HH:mm:ss；这是记录更新时间，不是价格专用更新时间。时区为服务端本地时区。 | — |
| `items[].lqs` | `integer/null` | 可选 | Listing 质量分（LQS）。 | — |
| `items[].highlight` | `string/null` | 可选 | listing 副标题（title 下方亮点文案），不是评论亮点，也不是 A+ 正文。无数据时为 null。 | — |
| `items[].brandUrl` | `string/null` | 可选 | 品牌页 URL；未采集时为 null。 | — |
| `items[].reviewCount` | `integer/null` | 可选 | 评分人数（ratings，页面 X ratings）；非文字评论数。 | — |
| `items[].price` | `number/null` | 可选 | 当前价格 | — |
| `items[].imageUrl` | `string/null` | 可选 | 主图 URL；未采集时为 null。 | — |
| `items[].variantRatings` | `integer/null` | 可选 | 变体评分人数份额（子体 ratings）；未采集时为 null。 | — |
| `items[].createdTime` | `string/null` | 可选 | 详情记录创建时间，格式 yyyy-MM-dd HH:mm:ss。时区为服务端本地时区；未采集时为 null。 | — |
| `items[].currency` | `string/null` | 可选 | 币种 | — |
| `items[].brand` | `string/null` | 可选 | 品牌 | — |
| `items[].overviews` | `object/null` | 可选 | 详情页结构化属性，键为属性名（如 Brand、材质、型号），值为属性文本。无数据或不是对象时为 null。 | additionalProperties={"type":"string"} |
| `items[].totalReview` | `integer/null` | 可选 | 带文字的评论总数（页面 with reviews）；页面显示 10K+ 时入库为上限 10000，超过 1 万仅表示 >=10000。 | — |
| `items[].bullets` | `array<string>/null` | 可选 | 五点描述，原样返回站点语言。 | — |
| `items[].marketplace` | `string/null` | 可选 | 站点 | — |
| `items[].coupon` | `string/null` | 可选 | 优惠券信息，例如直降或折扣；无数据时为 null。 | — |
| `items[].categoryPath` | `array<string>/null` | 可选 | 类目路径 | — |
| `items[].bsrId` | `string/null` | 可选 | BSR 类目节点 ID；未采集时为 null。 | — |
| `items[].weight` | `string/null` | 可选 | 商品重量原文（数据源采集文本，含单位）；未采集时为 null。 | — |
| `items[].deliveryPrice` | `number/null` | 可选 | 配送价格；未采集时为 null。 | — |
| `items[].zoomImageUrl` | `string/null` | 可选 | 主图放大图 URL；未采集时为 null。 | — |
| `items[].asinUrl` | `string/null` | 可选 | ASIN 详情页 URL；未采集时为 null。 | — |
| `items[].firstRatingDate` | `string/null` | 可选 | 首次评论日期，格式 yyyy-MM-dd；未采集时为 null。 | — |
| `items[].resultStatus` | `string/null` | 可选 | 逐条结果状态：success=命中并返回数据；no_data=未命中占位行。 | enum=["success","no_data"] |
| `items[].badges` | `array<string>/null` | 可选 | 运营标识：BEST_SELLER、AMAZONS_CHOICE、NEW_RELEASE、EBC、VIDEO。EBC 只表示有 A+ 内容，不返回 A+ 正文。没有标题完整度字段。 | — |
| `items[].bsrLabel` | `string/null` | 可选 | BSR 类目名称；未采集时为 null。 | — |
| `items[].primePrice` | `number/null` | 可选 | Prime 专享价；未采集时为 null。 | — |
| `items[].asin` | `string/null` | 可选 | ASIN | — |
| `items[].fulfillment` | `string/null` | 可选 | 履约方式：FBA 或 FBM | enum=["FBA","FBM"] |
| `items[].subcategories` | `array<object>/null` | 可选 | 子类目排名。无数据时为 null。 | — |
| `items[].subcategories[].label` | `string/null` | 可选 | 子类目名称 | — |
| `items[].subcategories[].code` | `string/null` | 可选 | 子类目节点 | — |
| `items[].subcategories[].rank` | `integer/null` | 可选 | 子类目排名 | — |
| `items[].variationList` | `array<object>/null` | 可选 | 子体变体清单（asin + attribute）；非多变体、未采集或子体清单缺失时为 null 或空数组。 | — |
| `items[].variationList[].asin` | `string/null` | 可选 | 子体 ASIN | — |
| `items[].variationList[].attribute` | `string/null` | 可选 | 规格，如 Color: Red | — |
| `items[].categoryId` | `string/null` | 可选 | 类目节点 | — |
| `items[].sellers` | `integer/null` | 可选 | 卖家数；未采集时为 null。 | — |
| `items[].dimensions` | `string/null` | 可选 | 商品尺寸原文（数据源采集文本，含单位）；未采集时为 null。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

按 1～20 个 ASIN 批量查询商品基础详情，包括标题、品牌、价格、评分、销量、BSR、变体等信息。未请求的 optional 字段不会返回。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
