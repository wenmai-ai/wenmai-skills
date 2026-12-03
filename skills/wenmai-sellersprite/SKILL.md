---
name: wenmai-sellersprite
description: "卖家精灵（SellerSprite）V2 的唯一集合入口。用户明确指定卖家精灵 V2 查询商品、销量、关键词、类目、ABA、广告或评论时，只使用本 Skill 的对应模块，不同时读取旧版 wenmai-sellersprite-keyword-miner 等 V1 原子 Skill。28 个固定 V2 工具，提供完整参数文档和共用调用脚本；简短查询不扩展为选品报告。"
metadata:
  author: wenmai-ai
  version: "2.0.2"
---

# 卖家精灵 V2 集合

用户指定卖家精灵 V2 时，只使用本集合和对应模块，不读取旧 V1 原子 Skill（如 `wenmai-sellersprite-keyword-miner`），不混入其月份、鉴权、路由或分析指引。已有模块足够回答时，不展开其他 Skill。

这是一个集合索引 Skill，只有本文件注册为 Skill。根据用户任务读取对应 `modules/<工具名将下划线替换为短横线>/MODULE.md`，按需阅读当前模块。调用共用 `scripts/query.py`，所有业务请求经过稳卖 MCP 网关。使用包内固定的下划线 V2 工具名；脚本原样发送已声明名称和用户参数，不增加旧名称兼容映射。

## 任务路由

| 用户任务 | 模块 |
| --- | --- |
| ASIN 详情、筛选商品、五点图片、关联商品 | `asin-detail`、`asin-list`、`asin-content-list`、`asin-related-list`；详情没有月销量，要月销量时补读 `asin-sales-trend` |
| 月销量、近期逐日销量、按类目 BSR 估销量、价格走势 | `asin-sales-trend`、`asin-prediction-sales`、`bsr-prediction-sales`、`keepa-trend` |
| 类目搜索、筛选对比、市场报告、分布、头部榜单 | `category-search`、`category-stats-list`、`category-report-detail`、`category-trend`、`category-top-list` |
| 类目需求趋势、选品指南针、AI 画像 | `category-demand-trend`、`category-demand-report`、`category-ai-feature-list` |
| 关键词快照、趋势、相关词、竞品流量词、ASIN 核心词 | `keyword-batch-info`、`keyword-trend`、`keyword-related-list`、`keyword-asin-list`、`asin-coreKeyword-trend` |
| ABA 搜索词、ABA 趋势、广告转化、Google 趋势 | `keyword-aba-list`、`keyword-aba-trend`、`keyword-conversion-analysis`、`keyword-google-trend` |
| 竞品广告活动及广告组洞察 | `ads-insights-lookup` |
| 评论、VOC、差评 | `asin-review-list`；仅明确要求扩展版或更完整评论时用 `asin-review-list-extended` |

## 调用规则

先读所选模块的 `MODULE.md` 和 `references/api.md`。模块的参数表、类型、必填、枚举、嵌套约束、请求示例和响应字段直接用于构造请求与解读结果；共用鉴权、请求信封和计费说明见顶层 [`references/api.md`](references/api.md)。只读取当前任务所需模块，不一次展开 28 份文档。

常规调用不需要先运行参数查询命令。核对机器原始契约时，可辅助使用 `python3 scripts/query.py --describe <工具名>` 查看 inputSchema，或 `--describe-full <工具名>` 查看完整 schema；二者仅读随包数据，不访问网络、不收费。模块响应表是 schema 声明，不代表所有字段在每次调用中都出现。

业务调用形式为 `python3 scripts/query.py <工具名> '<JSON arguments>'`。保留用户指定的 marketplace、标识符、筛选、时间和数量，不填猜测字段。未指定的可选参数省略，不根据今天主动补月份，不静默改名、截断、拆单。分页 `hasMore/nextCursor` 仅表示可继续，只有用户要求全量、继续翻页或明确数量超过本页时才继续；每页单独收费。

