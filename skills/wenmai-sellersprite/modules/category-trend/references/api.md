# category_trend API 参考

## 调用规范

查询类目市场分布 / 分桶统计：销售、上架、评分、价格、卖家与 A+ 视频等。

请求方式为 POST，请求地址为 `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP`。认证头为 `secret-key`，使用完整托管密钥；凭证读取与 JSON-RPC 信封见[通用协议](../../../references/api.md)。
工具名为 `category_trend`，业务字段放入 `params.arguments`。从 Skill 根目录调用共用 `scripts/query.py`，不增加 request 包装层。

## 请求参数

下表覆盖随包 inputSchema 的业务字段与嵌套字段。必填列描述当前对象内的要求；可选父对象省略时不需要补其子字段。未指定的可选项省略，默认值仅在 schema 声明时列出。

| 参数 | 类型 | 必填 | 说明 | 约束 |
|---|---|---|---|---|
| `marketplace` | `string` | 是 | 站点代码。 | enum=["AE","AU","BR","CA","DE","ES","FR","IN","IT","JP","MX","UK","US"] |
| `categoryId` | `string` | 是 | 类目节点 ID 完整路径（nodeIdPath，冒号分隔，如 1055398:284507:289668:289719:3736921）；一级部门节点为单段。深层节点的短节点 ID 传给下游会静默查空，请先用 category_search(keyword=类目名) 获取完整路径。 | — |
| `metrics` | `array<string>` | 是 | 分布 / 分桶趋势指标，至少一个，不允许重复；只能使用 items.enum 中的值。评分相关请用 ratingsCount（评分数分布）或 ratingValue（评分值分布），不支持 rating。 | minItems=1；maxItems=9；uniqueItems=true；items.enum=["industrySales","shelfTime","shelfTrend","ratingsCount","ratingValue","price","sellerType","sellerNation","apVideo"] |
| `dataMonth` | `string` | 否 | 数据归档月份，格式 yyyyMM。只有用户明确要求指定历史月份时才传；不要根据当前日期主动推断。不传时使用最新可用月份；显式传入必须是可用历史月份，晚于最新或未归档会直接报错。响应中的 dataMonth 是实际使用的月份。注意：industrySales（行业销量/销售额）仅覆盖下游最新可用窗口，不支持按 dataMonth 回溯历史；历史月份的类目销量/销售额请改用 category_report_detail（monthlyList 覆盖近 24 个月）。 | pattern="^\\d{6}$" |
| `topN` | `integer` | 否 | 分桶统计的样本头部数量，缺省 100。 | minimum=1 |
| `months` | `integer` | 否 | 行业销售趋势回溯月数，缺省 5。 | minimum=1 |

业务参数根对象 `additionalProperties=false`，不接受表外字段。

## 请求示例

业务参数示例：`{"marketplace":"US","categoryId":"172282","metrics":["industrySales"]}`

从 Skill 根目录执行 `python3 scripts/query.py category_trend '{"marketplace":"US","categoryId":"172282","metrics":["industrySales"]}'`。

示例仅说明请求形状，不是实测成功响应。示例中的 ASIN、类目或关键词须替换为用户的真实目标；参数组合仍受上游业务校验。

## 响应结构

下表来自该工具的 outputSchema，是 schema 声明的业务 payload，不是每次调用必然出现的实测字段。JSON-RPC/MCP 外层及独立 billing 回执见[通用协议](../../../references/api.md)。业务对象可能位于 `result.structuredContent` 或解析后的 `result.content[].text`；按实际响应定位，不额外添加 data 包装层。nullable 字段保留 null，不以 0 或空字符串替代。

schema 要求列描述相应父对象存在时的必需字段，不覆盖实际调用的缺失、错误或部分结果状态。

