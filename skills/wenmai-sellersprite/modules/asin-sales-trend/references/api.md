# asin_sales_trend API 参考

## 调用规范

“最近半年”且未指定日期时，按当前日期之前最近六个已完成自然月设置起止月，不包含尚未结束的当前月；回答注明这六个月的范围。用户明确指定的日期范围优先。

空销量序列的简短答复只包含查询窗口和“无法判断增长或下降”的缺失说明，不复述 snapshot 中的价格、评分、评分人数或卖家，也不另加商品快照补充段落。

用户指定时间窗时，首次请求就用 `monthRange` 保留该窗口。泛指月销量时只取 `parentSales`；只有用户明确要求子体或双口径才加入 `childSales`。该窗口的所选销量序列为空、缺失或全为 null 时，直接回答“该窗口没有可用月销量数据，无法判断增长或下降”，结束本次查询。禁止第二次调用以删除窗口、扩大年份、添加子体指标或换父 ASIN；不主动建议追加 BSR、Keepa 或预测。不得归因于 Amazon 自营、BSR 模型覆盖或采集机制；响应没有给出原因时，原因就是未知。此处缺失处理优先于下面的指标说明。

查询 ASIN 月度销量趋势（父体/子体双口径）。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `asin_sales_trend`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `asin` | `string` | 是 | ASIN 或父体 ASIN；传入什么就查什么，服务端不做子/父转换。 | pattern="^B[0-9A-Z]{9}$" |
| `metrics` | `array<string>` | 是 | 月度趋势指标，至少一个，不允许重复。口径：parentSales=父体月销量（该父体下所有跟卖销量之和）；childSales=子体月销量（亚马逊搜索页 'X+ bought in past month' 月度快照，搜索页显示 '-' 即无该数据）；parentSalesAmount/childSalesAmount 为对应月销售额；price/bsr/rating/reviews 为该月最后一个有效日数据点的快照值（期末值，非月均/非月合计）；月均价请用 keepa_trend metrics=[price] 取整月日数据等权平均，并注明覆盖天数。 | minItems=1；maxItems=8；uniqueItems=true；items.enum=["parentSales","childSales","parentSalesAmount","childSalesAmount","price","bsr","rating","reviews"] |
| `monthRange` | `object` | 否 | 月度窗口；月份落在 [startDate, endDate] 闭区间内才返回。 | additionalProperties=false |
| `monthRange.endDate` | `string` | 否 | 结束月，格式 yyyy-MM。晚于最新可用月份时截断到最新可用月份。窗口上限 60 个月。 | — |
| `monthRange.startDate` | `string` | 否 | 起始月，格式 yyyy-MM。与 endDate 同时缺省时为最新可用月份往前 12 个自然月。 | — |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","asin":"B08GHW4TBS","metrics":["parentSales"]}`

