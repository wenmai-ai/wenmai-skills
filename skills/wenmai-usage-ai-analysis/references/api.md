# 企业用量 AI 分析 API 参考

直接运行 `scripts/usage_analysis.py`。脚本默认使用官方地址 `https://all-api.wenmai-ai.com/wmapi/v1`，本地联调可通过 `WENMAI_API_ORIGIN` 或 `WENMAI_GATEWAY_ORIGIN` 覆盖 origin；鉴权使用 `secret-key: $WENMAI_API_KEY`。六个接口路径由代码白名单决定，不接受调用参数提供的路由、域名或服务商。

调用前先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。使用指南：https://skill.wenmai-ai.com/wenmaiskills/use_guide.html。

输入格式为 `{"operation":"overview","params":{...}}`。Skill 只执行分析目标需要的最少操作；每次实际 API 调用按服务端当时生效的动态价格规则独立计费，缺少价格规则、价格为空或价格为 0 时按 0 积分放行，最终模型生成按模型链路另行计费。

## 公共边界

- 北京时间 T+1：可见数据最晚为昨日；时间范围最长 366 天，且 `startTime < endTime <=` 北京时间今日 00:00（排他）。
- `deptIds`、`userGroupIds`、`userIds` 只能选择当前授权范围。每类筛选 ID 最多 100 个；筛选 ID 合计最多 200 个。
- 明细首次最多一页。经用户明确确认后才请求第二页一次。整个分析最多两页，第二页后停止。
- 不请求或展示内容数据、原始内部错误、未授权维度或不存在的统计。

## 固定操作

| operation | apiCode | POST path | 用途 |
| --- | --- | --- | --- |
| `overview` | `usage_analysis_overview` | `/usage-analysis/overview` | 聚合基线 |
| `trend` | `usage_analysis_trend` | `/usage-analysis/trend` | 日、周或月趋势 |
| `task-types` | `usage_analysis_task_types` | `/usage-analysis/task-types` | 任务类型构成 |
| `rankings` | `usage_analysis_rankings` | `/usage-analysis/rankings` | 授权维度排行 |
| `details` | `usage_analysis_details` | `/usage-analysis/details` | 非内容型逐项核验 |
| `dimensions` | `usage_analysis_dimensions` | `/usage-analysis/dimensions` | 合法筛选项目录 |

## 共同统计筛选

`overview`、`trend`、`task-types` 与 `rankings` 使用下表。每类筛选 ID 最多 100，三类 ID 合计最多 200。

| 字段 | 类型 | 必填 | 规则 |
| --- | --- | --- | --- |
| `startTime` | string | 是 | ISO-8601 起始时刻 |
| `endTime` | string | 是 | ISO-8601 排他结束时刻 |
| `timeGrain` | string | 否 | `DAY`、`WEEK`、`MONTH`；默认 `DAY` |
| `deptIds` | array | 否 | 非负整数 ID；可含 `0`；最多 100 |
| `userGroupIds` | array | 否 | 正整数 ID；最多 100 |
| `userIds` | array | 否 | 正整数 ID；最多 100 |
| `taskTypes` | array | 否 | 任务类型枚举：`MODEL_CONVERSATION`、`MCP_CALL`、`IMAGE_GENERATION`、`VIDEO_GENERATION`、`RESEARCH_REPORT`、`OTHER` |

## `overview`

请求仅使用共同统计筛选。`data` 是对象：`usageCount`、`usageUserCount`、`eligibleUserCount`、`penetrationRate`、`averageUsagePerUser`、`abnormalUsageCount`、`enterprisePoints`、`personalPoints`、`totalPoints`、`eligibilityComplete`。仅需要总体基线时调用本接口。

## `trend`

请求仅使用共同统计筛选。`data` 是时间桶数组；每项为 `bucketStart`、`usageCount`、`usageUserCount`、`eligibleUserCount`、`penetrationRate`、`totalPoints`。仅需要变化趋势时调用本接口。

## `task-types`

请求仅使用共同统计筛选。`data` 是任务类型数组；每项为 `taskType`、`displayName`、`usageCount`、`ratio`、`usageUserCount`、`usageUserRatio`、`totalPoints`、`totalPointsRatio`。仅在任务结构或类型异常问题中调用。

## `rankings`

请求使用共同统计筛选，另支持下列字段。