| 字段 | 类型 | schema 要求 | 说明 | 约束 |
|---|---|---|---|---|
| `dataMonth` | `string` | 必需 | 实际使用的归档月份，格式 yyyyMM。 | — |
| `periodStart` | `string` | 必需 | 分布/分桶指标实际覆盖的日期区间起点，格式 yyyy-MM-dd；industrySales 的实际月份见 metrics[].months。 | — |
| `periodEnd` | `string` | 必需 | 分布/分桶指标实际覆盖的日期区间终点，格式 yyyy-MM-dd；industrySales 的实际月份见 metrics[].months。 | — |
| `metrics` | `array<object>` | 必需 | 按请求指标顺序返回。 | — |
| `metrics[].metric` | `string` | 必需 | 指标名。 | — |
| `metrics[].buckets` | `array<object>` | 必需 | 分桶列表。 元素说明：分桶数据；不同指标仅包含可得的字段。 | — |
| `metrics[].buckets[].key` | `string` | 可选 | 分桶键；sellerType 使用 AMZ/FBA/FBM/NA。 | — |
| `metrics[].buckets[].label` | `string` | 可选 | 分桶标签；sellerType 中 NA 表示无属主，不自动合并到 AMZ。 | — |
| `metrics[].buckets[].products` | `integer` | 可选 | 商品数。 | — |
| `metrics[].buckets[].sales` | `integer` | 可选 | 分桶销量（类目聚合口径，不区分单个父体/子体）。 | — |
| `metrics[].buckets[].revenue` | `number` | 可选 | 销售额。 | — |
| `metrics[].buckets[].productShare` | `number` | 可选 | 商品数占该指标分桶样本总数的比例。 | — |
| `metrics[].buckets[].rating` | `number` | 可选 | 评分。 | — |
| `metrics[].buckets[].asinShare` | `number` | 可选 | ASIN 占比。 | — |
| `metrics[].buckets[].salesShare` | `number` | 可选 | 分桶销量占该指标样本总销量的比例（类目聚合口径，不区分单个父体/子体）。 | — |
| `metrics[].buckets[].revenueShare` | `number` | 可选 | 销售额占该指标分桶样本总销售额的比例。 | — |
| `metrics[].months` | `array<string>` | 可选 | 行业销售趋势时间轴；仅该指标返回。 | — |
| `billing` | `object` | 可选 | 本次调用的计费信息。 | — |
| `billing.requestId` | `string` | 可选 | 本次请求的编号。 | — |
| `billing.chargedUnits` | `integer` | 可选 | 本次调用扣了几次。 | — |
| `billing.remainingUnits` | `integer` | 可选 | 本次调用扣完以后还剩几次。 | — |

业务 payload 根对象的 schema 声明 `additionalProperties=false`；表内 billing 字段与独立 MCP 计费内容块分别按实际位置读取。

## 使用要点

查询类目市场分布 / 分桶统计：销售、上架、评分、价格、卖家与 A+ 视频等。topN 为三方样本口径（默认 100），总量与全量统计存在抽样差异。industrySales 仅返回下游最新可用窗口（默认最新 12 个月），不支持按 dataMonth 回溯历史；历史月份的类目销量/销售额用 category_report_detail。只看类目内部怎么分布：销售、上架、评分、价格、卖家、A+。不要用它回答「市场大不大」这种总量问题。

请求与响应字段按上述表格解释；保留实际时间范围、单位、分页及结果状态。可选输出由 includeFields 等参数控制时，只解读实际返回字段。进一步核对原始 schema 可辅助使用 `--describe` 或 `--describe-full`，不是阅读文档前的必需步骤。

## 错误处理

先检查 HTTP/JSON-RPC 错误、`result.isError` 和业务错误，再读取成功数据；错误与部分结果不混作完整成功。参数拒绝时核对必填、类型、枚举和组合条件，网络、超时、限流或业务错误不自动重试。只输出脱敏错误和可用 requestId；计费以独立回执和网关账本为准。

## 契约来源

参数和响应字段来源为包内 `references/tools.zip` 的 `tools.json`，采集日期 2026-12-03。它保留完整 schema 描述；本页表格列出字段定义与声明约束，工具语义见使用要点。官方参考与实际响应验证边界见[通用协议](../../../references/api.md)。本页不将 schema 声明包装成全量真实验收结论。
