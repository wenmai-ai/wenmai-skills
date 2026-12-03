# category_demand_report API 参考

## 调用规范

查询类目商品需求趋势（数据来源亚马逊后台选品指南针）：商品总数、搜索量/点击趋势、最热门关键词、浏览量/销量趋势、退货率/搜索购买比。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `category_demand_report`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `categoryId` | `string` | 是 | 类目节点 ID 完整路径（冒号分隔，如 1055398:284507:289668:289719:3736921）；深层节点的短节点 ID 传给下游会静默查空，请先用 category_search(keyword=类目名) 获取完整路径。 | — |
| `days` | `integer` | 否 | 统计维度：7/30/90/365，默认 365。 | enum=[7,30,90,365] |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","categoryId":"172282"}`

从 Skill 根目录执行 `python3 scripts/query.py category_demand_report '{"marketplace":"US","categoryId":"172282"}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dataStatus` | `string` | 必需 | OK=命中类目并返回选品指南针数据；NO_DATA=未命中类目或无选品指南针数据。 | enum=["OK","NO_DATA"] |
| `label` | `string/null` | 可选 | 类目名称；dataStatus=NO_DATA 时为 null。 | — |
| `market` | `string/null` | 可选 | 站点市场；dataStatus=NO_DATA 时为 null。 | — |
| `nodePath` | `string/null` | 可选 | 类目名称路径；dataStatus=NO_DATA 时为 null。 | — |
| `days` | `integer/null` | 可选 | 统计维度天数；dataStatus=NO_DATA 时为 null。 | — |
| `asinCount` | `integer/null` | 可选 | 该细分类目的 ASIN 总数（来自 Amazon 官方选品指南针数据源，含全部在售/下架 ASIN，与类目搜索/类目报告的商品数口径不同）。没有数据时为 null。 | — |
| `lastUpdatedTime` | `string/null` | 可选 | 数据更新时间；没有数据时为 null。 | — |
| `searchPerformanceItems` | `array<object>` | 可选 | 搜索绩效：搜索量与客户点击次数变化趋势。 元素说明：搜索表现单点：搜索量 + 点击次数。 | — |
| `searchPerformanceItems[].date` | `string` | 可选 | 日期。 | — |
| `searchPerformanceItems[].searchVolume` | `integer/null` | 可选 | 搜索量。某一天没有数据时为 null，不补 0。 | — |
| `searchPerformanceItems[].clickCount` | `integer/null` | 可选 | 客户点击次数。某一天没有数据时为 null，不补 0。 | — |
| `popularKeywordItems` | `array<object>` | 可选 | 最热门的关键词及搜索量。 元素说明：最热门关键词条目。 | — |
| `popularKeywordItems[].keyword` | `string` | 可选 | 关键词。 | — |
| `popularKeywordItems[].searchVolume` | `integer/null` | 可选 | 搜索量。没有数据时为 null，不补 0。 | — |
| `goodsTrendItems` | `array<object>` | 可选 | 浏览量与卖出件数趋势。 元素说明：浏览量 + 销量趋势单点。 | — |
| `goodsTrendItems[].date` | `string` | 可选 | 日期。 | — |
| `goodsTrendItems[].glanceViews` | `integer/null` | 可选 | 浏览量。某一天没有数据时为 null，不补 0。 | — |
| `goodsTrendItems[].unitSold` | `integer/null` | 可选 | 卖出件数（类目聚合口径，不区分单个父体/子体）。某一天没有数据时为 null，不补 0。 | — |
| `ratioComparison` | `object/null` | 可选 | 退货率 / 搜索购买比及同类目均值；dataStatus=NO_DATA 时为 null。 | additionalProperties=false |
| `ratioComparison.returnRatio` | `number/null` | 可选 | 退货率。没有数据时为 null，不补 0。 | — |
| `ratioComparison.avgReturnRatio` | `number/null` | 可选 | 同类目平均退货率。没有数据时为 null，不补 0。 | — |
| `ratioComparison.searchToPurchaseRatio` | `number/null` | 可选 | 搜索购买比。没有数据时为 null，不补 0。 | — |
| `ratioComparison.avgSearchToPurchaseRatio` | `number/null` | 可选 | 同类目搜索购买比。没有数据时为 null，不补 0。 | — |
| `glanceViewMaxLabel` | `integer/null` | 可选 | 浏览量趋势图纵轴最大刻度标签（前端绘图用）。没有数据时为 null。 | — |
| `glanceViewMinLabel` | `integer/null` | 可选 | 浏览量趋势图纵轴最小刻度标签（前端绘图用）。没有数据时为 null。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询类目商品需求趋势（数据来源亚马逊后台选品指南针）：商品总数、搜索量/点击趋势、最热门关键词、浏览量/销量趋势、退货率/搜索购买比。商品总数为官方全类目口径，与三方样本统计（category_stats_list）数值不同；数据更新可能滞后数月。热词搜索量为亚马逊官方口径、随 days 窗口变化，与三方月度估算（keyword_trend / keyword_asin_list）不可比。只在需要亚马逊后台选品指南针口径时使用，例如官方商品总数、退货率、搜索购买比。三方样本筛选用 category_stats_list，三方报告明细用 category_report_detail。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
