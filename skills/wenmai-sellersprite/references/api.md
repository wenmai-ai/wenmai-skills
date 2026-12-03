# SellerSprite V2 API 参考

本文件描述集合共用的 MCP 协议与工具索引。构造业务参数和解释响应字段时，读取对应模块的 API 文档；无需执行命令才能看到参数表。

## 调用规范

| 项目 | 契约 |
|---|---|
| 请求地址 | `${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/mcp/SELLERSPRITE_V2_MCP` |
| 请求方式 | POST |
| Content-Type | `application/json` |
| Accept | `application/json, text/event-stream` |
| 认证 | Header `secret-key`，完整托管稳卖 API Key，不是供应商 Key |
| 协议 | JSON-RPC 2.0，固定 `tools/call` |
| 调用脚本 | Skill 根目录下的 `scripts/query.py` |
| 超时 | `WENMAI_API_TIMEOUT`，默认 180 秒，允许 1～600 秒 |

先自主检查当前进程环境变量 `WENMAI_API_KEY`，缺失再检查 `WENMAI_SECRET_KEY`。不得在未检查环境变量的情况下声称缺少 API Key。仅当两者均未获取到时，才按 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 在本机配置；个人中心为 https://agent.wenmai-ai.com/。密钥完整使用，不展示、不写入文件、日志或命令行。

脚本依次使用 `WENMAI_API_ORIGIN`、`WENMAI_GATEWAY_ORIGIN`，均未设置时使用默认网关。远端 origin 使用 HTTPS 根地址；本机测试可使用 HTTP。客户端注入的本机会话 origin 可以带 `/r/<48位十六进制token>` 路径，脚本原样保留以便 relay 关联 executionId；不展示该 token。HTTP 重定向不跟随。

## 工具索引

| 业务能力 | 工具名 | 详细 API 文档 |
|---|---|---|
| 商品详情 | `asin_detail` | [商品详情](../modules/asin-detail/references/api.md) |
| 商品筛选 | `asin_list` | [商品筛选](../modules/asin-list/references/api.md) |
| 五点与图片 | `asin_content_list` | [内容资产](../modules/asin-content-list/references/api.md) |
| 站内关联流量 | `asin_related_list` | [关联流量](../modules/asin-related-list/references/api.md) |
| 父体/子体月销量 | `asin_sales_trend` | [月销量趋势](../modules/asin-sales-trend/references/api.md) |
| 近期逐日销量估算 | `asin_prediction_sales` | [逐日估算](../modules/asin-prediction-sales/references/api.md) |
| 类目 BSR 估销量 | `bsr_prediction_sales` | [BSR 估算](../modules/bsr-prediction-sales/references/api.md) |
| Keepa 历史趋势 | `keepa_trend` | [价格与历史趋势](../modules/keepa-trend/references/api.md) |
| ASIN 核心词趋势 | `asin_coreKeyword_trend` | [核心流量词](../modules/asin-coreKeyword-trend/references/api.md) |
| 类目定位 | `category_search` | [类目搜索](../modules/category-search/references/api.md) |
| 类目筛选对比 | `category_stats_list` | [类目统计筛选](../modules/category-stats-list/references/api.md) |
| 已知类目报告 | `category_report_detail` | [类目报告](../modules/category-report-detail/references/api.md) |
| 类目分布 | `category_trend` | [市场分布](../modules/category-trend/references/api.md) |
| 商品/品牌/卖家集中度 | `category_top_list` | [头部榜单](../modules/category-top-list/references/api.md) |
| 类目 AI 属性 | `category_ai_feature_list` | [属性挖掘](../modules/category-ai-feature-list/references/api.md) |
| 选品指南针需求报告 | `category_demand_report` | [需求报告](../modules/category-demand-report/references/api.md) |
| 24 个月需求关键词 | `category_demand_trend` | [需求趋势](../modules/category-demand-trend/references/api.md) |
| 关键词批量快照 | `keyword_batch_info` | [关键词快照](../modules/keyword-batch-info/references/api.md) |
| ASIN 流量词 | `keyword_asin_list` | [品找词](../modules/keyword-asin-list/references/api.md) |
| 相关词扩展 | `keyword_related_list` | [词扩展](../modules/keyword-related-list/references/api.md) |
| 关键词历史指标 | `keyword_trend` | [关键词趋势](../modules/keyword-trend/references/api.md) |
| ABA 搜索词筛选 | `keyword_aba_list` | [ABA 搜索词](../modules/keyword-aba-list/references/api.md) |
| ABA 历史趋势 | `keyword_aba_trend` | [ABA 趋势](../modules/keyword-aba-trend/references/api.md) |
| 关键词广告转化 | `keyword_conversion_analysis` | [广告转化](../modules/keyword-conversion-analysis/references/api.md) |
| Google 相对热度 | `keyword_google_trend` | [Google 趋势](../modules/keyword-google-trend/references/api.md) |
| ASIN SP 广告洞察 | `ads_insights_lookup` | [广告洞察](../modules/ads-insights-lookup/references/api.md) |
| 标准评论 | `asin_review_list` | [标准评论](../modules/asin-review-list/references/api.md) |
| 扩展评论 | `asin_review_list_extended` | [扩展评论](../modules/asin-review-list-extended/references/api.md) |