| 字段 | 类型 | 必填 | 默认 | 范围 |
| --- | --- | --- | --- | --- |
| `dimension` | string | 否 | `MEMBER` | `DEPT`、`USER_GROUP`、`MEMBER` |
| `limit` | integer | 否 | 10 | 1–100 |

`data` 是排行数组；每项为 `dimensionId`、`currentName`、`deleted`、`usageCount`、`usageUserCount`、`eligibleUserCount`、`totalPoints`。仅在比较部门、用户组或成员时调用。

## `details`

请求字段如下；明细窗口最多 2,000 行。

| 字段 | 类型 | 必填 | 规则 |
| --- | --- | --- | --- |
| `startTime` | string | 是 | ISO-8601 起始时刻 |
| `endTime` | string | 是 | ISO-8601 排他结束时刻 |
| `userIds` | array | 否 | 正整数 ID；最多 100 |
| `taskTypes` | array | 否 | 任务类型枚举 |
| `page` | integer | 否 | 正整数；默认 1 |
| `pageSize` | integer | 否 | 1–100；默认 20 |

`data` 是对象：`items`、`total`、`page`、`pageSize`、`summary`；`summary` 为 `rangeStart`、`rangeEndExclusive`、`totalPoints`。每个 `items` 项为 `eventKey`、`sourceSystem`、`sessionId`、`requestId`、`userId`、`memberName`、`eventTime`、`taskType`、`eventType`、`modelCode`、`targetCode`、`enterprisePoints`、`personalPoints`、`totalPoints`、`eventStatus`、`settlementStatus`、`deptIds`、`userGroupIds`。仅用于非内容型逐项核验。

## `dimensions`

请求字段如下。

| 字段 | 类型 | 必填 | 规则 |
| --- | --- | --- | --- |
| `dimensionType` | string | 是 | `DEPT`、`USER_GROUP`、`MEMBER` |
| `keyword` | string | 否 | 最多 100 字符 |
| `page` | integer | 否 | 正整数；默认 1 |
| `pageSize` | integer | 否 | 1–100；默认 20 |

`data` 是对象：`items`、`total`、`page`、`pageSize`、`hasMore`；每个 `items` 项为 `id`、`name`、`deleted`。仅用于取得授权筛选项，不会隐式调用统计接口。

## 响应状态与常见错误

标准外层响应为 `code`、`message`、`data` 和可选 `requestId`。成功的 `code` 为 `OK`；新服务的 `data` 包含业务 `result` 与查询范围 `availability`。脚本对白名单字段投影后返回 `code`、业务 `data` 和 `availability`，不会透传调试字段。

`availability.status` 仅有三种：

- `SUFFICIENT`：请求范围覆盖充分；业务指标为 0 是真实零数据，可以正常分析。
- `PARTIAL`：只覆盖部分请求范围或企业历史覆盖不完整；必须依据 `observedStartDate`、`observedEndDate`、`coveredThroughDate` 明确缺口，不得外推。
- `EMPTY`：授权查询范围没有聚合覆盖证据；必须告知数据不足，并停止趋势、归因和排行结论，不能把返回结构中的 0 当作真实零数据。

统计调度只负责后续数据聚合。`all-core.usage-statistics.enabled` 关闭或调度处于 DISABLED、PREPARING、FAILED，不会阻断已有数据查询，也不是 Skill 的分析开关。standard API 将账号权限拒绝投影为 `AUTH_003`，Skill 必须固定提示“当前账号没有使用数据 AI 分析权限，请联系企业管理员开启”，不得解释成数据不足、服务不可用、供应商失败或 Skill 接口故障；参数、枚举、时间、分页和未知字段错误为 `INVALID_PARAMS`，ID 数量错误为 `FILTER_ID_LIMIT_EXCEEDED` 或 `FILTER_ID_TOTAL_EXCEEDED`，明细窗口超过 2,000 行为 `DETAIL_WINDOW_EXCEEDED`；未预期服务错误为 `USAGE_ANALYSIS_UNAVAILABLE`。

`availability` 包含 `requestedStartDate`、`requestedEndDateExclusive`、`coveredThroughDate`、`observedStartDate`、`observedEndDate` 和安全 `message`。为支持服务端滚动升级，脚本仍接受旧服务直接返回业务 `data`，但这种响应没有 `availability`；Skill 不得因此声称覆盖充分。非 OK 响应只保留安全的 `code`、`message`、`requestId`。畸形响应、传输和读取错误使用固定安全错误，不会回显请求头、密钥、内部响应正文或堆栈。缺少密钥时设置 `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）。