从 Skill 根目录执行 `python3 scripts/query.py asin_sales_trend '{"marketplace":"US","asin":"B08GHW4TBS","metrics":["parentSales"]}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `asin` | `string` | 必需 | ASIN（与请求一致，未做父子转换） | — |
| `metrics` | `array<string>` | 必需 | 本次返回的指标 | — |
| `series` | `object` | 必需 | 按指标键组织的月度序列；只包含本次选择的指标。parentSales=父体月销量（所有跟卖之和）；childSales=子体月销量（亚马逊搜索页 'X+ bought in past month' 月度快照）；price/bsr/rating/reviews 为该月最后一个有效日数据点的快照值（期末值，非月均价）。 | additionalProperties=false |
| `series.parentSales` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.parentSales[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.parentSales[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.childSales` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.childSales[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.childSales[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.parentSalesAmount` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.parentSalesAmount[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.parentSalesAmount[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.childSalesAmount` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.childSalesAmount[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.childSalesAmount[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.price` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.price[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.price[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.bsr` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.bsr[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.bsr[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.rating` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.rating[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.rating[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `series.reviews` | `array<object>` | 可选 | 字段含义未在 schema 中说明 | — |
| `series.reviews[].date` | `string` | 父对象存在时必需 | 月份，格式 yyyy-MM（月表/搜索页快照键原样，不转每月 1 日）。 | — |
| `series.reviews[].value` | `number/null` | 父对象存在时必需 | 趋势点数值。 | — |
| `recentDailySales` | `array<object>/null` | 可选 | 近 30 天逐日估算销量（以查询日为终点的滚动 30 天窗口，预测口径，含 5 日均线，日期跨自然月，勿当自然月合计使用）；仅部分 ASIN 有，无时为 null。 | — |
| `recentDailySales[].date` | `string` | 父对象存在时必需 | 日期，格式 yyyy-MM-dd。 | — |
| `recentDailySales[].dailySales` | `number` | 可选 | 当日销量估算。 | — |
| `recentDailySales[].dailySales5MA` | `number` | 可选 | 当日销量 5 日移动平均。 | — |
| `recentDailySales[].bsr` | `integer` | 可选 | 当日 BSR。 | — |
| `recentDailySales[].price` | `number` | 可选 | UTC 每日末点价格。 | — |
| `recentDailySales[].rating` | `number` | 可选 | 当日评分。 | — |
| `recentDailySales[].reviews` | `integer` | 可选 | 当日评论数。 | — |
| `parentChangeHis` | `array<object>/null` | 可选 | 父体构成变化历史（变更日期 + 变更后的父体 ASIN）；无变化或无数据时为 null 或空数组。用于解读 parentSales 断崖式变化是否由父体构成变化导致。 | — |
| `parentChangeHis[].date` | `string` | 父对象存在时必需 | 父体变更日期，格式 yyyy-MM-dd。 | — |
| `parentChangeHis[].parentAsin` | `string` | 父对象存在时必需 | 变更后的父体 ASIN。 | — |
| `snapshot` | `object/null` | 可选 | 商品快照，与月序列同次返回。下游没有档案时为 null。 | additionalProperties=false |
| `snapshot.asin` | `string/null` | 可选 | ASIN | — |
| `snapshot.title` | `string/null` | 可选 | 标题 | — |
| `snapshot.brand` | `string/null` | 可选 | 品牌 | — |
| `snapshot.imageUrl` | `string/null` | 可选 | 主图 URL | — |
| `snapshot.zoomImageUrl` | `string/null` | 可选 | 主图放大图 URL | — |
| `snapshot.price` | `number/null` | 可选 | 价格 | — |
| `snapshot.rating` | `number/null` | 可选 | 评分 | — |
| `snapshot.ratings` | `integer/null` | 可选 | 评分人数 | — |
| `snapshot.nodeLabelPath` | `string/null` | 可选 | 类目路径 | — |
| `snapshot.availableDate` | `string/null` | 可选 | 上架日期，yyyy-MM-dd | — |
| `snapshot.sellerId` | `string/null` | 可选 | 卖家 ID | — |
| `snapshot.sellerName` | `string/null` | 可选 | 卖家名称 | — |
| `snapshot.fulfillment` | `string/null` | 可选 | 履约方式 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询 ASIN 月度销量趋势（父体/子体双口径）。parentSales=父体月销量（该父体下所有跟卖销量之和）；childSales=子体月销量（亚马逊搜索页 'X+ bought in past month' 月度快照，搜索页显示 '-' 即无该数据）；parentSalesAmount/childSalesAmount 为对应月销售额；price/bsr/rating/reviews 为该月最后一个有效日数据点的快照值（期末值，非月均/非月合计）；月均价请用 keepa_trend metrics=[price] 取整月日数据等权平均，并注明覆盖天数。date 原样为 yyyy-MM（如 2024-09），不转每月 1 日；当前月原样透出；recentDailySales 为近 30 天逐日估算销量（以查询日为终点的滚动 30 天窗口、预测口径、日期跨自然月，勿当自然月合计使用；仅部分 ASIN 有）。只有最近一个月销量不代表以前无销量（可能系统未收录该 ASIN）。不要使用 keepa_trend 的 monthlySoldHistory 代替月度销量。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