工具名保持原始大小写。每次调用只选择一个固定工具，不运行时发现工具，不将 V1 工具名或参数自动转换为 V2。

## 请求协议

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `jsonrpc` | string | 是 | 固定 `"2.0"` |
| `id` | string | 是 | 本次请求标识；脚本自动生成，响应必须匹配 |
| `method` | string | 是 | 固定 `"tools/call"` |
| `params` | object | 是 | MCP 调用参数 |
| `params.name` | string | 是 | 工具索引中的原始名称 |
| `params.arguments` | object | 是 | 对应模块参数表中的业务字段 |

商品详情的请求形状为 `{"jsonrpc":"2.0","id":"example-request","method":"tools/call","params":{"name":"asin_detail","arguments":{"marketplace":"US","asins":["B08GHW4TBS"]}}}`。这是格式示例，不是实测证据。脚本调用只接收工具名和业务对象，例如 `python3 scripts/query.py asin_detail '{"marketplace":"US","asins":["B08GHW4TBS"]}'`；脚本负责组装信封，密钥仅从环境读取。

业务对象不增加 `request` 包装层，不包含供应商 Key、sessionId 或 initialize 字段。脚本校验类型、必填、枚举、数量、区间及额外字段；跨字段组合仍由上游校验。可选参数省略时保留上游默认，不主动补日期或扩大数量。

## 响应协议

| 位置 | 类型 | 说明 |
|---|---|---|
| `jsonrpc`、`id` | string | 协议版本及与请求匹配的标识 |
| `result` | object | MCP 结果；与 JSON-RPC `error` 二者只能存在一个 |
| `result.isError` | boolean | MCP 工具是否返回错误 |
| `result.structuredContent` | object | 可能出现的结构化业务数据；并非每个响应都提供 |
| `result.content` | array | MCP 内容块；text 块需要先解析其中的 JSON |
| `result.content[].text` | string | 业务 JSON、独立计费 JSON 或错误信息，按内容判断 |
| `error` | object | JSON-RPC 或脚本生成的错误，不能当成功数据 |
| `httpStatus` | integer | 脚本捕获 HTTP 错误时附加的状态，不是业务字段 |

模块的响应表描述解析后的业务 payload，来自随包 outputSchema；不额外套用 REST 的 `data.list` 等包装。`billing` 可能是独立 `content[].text` JSON 块，不能只到 structuredContent 中寻找。按实际响应分别记录业务数据、供应商回执和可用 requestId，不混淆 JSON-RPC id、供应商 requestId 与网关 requestId。

成功响应也可能包含 `PARTIAL`、`no_data`、null、截断或采集范围。只解释实际出现的字段；null 不补零，分页 `hasMore/nextCursor` 不代表已取全量，也不是自动翻页指令。

## 计费口径

`billing.chargedUnits` 表示供应商扣次，不是稳卖积分；供应商剩余额度也不是稳卖余额。普通工具按实际成功回执核对，评论按实际返回数量每 20 条向上取整核对供应商次数；空结果或参数拒绝的实际扣次仍以回执为准。有数据且 chargedUnits 为 0 的响应不应被解释为空结果。

人民币成本、兑换比例与倍率由网关定价配置决定。最终稳卖积分以网关账本为准，不在 Skill 固定写入某次采购单价或请求价格，也不从缺失、非法回执猜测扣次。扩展评论只在用户明确要求时调用；继续翻页须有用户明确范围，每次调用可能独立收费。

## 错误处理

| 情况 | 处理 |
|---|---|
| 缺少凭证 | 先检查两种环境变量，均缺失后才引导本机配置 |
| 参数拒绝 | 对照模块参数表检查必填、类型、枚举、日期、分页与组合条件 |
| 网络、超时、HTTP 或限流 | 报告脱敏错误及可用标识，不自动重试或改走其他环境 |
| JSON-RPC error、isError 或业务 error | 停止成功分析；保留错误，不猜测有效数据或收费成功 |
| 响应 id 不匹配、非法信封、无效内容 | 视为无效响应，不把无关 SSE 消息作为本次成功结果 |
| 部分结果、空结果或截断 | 说明实际覆盖范围、数量和状态，不冒称全量 |

共用脚本生成的错误码为 `NETWORK_ERROR`（连接、超时或错误响应读取失败）、`HTTP_ERROR`（HTTP 错误且正文不是可解析的 MCP 错误响应）、`INVALID_RESPONSE`（无效或不匹配的 MCP 响应）。这些是脚本层标识，不替代上游 JSON-RPC/业务错误码；有合法上游错误时保留其实际内容并脱敏。

## 契约来源

28 个工具的 inputSchema、outputSchema 和描述来自 `references/tools.zip` 内的 `tools.json`，采集日期 2026-12-03。模块文档展开相同 schema，原始 ZIP 供机器校验；`python3 scripts/query.py --describe <工具名>` 与 `--describe-full <工具名>` 仅为本地辅助查询，不访问网络、不收费。

官方参考为 https://www.sellersprite.com/v3/knowledge/feature/mcp-interface-description 和 https://www.sellersprite.com/v3/knowledge/feature/MCP-V1-V2-Migration-Guide 。字段名、类型及工具存在性以随包契约为准；若真实上游拒绝，停止并报告差异，不动态发现或猜改字段。schema 声明不等于实测响应，不证明全部工具的真实验收、性能或 AI 解读已通过。
