---
name: wenmai-patent-inspect
description: "亚马逊 Listing 专利风险检查（WENMAI_PATENT）：传入 Amazon Listing 标题（title）和五点卖点（bullet_points，1～5 条），由 AI 提炼核心品类、功能与使用场景并检索专利库，返回专利风险等级（none/low/medium/high）、是否存在风险（has_risk）、风险提示文案（risk_message）和疑似关联品牌（brands）。用于 Amazon 上架前专利初筛、侵权风险排查、Listing 专利扫描。每次成功调用扣 50 稳卖积分，正常耗时 10～20 秒，结果仅供参考不构成法律结论。"
metadata:
  author: wenmai-ai
  version: "1.0.0"
---

# 亚马逊专利风险检查（WENMAI_PATENT）

## Overview

调用 Wenmai 专利风险检查标准 API，对单条 Amazon Listing 的标题与五点卖点做专利侵权风险初筛。只调用以下固定端点，不接受动态端点或其他操作：

| 能力 | Endpoint | Script |
|------|----------|--------|
| 亚马逊专利风险检查 | `POST /wmapi/v1/patent/inspect` | `scripts/inspect_patent.py` |

- Auth: Header `secret-key: $WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）
- API contract: [`references/api.md`](references/api.md)

在构造请求或解释字段前阅读 `references/api.md`，以其中的参数约束、计费口径、响应字段和错误定义为事实来源。

## 特点与注意事项

- **按次计费**：每次成功调用（HTTP 200 且 `code="OK"`）扣除 **50 稳卖积分**；参数拦截或上游任意报错（4xx/5xx）均自动回滚、实扣 0 积分。
- **重复提交仍计费**：相同的标题和卖点短时间重复提交会命中上游缓存（返回更快），但**同样扣费**，不要对同一条 Listing 无故重复调用。
- **正常耗时 10～20 秒**：接口需执行 AI 提炼品类/功能/场景及专利库检索，脚本默认超时 120 秒（上游要求客户端超时 > 30 秒），调用时耐心等待，不要误判为卡死而立即重发。
- **非法律结论**：`risk_level="none"` 表示「未检测到同类专利风险」，不代表「绝对无侵权风险」或法律担保；向用户呈现结果时必须保留谨慎措辞。

## Workflow

1. 收集待检 Amazon Listing 的 `title`（1～500 字符）和 `bullet_points`（1～5 条字符串，至少 1 条非空）。
   - 直接使用真实英文 Listing 文案即可，不需要预先清洗或翻译（AI 会自动识别核心品类、功能与使用场景）。
   - 若用户一次提供多个 Listing，先提示用户「每条 Listing 单独调用一次、每次成功扣 50 稳卖积分」，确认后再逐条调用。
2. 运行 `scripts/inspect_patent.py` 发起请求；脚本会在调用前做本地参数校验（必填、长度、条数、非空），校验不通过立即失败且不扣费。
3. 检查响应外层 `code`、`requestId`、`costCredit`，以及 `data` 中的 `core_product_name`、`has_risk`、`risk_level`、`risk_message`、`brands`、`request_id`。
4. 基于原始响应输出结构化结论：
   - 明确列出提炼出的 `core_product_name`、`risk_level`、`has_risk`、`brands`（如有）和 `risk_message`；
   - 若 `risk_level="none"`，表述为「未检测到同类专利风险，建议上架前仍结合外观/发明专利库做人工复核」；
   - 若 `has_risk=true`，明确列出风险等级与涉及品牌，建议核查对应品牌专利保护范围后再决定是否上架或调整卖点/结构。

## How To Run

调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接用于调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才请参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 获取 `secret-key`，并在本机配置环境变量。不得在未检查环境变量的情况下声称缺少 API Key。Wenmai 个人中心为 https://agent.wenmai-ai.com/；额度或余额不足时，按该指南完成充值。

```bash
export WENMAI_API_KEY="replace-with-real-wenmai-api-key"
python3 scripts/inspect_patent.py '{
  "title": "Double Wall Glass Dessert Cups, 8oz Insulated Borosilicate Bowls, Set of 4",
  "bullet_points": [
    "DOUBLE-LAYER INSULATION keeps desserts cold longer",
    "BOROSILICATE GLASS resists thermal shock",
    "8OZ CAPACITY ideal for ice cream and parfait",
    "DISHWASHER SAFE for easy cleanup",
    "SET OF 4 for entertaining guests"
  ]
}'
```

脚本将 Wenmai 标准 API 原始响应输出为格式化 JSON。不得把 API Key 写入文件、日志或回答。

## Request Rules

- `title`：必填，字符串，去除首尾空白后长度 1～500 字符。
- `bullet_points`：必填，字符串数组，1～5 条，至少包含 1 条非空白字符串。
- 仅发送 `references/api.md` 定义的 `title` 与 `bullet_points` 两个字段，不附加未定义参数。
- 不要为了缩短内容而自行改写或丢失用户原有核心功能词；若原 Listing 标题超 500 字符或卖点超 5 条，应向用户说明限制并确认裁剪方案后再调用。

## Response Rules

- 完整保留并映射原始字段：`core_product_name`、`has_risk`、`risk_level`、`risk_message`、`brands`、`request_id` 及外层 `requestId`、`costCredit`。
- 严禁将 `risk_level="none"` 包装成「官方担保无风险」「绝对不会侵权」等承诺性措辞。
- 严禁编造上游未返回的专利号、权利人明细或额外品牌；该接口返回的是风险初筛等级与最多 3 个关联品牌名，不包含专利明细。

## Error Handling

- 调用前先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- 参数错误（如 `REQ_001` 或脚本本地拦截）时，核对 `title` 是否为空/超 500 字、`bullet_points` 是否为 1～5 条且至少 1 条非空；若用户未提供 `bullet_points`，先向用户追问卖点，**严禁自行编造五点卖点代传**。
- 余额或积分不足（`BILL_001`）时，引导用户前往 https://agent.wenmai-ai.com/ 完成充值，不要反复重试。
- 上游返回 `PROVIDER_012`（上游参数校验失败）、`PROVIDER_003`（业务错误）、`PROVIDER_001`（超时）、`PROVIDER_002`（上游故障）、`PROVIDER_004`（限流）、`PROVIDER_005`（上游鉴权异常）均不扣费（`costCredit=0`）：
  - 若入参已符合 `title`（1～500 字符）和 `bullet_points`（1～5 条非空）约束却仍报 `PROVIDER_012` 或 `PROVIDER_003`，**不要擅自改写用户标题/卖点并反复试探重试**，也**不要在未征得用户同意的情况下自行长时间抓取 USPTO/Google Patents 替代接口结果**；
  - 应立即如实向用户报告脱敏后的错误码、上游原因、网关 `requestId`，明确说明「本次未扣费（0 积分）」，并询问用户是稍后重试还是改为人工专利检索。
