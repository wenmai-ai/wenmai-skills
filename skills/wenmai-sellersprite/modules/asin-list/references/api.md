# asin_list API 参考

## 调用规范

查询 ASIN 商品列表，支持关键词、ASIN 集合、类目、品牌与各类筛选条件，返回分页窗口。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `asin_list`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `keyword` | `string` | 否 | 商品标题关键词。匹配方式见 matchType。 | — |
| `matchType` | `string` | 否 | 标题关键词匹配。PHRASE 词组（默认，标题须同时包含全部词）；FUZZY 模糊（命中任一词）；EXACT 精准（连续短语）。仅作用于标题搜索，searchType 为 BRAND/SELLER/ASIN 时不改字段。 | enum=["PHRASE","FUZZY","EXACT"] |
| `dimensionType` | `array<string>` | 否 | 商品尺寸等级，传下游 dimension_type 原值。美国常见 SS 小号标准、LS 大号标准、SB 小号大件、LB 大号大件，超大尺寸为 ELO/EL5O/EL7O/EL15O。不同站点编码不同。 | maxItems=20；uniqueItems=true |
| `pkgDimensionType` | `array<string>` | 否 | 包装尺寸等级筛选，传结果里 pkgDimensionType 的原值，例如 STANDARD。和 dimensionType（SS/LS 等商品尺寸编码）不是同一个字段。 | maxItems=20；uniqueItems=true |
| `asins` | `array<string>` | 否 | 按 ASIN 集合过滤；最多 40 个。每个元素必须是标准 10 位 Amazon ASIN（如 `"B08GHW4TBS"`），严禁把多个 ASIN 拼接成单个字符串或传入非 ASIN 编码。 | maxItems=40；uniqueItems=true |
| `categoryId` | `string` | 否 | 类目节点 ID。 | — |
| `categoryIdExact` | `boolean` | 否 | true 表示只查当前类目；缺省包含子类目。 | — |
| `filterSub` | `boolean` | 否 | true 时按 categoryId 的末级节点做子类目编码过滤，对应旧版 filterSub=Y。必须同时传 categoryId。不是 categoryIdExact：那个开关控制类目路径是否包含下级。 | — |
| `dataMonth` | `string` | 否 | 数据归档月份，格式 yyyyMM。**查询近期数据时严禁传当月或未归档月份，直接省略该字段即可默认返回近 30 天数据**；显式传入时必须是可用历史月份，晚于最新归档月会直接报错，不会回退近 30 天。响应中的 dataMode / dataMonth 表示实际数据口径。 | pattern="^\\d{6}$" |
| `brandInclude` | `array<string>` | 否 | 按品牌包含过滤。 | maxItems=20；uniqueItems=true |
| `brandExclude` | `array<string>` | 否 | 按品牌排除过滤。 | maxItems=20；uniqueItems=true |
| `sellerInclude` | `array<string>` | 否 | 按卖家包含过滤。 | maxItems=20；uniqueItems=true |
| `sellerExclude` | `array<string>` | 否 | 按卖家排除过滤。 | maxItems=20；uniqueItems=true |
| `excludeKeywords` | `array<string>` | 否 | 排除标题关键词过滤。 | maxItems=100；uniqueItems=true |
| `excludeAsins` | `array<string>` | 否 | 排除 ASIN 过滤。 | maxItems=20；uniqueItems=true |
| `searchType` | `string` | 否 | 关键词匹配字段，缺省 TITLE。 | enum=["ASIN","TITLE","BRAND","SELLER"] |
| `price` | `object` | 否 | 价格区间。 | additionalProperties=false |
| `price.min` | `number` | 否 | 最小值。 | — |
| `price.max` | `number` | 否 | 最大值。 | — |
| `sales` | `object` | 否 | 月销量区间（父体/月度表口径，非 Amazon 公布子体销量）；仅用于过滤，输出字段为 monthlySales。 | additionalProperties=false |
| `sales.min` | `integer` | 否 | 最小值。 | — |
| `sales.max` | `integer` | 否 | 最大值。 | — |
| `revenue` | `object` | 否 | 月销售额区间；仅用于过滤，输出字段为 monthlyRevenue。 | additionalProperties=false |
| `revenue.min` | `number` | 否 | 最小值。 | — |
| `revenue.max` | `number` | 否 | 最大值。 | — |
| `rating` | `object` | 否 | 评分区间。 | additionalProperties=false |
| `rating.min` | `number` | 否 | 最小值。 | — |
| `rating.max` | `number` | 否 | 最大值。 | — |
| `reviewCount` | `object` | 否 | 评分人数区间（ratings，不是文字评论数，也不是 childReviewCount）。筛选和返回都叫 reviewCount。 | additionalProperties=false |
| `reviewCount.min` | `integer` | 否 | 最小值。 | — |
| `reviewCount.max` | `integer` | 否 | 最大值。 | — |
| `bsr` | `object` | 否 | BSR 排名区间。 | additionalProperties=false |
| `bsr.min` | `integer` | 否 | 最小值。 | — |
| `bsr.max` | `integer` | 否 | 最大值。 | — |
| `subBsr` | `object` | 否 | 子类目 BSR 排名区间，仅用于过滤。排名数字越小越靠前。 | additionalProperties=false |
| `subBsr.min` | `integer` | 否 | 最小值。 | — |
| `subBsr.max` | `integer` | 否 | 最大值。 | — |
| `sellers` | `object` | 否 | 跟卖卖家数区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `sellers.min` | `integer` | 否 | 最小值。 | — |
| `sellers.max` | `integer` | 否 | 最大值。 | — |
| `reviewGrowth` | `object` | 否 | 评论增长量区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `reviewGrowth.min` | `integer` | 否 | 最小值。 | — |
| `reviewGrowth.max` | `integer` | 否 | 最大值。 | — |
| `amazonSales` | `object` | 否 | Amazon 公布的子体近 30 天销量区间，仅用于过滤。对应输出字段是 amzUnit，不是自营销量。 | additionalProperties=false |
| `amazonSales.min` | `integer` | 否 | 最小值。 | — |
| `amazonSales.max` | `integer` | 否 | 最大值。 | — |
| `ratingShare` | `object` | 否 | 评分商品占比区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `ratingShare.min` | `number` | 否 | 最小值。 | — |
| `ratingShare.max` | `number` | 否 | 最大值。 | — |
| `rankingChange` | `object` | 否 | BSR 变动区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `rankingChange.min` | `integer` | 否 | 最小值。 | — |
| `rankingChange.max` | `integer` | 否 | 最大值。 | — |
| `conversionRate` | `object` | 否 | 转化率区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `conversionRate.min` | `number` | 否 | 最小值。 | — |
| `conversionRate.max` | `number` | 否 | 最大值。 | — |
| `crt` | `object` | 否 | 点击转化率区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `crt.min` | `number` | 否 | 最小值。 | — |
| `crt.max` | `number` | 否 | 最大值。 | — |
| `revenueGrowth` | `object` | 否 | 销售额环比增长区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `revenueGrowth.min` | `number` | 否 | 最小值。 | — |
| `revenueGrowth.max` | `number` | 否 | 最大值。 | — |
| `salesGrowth` | `object` | 否 | 销量环比增长区间，小数。默认结果会返回 salesGrowth，也可用这个区间过滤。 | additionalProperties=false |
| `salesGrowth.min` | `number` | 否 | 最小值。 | — |
| `salesGrowth.max` | `number` | 否 | 最大值。 | — |
| `salesGrowthYoy` | `object` | 否 | 销量同比增长区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `salesGrowthYoy.min` | `number` | 否 | 最小值。 | — |
| `salesGrowthYoy.max` | `number` | 否 | 最大值。 | — |
| `salesGrowthYoy3` | `object` | 否 | 销量同比连续 3 月增长区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `salesGrowthYoy3.min` | `number` | 否 | 最小值。 | — |
| `salesGrowthYoy3.max` | `number` | 否 | 最大值。 | — |
| `salesGrowthYoy6` | `object` | 否 | 销量同比连续 6 月增长区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `salesGrowthYoy6.min` | `number` | 否 | 最小值。 | — |
| `salesGrowthYoy6.max` | `number` | 否 | 最大值。 | — |
| `questions` | `object` | 否 | Question 数量区间。 | additionalProperties=false |
| `questions.min` | `integer` | 否 | 最小值。 | — |
| `questions.max` | `integer` | 否 | 最大值。 | — |
| `weight` | `object` | 否 | 重量区间，单位见 weightUnit，默认克。仅用于过滤。净重量原文要在 includeFields 里显式选择 weight 才返回。 | additionalProperties=false |
| `weight.min` | `number` | 否 | 最小值。 | — |
| `weight.max` | `number` | 否 | 最大值。 | — |
| `weightUnit` | `string` | 否 | 重量筛选单位，默认 g。可选 g、kg、ounces、pounds。 | enum=["g","kg","ounces","pounds"] |
| `fbaFee` | `object` | 否 | FBA 费用区间；仅用于过滤，输出字段为 fba。 | additionalProperties=false |
| `fbaFee.min` | `number` | 否 | 最小值。 | — |
| `fbaFee.max` | `number` | 否 | 最大值。 | — |
| `variations` | `object` | 否 | 变体数区间。 | additionalProperties=false |
| `variations.min` | `integer` | 否 | 最小值。 | — |
| `variations.max` | `integer` | 否 | 最大值。 | — |
| `profit` | `object` | 否 | 毛利率百分比区间，(售价 - FBA 费 - 佣金) / 售价 × 100，不是货币金额。 | additionalProperties=false |
| `profit.min` | `number` | 否 | 最小值。 | — |
| `profit.max` | `number` | 否 | 最大值。 | — |
| `lqs` | `object` | 否 | Listing 质量分区间。 | additionalProperties=false |
| `lqs.min` | `number` | 否 | 最小值。 | — |
| `lqs.max` | `number` | 否 | 最大值。 | — |
| `deliveryPrice` | `object` | 否 | 配送费区间；仅用于过滤，不表示输出字段。 | additionalProperties=false |
| `deliveryPrice.min` | `number` | 否 | 最小值。 | — |
| `deliveryPrice.max` | `number` | 否 | 最大值。 | — |
| `launchDateFrom` | `string` | 否 | 上架开始日期，格式 yyyy-MM-dd，仅用于过滤。结果里的上架日期字段是 availableDate。 | — |
| `launchDateTo` | `string` | 否 | 上架结束日期，格式 yyyy-MM-dd，仅用于过滤。结果里的上架日期字段是 availableDate。 | — |
| `availableMonth` | `integer` | 否 | 上架距今不超过的月数，例如 3 表示近 3 个月上架。仅用于过滤，对应旧版 availableMonth。与 launchDateFrom/launchDateTo 可同时使用。 | minimum=1 |
| `firstReviewDateFrom` | `string` | 否 | 首评开始日期，格式 yyyy-MM-dd；仅用于过滤，不表示输出字段。 | — |
| `firstReviewDateTo` | `string` | 否 | 首评结束日期，格式 yyyy-MM-dd；仅用于过滤，不表示输出字段。 | — |
| `productTags` | `array<string>` | 否 | 商品标签过滤，仅用于过滤。可选 BestSeller、AmazonChoice、NewRelease、A+、NonA+。对应旧版 badgeBS、badgeAC、badgeNR 和 A+。NewRelease 仅美国站生效。结果里的标识看 badges，不是这个参数。 | maxItems=5；uniqueItems=true；items.enum=["BestSeller","AmazonChoice","NewRelease","A+","NonA+"] |
| `mainImage` | `boolean` | 否 | 是否有主图视频/主图标记过滤；仅用于过滤，不表示输出字段。 | — |
| `bestSellingVariant` | `boolean` | 否 | 畅销变体筛选：true 只返回每个父体下的畅销代表变体（销量最大的变体）；false 排除代表变体；不传时查询全部行（旧行为）。传入 asins 时忽略此参数，保证集合内所有 ASIN 都返回。 | — |
| `fulfillment` | `array<string>` | 否 | 履约方式过滤。 | uniqueItems=true；items.enum=["FBA","FBM"] |
| `sellerNation` | `array<string>` | 否 | 卖家所属地过滤，使用国家/地区编码：CN、HK、US、JP、GB、DE、FR、IT、ES、CA、IN、TR、TW、MX、AU、AE、BR。对应旧版 sellerNation。 | maxItems=17；uniqueItems=true；items.enum=["CN","HK","US","JP","GB","DE","FR","IT","ES","CA","IN","TR","TW","MX","AU","AE","BR"] |
| `sellerType` | `array<string>` | 否 | 卖家类型过滤；仅用于过滤，输出字段为 fulfillment。 | uniqueItems=true；items.enum=["AMAZON","THIRD_PARTY"] |
| `page` | `object` | 否 | 分页窗口；每次调用只返回当前页。返回的 hasMore/nextCursor 仅表示可继续分页；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时才继续调用。 | additionalProperties=false |
| `page.cursor` | `integer` | 否 | offset 起点，默认 0。最大 2000，与下游 startIndex 上限一致；超过表示结果被截断，不代表名单已经取完。 | minimum=0；maximum=2000 |
| `page.size` | `integer` | 否 | 每页条数，默认 100。 | minimum=1；maximum=100 |
| `orderField` | `string` | 否 | 排序字段。支持: total_amount(销售额), total_units(销量), impression(曝光), conversion_rate(转化率)。默认 total_amount 降序。 | enum=["total_amount","total_units","impression","conversion_rate"] |
| `desc` | `boolean` | 否 | 是否降序。默认 true。 | — |
| `includeFields` | `array<string>` | 否 | 仅控制输出字段，不能传过滤字段。asin 始终返回，用于对应结果行。不传或为空时默认返回 asin/title/imageUrl/highlight/brand/price/currency/bsr/rating/reviewCount/monthlySales/salesGrowth/monthlyRevenue/fulfillment/sellerName/sellerId/sellerNation/badges/parent/bestSellingVariant/availableDate/fba/pkgDimensions/pkgDimensionType/pkgWeight/brandUrl/nodeIdPath/nodeLabelPath/bsrId/bsrCv/bsrCr/amzUnitDate/amzSales/averagePrice/primePrice/ratingsCv/ratingDelta/ratingsRate/sellers/sku/dimensionsType/deliveryPrice/subcategories；childReviewCount/totalReview 与 amzUnit/variations/lqs/profit/questions/coupon/pkgVolumeWeights/dimensions/weight 需显式传入。完整可选值以 items.enum 为准。 | maxItems=55；uniqueItems=true；items.enum=["asin","title","highlight","imageUrl","brand","price","currency","bsr","rating","reviewCount","childReviewCount","totalReview","monthlySales","salesGrowth","monthlySalesScope","monthlyRevenue","fulfillment","sellerName","sellerId","sellerNation","badges","amzUnit","variations","lqs","profit","fba","questions","coupon","parent","bestSellingVariant","availableDate","pkgDimensions","pkgDimensionType","pkgWeight","pkgVolumeWeights","dimensions","weight","brandUrl","nodeIdPath","nodeLabelPath","bsrId","bsrCv","bsrCr","amzUnitDate","amzSales","averagePrice","primePrice","ratingsCv","ratingDelta","ratingsRate","sellers","sku","dimensionsType","deliveryPrice","subcategories"] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","keyword":"phone case","page":{"cursor":0,"size":5}}`