先自主检查当前进程环境变量 `WENMAI_API_KEY`，缺失再检查 `WENMAI_SECRET_KEY`；只判断是否存在，不枚举环境变量或输出值。不得在未检查环境变量的情况下声称缺少 API Key。完整使用托管密钥，不截断，不展示，不写入脚本、文档、日志或命令行。两者均缺失时才提示本机配置，使用指南为 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html，个人中心为 https://agent.wenmai-ai.com/。客户端注入的 `WENMAI_API_ORIGIN` 可能是带会话路径的本地代理；调用共用脚本会保留完整路径并携带会话归属。独立运行可用 `WENMAI_GATEWAY_ORIGIN` 设置网关。保持当前环境与完整 origin，不覆盖代理路径、不另写 curl 直连或运行时重映射工具名。

## 结果与计费

保留原始 JSON。先判断 JSON-RPC `error`、MCP `result.isError`、业务 `error`；调用失败即以该回执说明问题并结束本次查询，不动态发现目录、换名称或绕过脚本重试。按真实 payload 解读 `billing.chargedUnits`、供应商 requestId、结果完整性、时间范围、币种、单位和分页；网关 requestId 与供应商 requestId 不混为一个。供应商次数不是稳卖积分；不得把 `remainingUnits` 解释为稳卖余额。

正常工具按供应商成功调用扣次，评论按实际返回每 20 条向上取整；空结果及参数拒绝不扣供应商次数。以真实回执核对，回执缺失时标记无法确认，不猜测。评论标准版最多 100 条，扩展版最多 500 条且可能约两分钟；默认不使用扩展版，也不默认取满数量。对 `PARTIAL`、`no_data`、采集状态及 coverage 明确说明，不补造缺失字段。

独立 V2 的计费要求是供应商实际扣费折算人民币，再按人民币到稳卖积分的配置换算，最后乘以 2；不是每请求固定 3 分，也不是扣次直接乘 3。`chargedUnits` 表示供应商次数，必须结合已核实套餐的实付金额和次数才能计算成本；不能凭次数猜人民币金额。仅使用 `/mcp/SELLERSPRITE_V2_MCP`，不回退旧 V1 入口。回执缺失时不得默认 1 次，真实结算以网关账本为准。

销量、销售额为估算，不是 Amazon 真实订单。类目 TopN 样本口径与选品指南针全量口径不得混算；只能用响应可追溯字段计算结论。用户指定的销量时间窗没有数据时，明确该窗口无法判断涨跌并结束；保留原 ASIN，不自行换父体、扩大到旧年份或追加 BSR、预测等替代查询。缺失只证明本次覆盖不足，不证明销量为零、没有下降或采集缺失的原因。

## 回答口径

用户要简短概括时，只回答所问指标、其时间与必要缺失说明。价格快照不能证明降价发生月份，趋势相关性不能证明促销或旺季因果；将推测明确标为待验证，不用“唯一可信”“质量没有问题”等绝对结论。评分数与文字评论数是不同指标，只报告响应实际给出的含义，缺少文字评论数就标未提供，不从评分数推算。父体月销量是估算口径、子体销量是搜索页购买提示口径；当月估算不是截至今天的累计订单。滚动30天逐日估算与自然月销量分开说明；用户未要求时间范围时省略可选日期，让上游给默认范围。只读取所需模块和指标，已有字段足够时停止，不为简短任务额外展开半年分析。

“价格、评分、目前月销量”这类简短详情任务：详情仅选择所需 `includeFields`；补读月销量模块后用 `asin_sales_trend` 的 `metrics=["parentSales"]`，保留其默认范围，只摘录最新返回月份并写“父体月销量估算”。用户要子体时再取 `childSales`，缺失明确说明。该任务无需逐日预测、滚动求和或季节性判断，响应日期就是报告范围，不自动补当前月起止日期。包的位置以 `load_skill` 返回路径为准，直接调用该路径，不全盘搜索替代包。
