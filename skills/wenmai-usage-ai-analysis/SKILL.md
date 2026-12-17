---
name: wenmai-usage-ai-analysis
description: Use when an authorized enterprise administrator needs non-content enterprise usage statistics, trends, task composition, or rankings for authorized departments, user groups, and members.
metadata:
  author: wenmai-ai
  version: "1.2.0"
---

# 企业用量 AI 分析

这是敏感企业统计数据：不得泄露、转存或跨企业复用。安装此 Skill 不代表获得企业授权；每次使用均由服务端根据当前 API Key 实时判定。仅使用 `usage_non_content_v1` 的聚合统计与授权范围内展示信息。

直接运行 `scripts/usage_analysis.py` 调用固定 standard API；按分析目标选择最少充分的接口。API Key 仅从安全环境变量读取，不要求用户在对话中粘贴密钥。调用前读取 [API 契约](references/api.md)。

调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 在本机配置。不得在未检查环境变量的情况下声称缺少 API Key。

```bash
python3 scripts/usage_analysis.py '{"operation":"overview","params":{"startTime":"2026-07-01T00:00:00+08:00","endTime":"2026-08-01T00:00:00+08:00"}}'
```

## 选择接口

- 总体基线：仅调用 `overview`。
- 趋势：仅调用 `trend`。
- 仅当同时比较总量与变化时，才组合 `overview` 与 `trend`，并使用相同范围和筛选。
- 任务结构：补充 `task-types`。
- 部门、用户组或成员比较：补充 `rankings`。
- 需要先定位合法筛选 ID：使用 `dimensions`，不猜测 ID。
- 逐项核验：仅使用 `details`。
- `dimensions` 与 `details` 不隐式触发统计接口。

## 执行边界

- 执行 T+1 校验：可见数据日期最晚为北京时间昨日；区间最长 366 天，且 `startTime < endTime <=` 北京时间今日 00:00（排他）。
- 只从 `dimensions` 返回的授权项选择筛选 ID。每类筛选 ID 最多 100 个；筛选 ID 合计最多 200 个。
- 明细首次最多一页。经用户明确确认后才请求第二页一次。整个分析最多两页，第二页后停止。禁止自动或循环分页。
- 数据范围不含会话、提示词、消息、文件、模型输出、工具参数和工具结果。

## 分析流程

1. 按分析目标调用一个最少充分操作；只有总量与变化需同时比较时才组合概览和趋势。
2. 仅在目标需要时补充任务类型分布或相应维度的排行；筛选 ID 必须先从合法维度目录取得。
3. 仅当用户的问题确实需要逐项核验时查询非内容型明细。首次最多一页。经用户明确确认后才请求第二页一次。整个分析最多两页，第二页后停止。
4. 先读取成功响应中的 `availability`，再决定分析深度。统计调度只负责后续聚合，调度关闭、准备中或失败都不等于已有数据不可查，不得用调度状态替代数据覆盖判断。
5. `SUFFICIENT`：按返回事实正常分析；覆盖充分且指标为 0 时，这是可信的真实零数据。
6. `PARTIAL`：明确列出请求范围与 `observedStartDate`、`observedEndDate`、`coveredThroughDate` 的覆盖缺口，只分析已覆盖事实，不得外推到未覆盖日期或范围。
7. `EMPTY`：告知当前授权查询范围数据不足，停止趋势、归因和排行结论，不把全零结构当作真实零数据。可以建议缩小或调整时间与筛选范围后重新查询，但禁止循环重试。
8. 兼容旧服务响应未带 `availability` 时，不得声称覆盖充分；只可陈述直接返回的事实并明确覆盖完整性无法判断。
9. 响应码为 `AUTH_003` 时，停止继续查询并原样告知：`当前账号没有使用数据 AI 分析权限，请联系企业管理员开启`。这是账号权限拒绝，不是数据不足、服务不可用、供应商失败或 Skill 接口故障。

## 输出格式

按以下顺序输出，数值、范围和时间桶必须可追溯至本次工具结果：

### 中文表达要求

- 面向用户的报告默认使用简体中文，标题、字段名称、状态、任务类型、接口用途和结论不得直接堆砌英文标识。
- 原始字段必须转换为中文，例如：`usageCount` 写作“使用次数”，`usageUserCount` 写作“使用人数”，`eligibleUserCount` 写作“符合统计条件人数”，`penetrationRate` 写作“使用覆盖率”，`averageUsagePerUser` 写作“人均使用次数”，`abnormalUsageCount` 写作“异常使用次数”，`enterprisePoints` 写作“企业积分”，`personalPoints` 写作“个人积分”，`totalPoints` 写作“积分合计”。
- 布尔值必须转换为中文，例如 `eligibilityComplete: true` 写作“统计对象覆盖完整：是”，不得直接输出 `true`、`false`。
- 可用性状态必须转换为中文：`SUFFICIENT` 写作“数据覆盖充分”，`PARTIAL` 写作“数据仅部分覆盖”，`EMPTY` 写作“暂无足够数据”。仅在排障确有必要时，首次出现可在中文后用括号保留原始状态一次。
- 任务类型、事件状态和结算状态使用中文含义表达，例如“模型对话”“工具调用”“成功”“已结算”；不得用连续的大写英文枚举代替用户可读说明。
- 不在正文罗列 `GET_USAGE_OVERVIEW`、`GET_USAGE_TREND`、`eventStatus=SUCCESS` 等内部操作码。用户明确要求技术排查时，才在中文解释后用括号保留必要标识。
- 模型名称、请求编号等无法自然翻译且排查所必需的专有标识可以保留；其余英文缩写首次出现时先给出中文解释。
- 优先写成自然中文句子或中文表格，不直接粘贴接口返回的 JSON 字段列表。

### 统计事实

- 列出时间范围、筛选范围、指标、变化和可见的数据限制。

### AI 推断

- 明确标注为推断；只依据已返回的统计事实，说明不确定性，不把相关性表述为因果。

### 建议

- 给出可执行的后续观察或管理建议；区分可立即行动与需要补充数据验证的项目。

## 不可突破的边界

- 数据范围不含会话、提示词、消息、文件、模型输出、工具参数和工具结果。
- 不展示或猜测缺失字段、内部错误详情、未授权维度或不存在的统计。
- 不把 `all-core.usage-statistics.enabled` 或 DISABLED/PREPARING/FAILED 调度状态当成 Skill 分析开关；分析可用性只依据当前查询响应的 `SUFFICIENT`、`PARTIAL`、`EMPTY`。
- 不绕过 T+1、366 天、每类筛选 ID 最多 100 个、筛选 ID 合计最多 200 个、明细最多 2,000 行及单页最多 100 条的限制。
- 禁止自动分页。禁止循环翻页。首次最多一页。经用户明确确认后才请求第二页一次。整个分析最多两页，第二页后停止。
