# keepa_trend API 参考

## 调用规范

查询 ASIN 的 Keepa 历史趋势（共享时间轴扁平结构）：顶层 ts 为全部指标按 UTC 自然日去重后的时间轴（秒级、升序，每日保留当日最后一个数据点）；series 为按指标组织的值数组，每个数组与 ts 等长、null 表示该指标在该日期无数据（无效 -1/N/A 点已剔除）；浮点保留 2 位小数。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `keepa_trend`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `asin` | `string` | 是 | ASIN 或父体 ASIN。 | pattern="^B[0-9A-Z]{9}$" |
| `metrics` | `array<string>` | 否 | 时序指标，可选。缺省返回常用 5 个：price/bsr/rating/reviews/sellers；需要其他指标（dealPrice/buybox/priceList/priceFBA/priceFBM/pricePrime/buyBoxSellerIdHistory/subSalesRank/monthlySoldHistory/couponHistory/oneTimeCouponHistory）时显式传入，可一次传全部 16 个。monthlySoldHistory 是 Keepa 子体销量快照，不是父体自然月销量，不能替代 asin_sales_trend 的 parentSales。price 为 UTC 每日最后一个数据点价格，可作为月均价计算源（整月等权平均）。 | maxItems=16；uniqueItems=true；items.enum=["price","dealPrice","buybox","priceList","priceFBA","priceFBM","pricePrime","buyBoxSellerIdHistory","bsr","subSalesRank","reviews","rating","sellers","monthlySoldHistory","couponHistory","oneTimeCouponHistory"] |
| `dateRange` | `object` | 否 | 查询日期窗口；缺省近 3 个月，上限 36 个月。 | additionalProperties=false |
| `dateRange.endDate` | `string` | 否 | 结束日期，格式 yyyy-MM-dd。缺省为当前日期。窗口上限 36 个月，超限报错。 | — |
| `dateRange.startDate` | `string` | 否 | 开始日期，格式 yyyy-MM-dd。缺省为当前日期往前 3 个月。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","asin":"B08GHW4TBS"}`

从 Skill 根目录执行 `python3 scripts/query.py keepa_trend '{"marketplace":"US","asin":"B08GHW4TBS"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `asin` | `string` | 必需 | 实际返回数据的 ASIN（关联命中时可能与请求不同） | — |
| `dataAsin` | `string` | 可选 | Keepa 数据实际归属的 ASIN。 | — |
| `parentAsin` | `string` | 可选 | 父体 ASIN；无父体时为 null。 | — |
| `title` | `string` | 可选 | 商品标题。 | — |
| `brand` | `string` | 可选 | 品牌。 | — |
| `rootCategory` | `string` | 可选 | 根类目 id。 | — |
| `rootCategoryLabel` | `string` | 可选 | 根类目名称。 | — |
| `nodeIdPath` | `string` | 可选 | 类目节点路径 id。 | — |
| `nodeLabelPath` | `string` | 可选 | 类目节点路径名称。 | — |
| `fbaFees` | `number` | 可选 | 同一次 Keepa 查询附带的精准 FBA 总费用，站点货币金额，不是百分比。无数据时为 null。 | — |
| `fbaItems` | `object` | 可选 | FBA 费用拆项，键为费用项目，值为金额。无数据时为 null。 | additionalProperties={"type":"number"} |
| `variationAsins` | `array<string>` | 可选 | 变体 ASIN 列表。无数据时为 null。 | — |
| `imageUrl` | `string` | 可选 | 主图 URL。无数据时为 null。 | — |
| `zoomImageUrl` | `string` | 可选 | 主图放大图 URL。无数据时为 null。 | — |
| `imageUrls` | `array<string>` | 可选 | 图片 URL 列表。无数据时为 null。 | — |
| `productStatus` | `string` | 可选 | 商品状态：STANDARD、DOWNLOADABLE、EBOOK、INACCESSIBLE、INVALID、VARIATION_PARENT、UNKNOWN。无数据时为 null。 | — |
| `availabilityAmazon` | `string` | 可选 | 亚马逊跟卖状态。无数据时为 null。 | — |
| `asinUrl` | `string` | 可选 | ASIN 链接。无数据时为 null。 | — |
| `brandUrl` | `string` | 可选 | 品牌链接。无数据时为 null。 | — |
| `salesRankUrl` | `string` | 可选 | 销售排名链接。无数据时为 null。 | — |
| `dimensions` | `string` | 可选 | 净尺寸原文。无数据时为 null。 | — |
| `dimensionsSize` | `array<integer>` | 可选 | 净尺寸长宽高，单位厘米。无数据时为 null。 | — |
| `weight` | `string` | 可选 | 净重量原文。无数据时为 null。 | — |
| `weightGram` | `integer` | 可选 | 净重量，单位克。无数据时为 null。 | — |
| `pkgDimensions` | `string` | 可选 | 包装尺寸原文。无数据时为 null。 | — |
| `pkgDimensionsSize` | `array<integer>` | 可选 | 包装尺寸长宽高，单位厘米。无数据时为 null。 | — |
| `pkgWeight` | `string` | 可选 | 包装重量原文。无数据时为 null。 | — |
| `pkgWeightGram` | `integer` | 可选 | 包装重量，单位克。无数据时为 null。 | — |
| `metrics` | `array<string>` | 必需 | 本次返回的指标 | — |
| `ts` | `array<integer>` | 必需 | 共享时间轴（秒级时间戳，升序，按 UTC 自然日去重，每日保留当日最后一个数据点）。 | — |
| `series` | `object` | 必需 | 按指标名组织的值数组；与顶层 ts 共享时间轴（UTC 自然日粒度，每日保留当日最后一个数据点），数组长度与 ts 等长。 | additionalProperties={"type":"array","description":"与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。","items":{"type":["number","string","null"]}} |
| `series.price` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.dealPrice` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.buybox` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.priceList` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.priceFBA` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.priceFBM` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.pricePrime` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.buyBoxSellerIdHistory` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.bsr` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.subSalesRank` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.reviews` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.rating` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.sellers` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.monthlySoldHistory` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.couponHistory` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `series.oneTimeCouponHistory` | `array<number/string/null>` | 可选 | 与 ts 等长的值数组；null 表示该指标在该日期无数据；浮点保留 2 位小数。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询 ASIN 的 Keepa 历史趋势（共享时间轴扁平结构）：顶层 ts 为全部指标按 UTC 自然日去重后的时间轴（秒级、升序，每日保留当日最后一个数据点）；series 为按指标组织的值数组，每个数组与 ts 等长、null 表示该指标在该日期无数据（无效 -1/N/A 点已剔除）；浮点保留 2 位小数。metrics 可选，缺省返回 price/bsr/rating/reviews/sellers，可显式传全部 15 个。日期窗口缺省近 3 个月、上限 12 个月。monthlySoldHistory 是 Keepa 子体销量快照，不是父体自然月销量，不能替代 asin_sales_trend 的 parentSales。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