从 Skill 根目录执行 `python3 scripts/query.py asin_list '{"marketplace":"US","keyword":"phone case","page":{"cursor":0,"size":5}}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dataMode` | `string` | 必需 | 实际数据口径：NEAR_30_DAYS 或 MONTHLY。 | enum=["NEAR_30_DAYS","MONTHLY"] |
| `dataMonth` | `string/null` | 必需 | 实际命中的归档月份，格式 yyyyMM；近 30 天口径时为 null。 | — |
| `items` | `array<object>` | 必需 |  元素说明：ASIN 列表行。asin 始终返回；默认返回高频字段；monthlySalesScope 随 monthlySales 返回，也可通过 includeFields 显式请求；默认含主图、卖家 ID、月销环比、FBA 费用和包装尺寸/重量；childReviewCount/totalReview 与 amzUnit/variations/lqs/profit/questions/coupon/pkgVolumeWeights/dimensions/weight 仅在 includeFields 显式选择时返回。默认还返回 brandUrl/nodeIdPath/nodeLabelPath/bsrId/bsrCv/bsrCr/amzUnitDate/amzSales/averagePrice/primePrice/ratingsCv/ratingDelta/ratingsRate/sellers/sku/dimensionsType/deliveryPrice/subcategories。 | — |
| `items[].asin` | `string/null` | 可选 | ASIN | — |
| `items[].title` | `string/null` | 可选 | 标题 | — |
| `items[].highlight` | `string` | 可选 | 商品副标题，有值时返回。 | — |
| `items[].imageUrl` | `string/null` | 可选 | 主图 URL；未采集时为 null。 | — |
| `items[].brand` | `string/null` | 可选 | 品牌 | — |
| `items[].price` | `number/null` | 可选 | 当前价格 | — |
| `items[].currency` | `string/null` | 可选 | 币种 | — |
| `items[].bsr` | `integer/null` | 可选 | BSR | — |
| `items[].rating` | `number/null` | 可选 | 评分 | — |
| `items[].reviewCount` | `integer/null` | 可选 | 评分人数（ratings 口径，月度表/代表变体同步值）。不是文字评论数，也不是 childReviewCount。 | — |
| `items[].childReviewCount` | `integer/null` | 可选 | 子体详情评分人数（ratings 口径）；仅在 includeFields 显式选择 childReviewCount 时返回。不能作为筛选条件，下游月表没有独立的子体评分数区间。 | — |
| `items[].totalReview` | `integer/null` | 可选 | 文字评论数（页面 with reviews）；不是 reviewCount 或 childReviewCount 的评分人数。页面显示 10K+ 时为 10000。仅在 includeFields 显式选择 totalReview 时返回，不能作为筛选条件。 | — |
| `items[].monthlySales` | `integer/null` | 可选 | 月销量估算（代表变体/月度表口径，非 Amazon 公布子体销量） | — |
| `items[].salesGrowth` | `number/null` | 可选 | 月销量环比；无值时为 null。只表示增长率，不是销量。 | — |
| `items[].monthlySalesScope` | `string/null` | 可选 | monthlySales 的口径。 | enum=["representative_variant"] |
| `items[].monthlyRevenue` | `number/null` | 可选 | 月销售额估算 | — |
| `items[].fulfillment` | `string/null` | 可选 | 履约方式：FBA 或 FBM | enum=["FBA","FBM"] |
| `items[].sellerName` | `string/null` | 可选 | 卖家名称 | — |
| `items[].sellerId` | `string/null` | 可选 | Buy Box 卖家 ID；未采集时为 null。 | — |
| `items[].sellerNation` | `string/null` | 可选 | 卖家所属地 | — |
| `items[].badges` | `array<string>/null` | 可选 | 标签 | — |
| `items[].amzUnit` | `integer/null` | 可选 | 子体近 30 天销量，不是自营销量。 | — |
| `items[].variations` | `integer/null` | 可选 | 变体数 | — |
| `items[].lqs` | `integer/null` | 可选 | Listing 质量分（LQS） | — |
| `items[].profit` | `number/null` | 可选 | 毛利率百分比，(售价 - 佣金 - FBA 费) / 售价 × 100，不是货币金额。 | — |
| `items[].fba` | `number/null` | 可选 | FBA 配送费，站点货币金额，不是百分比。 | — |
| `items[].questions` | `integer/null` | 可选 | 问答数 | — |
| `items[].parent` | `string/null` | 可选 | 父体 ASIN；无变体商品等于自身 ASIN。 | — |
| `items[].bestSellingVariant` | `boolean/null` | 可选 | 是否为父体下的畅销代表变体。 | — |
| `items[].availableDate` | `string/null` | 可选 | 上架日期，格式 yyyy-MM-dd；缺失时用 firstReviewDate 填充。 | — |
| `items[].coupon` | `string/null` | 可选 | 优惠券信息（直降/折扣，如 [直降:5]） | — |
| `items[].pkgDimensions` | `string/null` | 可选 | 打包尺寸原文（数据源采集文本，含单位）；未采集时为 null。 | — |
| `items[].pkgDimensionType` | `string/null` | 可选 | 打包尺寸类型；未采集时为 null。 | — |
| `items[].pkgWeight` | `string/null` | 可选 | 打包重量原文（数据源采集文本，含单位）；未采集时为 null。 | — |
| `items[].pkgVolumeWeights` | `number/null` | 可选 | 打包体积重量；未采集或无法计算时为 null。 | — |
| `items[].dimensions` | `string/null` | 可选 | 商品净尺寸原文（不是包装尺寸，数据源采集文本，含单位）；未采集时为 null。仅 includeFields 显式选择时返回。 | — |
| `items[].weight` | `string/null` | 可选 | 商品净重量原文（不是包装重量，数据源采集文本，含单位）；未采集时为 null。仅 includeFields 显式选择时返回。 | — |
| `items[].brandUrl` | `string/null` | 可选 | 品牌 URL；未采集时为 null。 | — |
| `items[].nodeIdPath` | `string/null` | 可选 | 类目 id 路径，冒号分隔；未采集时为 null。 | — |
| `items[].nodeLabelPath` | `string/null` | 可选 | 类目名称路径；未采集时为 null。 | — |
| `items[].bsrId` | `string/null` | 可选 | 具体类目 id；未采集时为 null。 | — |
| `items[].bsrCv` | `integer/null` | 可选 | BSR 排名变化量；无值时为 null。 | — |
| `items[].bsrCr` | `number/null` | 可选 | BSR 排名变化率，保留 4 位小数；无值时为 null。 | — |
| `items[].amzUnitDate` | `string/null` | 可选 | 子体销量统计日期，格式 yyyy-MM-dd；无值时为 null。 | — |
| `items[].amzSales` | `number/null` | 可选 | 子体近 30 天销售额，由 price * amzUnit 计算并保留 2 位；价格或销量缺失，或 amzUnit 不大于 0 时为 null。 | — |
| `items[].averagePrice` | `number/null` | 可选 | 月度均价；无值时为 null。 | — |
| `items[].primePrice` | `number/null` | 可选 | Prime 专享价；无值时为 null。 | — |
| `items[].ratingsCv` | `integer/null` | 可选 | 评分人数月度增长数；无值时为 null。 | — |
| `items[].ratingDelta` | `integer/null` | 可选 | 近 30 天新增评论数；无值时为 null。 | — |
| `items[].ratingsRate` | `number/null` | 可选 | 留评率，保留 4 位小数；无值时为 null。 | — |
| `items[].sellers` | `integer/null` | 可选 | 卖家数；无值时为 null。 | — |
| `items[].sku` | `string/null` | 可选 | SKU；未采集时为 null。 | — |
| `items[].dimensionsType` | `string/null` | 可选 | 商品尺寸等级原值，例如美国站 SS/LS；不是包装尺寸类型 pkgDimensionType。未采集时为 null。 | — |
| `items[].deliveryPrice` | `number/null` | 可选 | 买家自费运费；无值时为 null。 | — |
| `items[].subcategories` | `array<object>/null` | 可选 | 子类目排名。无数据时为 null。 | — |
| `items[].subcategories[].rank` | `integer/null` | 可选 | 子类目排名 | — |
| `items[].subcategories[].code` | `string/null` | 可选 | 子类目节点 | — |
| `items[].subcategories[].label` | `string/null` | 可选 | 子类目名称 | — |
| `page` | `object` | 必需 | 字段含义未在 schema 中说明 | additionalProperties=false |
| `page.cursor` | `integer` | 可选 | 当前窗口起点 | — |
| `page.size` | `integer` | 可选 | 当前窗口大小 | — |
| `page.hasMore` | `boolean` | 可选 | 是否还有可以继续请求的下一页。下一页起点超过 maxTotalDepth 时为 false，不要再发请求。 | — |
| `page.nextCursor` | `integer` | 可选 | 下一页起点；没有下一页时省略；仅当用户明确要求继续翻页、获取全量、导出数据，或用户明确指定的条数超过当前页时使用 | — |
| `page.truncated` | `boolean` | 可选 | 每次返回；true 表示名单因下游起点上限被截断，不是已经取完；false 表示未因深度上限截断。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询 ASIN 商品列表，支持关键词、ASIN 集合、类目、品牌与各类筛选条件，返回分页窗口。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
