---
name: wenmai-damai
description: "大麦数据（Damai）美客多 / Mercado Libre 标准 API 套件。一个顶层 Skill 索引 7 个子 Skill：配额查询、类目搜索、商品搜索、行业概览、销量趋势、评论查询、图搜。市场编码 MLM/MLB/MLA/MLC/MCO，关键词只支持当地语言、不支持中文。类目搜索和配额查询积分为 0，其余每次成功调用 20 积分。当用户需要美客多选品、类目、商品、行业、销量、评论、图搜或大麦额度，或提到 Damai / 大麦数据 / Mercado Libre 时使用；即使用户未明确提及大麦，只要任务需要该数据源也应触发本套件，再按索引只调用所需子 Skill。"
metadata:
  author: wenmai-ai
  version: "1.0.0"
  short-description: 索引大麦美客多七个接口，按需调用对应模块
---

# 大麦数据（Damai）Mercado Libre 套件

## Overview

这是大麦数据的**索引 Skill**。官方包和 Polar is 都只安装这一个顶层 Skill；整个 ZIP 里只能有这一份 `SKILL.md`。
7 个接口的完整契约放在 `modules/<name>/MODULE.md`，不作为独立 Skill 安装，也不要 `load_skill(wenmai-damai-xxx)`。

先加载 `$wenmai-damai`，再按用户目标只阅读并调用需要的子模块，不要默认打完全部付费接口。

- Platform: Mercado Libre（美客多）
- Provider: 大麦数据（Damai）
- Auth: Header `secret-key: $WENMAI_API_KEY`
- 总契约: [`references/api.md`](references/api.md)

## 子 Skill 索引

| 场景 | 子 Skill | Endpoint | 稳卖积分 | 脚本 |
|---|---|---|---|---|
| 配额查询 | [`modules/quota-status`](modules/quota-status/MODULE.md) | `POST /wmapi/v1/damai/quota-status` | 0 | `modules/quota-status/scripts/quota_status.py` |
| 类目搜索 | [`modules/search-categories`](modules/search-categories/MODULE.md) | `POST /wmapi/v1/damai/search-categories` | 0 | `modules/search-categories/scripts/search_categories.py` |
| 商品搜索 | [`modules/search-products`](modules/search-products/MODULE.md) | `POST /wmapi/v1/damai/search-products` | 20 | `modules/search-products/scripts/search_products.py` |
| 行业概览 | [`modules/industry-overview`](modules/industry-overview/MODULE.md) | `POST /wmapi/v1/damai/industry-overview` | 20 | `modules/industry-overview/scripts/industry_overview.py` |
| 商品销量趋势 | [`modules/product-sales-trend`](modules/product-sales-trend/MODULE.md) | `POST /wmapi/v1/damai/product-sales-trend` | 20 | `modules/product-sales-trend/scripts/product_sales_trend.py` |
| 评论查询 | [`modules/review-search`](modules/review-search/MODULE.md) | `POST /wmapi/v1/damai/review-search` | 20 | `modules/review-search/scripts/review_search.py` |
| 商品图搜 | [`modules/image-search`](modules/image-search/MODULE.md) | `POST /wmapi/v1/damai/image-search` | 20 | `modules/image-search/scripts/image_search.py` |

## 怎么选

1. 问套餐/剩余额度：只跑 `quota-status`。返回的 `available_points` 是大麦上游额度，不是稳卖积分。
2. 还没有类目 ID：先跑免费的 `search-categories`，关键词用当地语言，不要用中文。
3. 搜商品：用 `search-products`。有类目 ID 时优先带 `category_id`。
4. 看品类盘面：用 `industry-overview`，必填 `category_id`。
5. 已有商品 ID：销量用 `product-sales-trend`，口碑用 `review-search`。
6. 只有图片：用 `image-search`，`image_url` 或 `image_base64` 至少一个。

付费接口每次成功 `costCredit=20`。先用免费接口把 ID 找准，再打付费接口。

## Workflow

1. 从用户问题映射到上表中的 1 个子 Skill；链路任务按「类目 → 商品 → 行业/趋势/评论/图搜」展开，仍只调用当前步骤需要的接口。
2. 阅读对应 `modules/<name>/MODULE.md` 和 `modules/<name>/references/api.md`，不要凭记忆补字段；子模块不是独立 Skill。
3. 在套件根目录运行该子 Skill 脚本，保留原始 JSON。
4. 检查 `code`、`requestId`、`costCredit`；付费接口成功应为 20，免费接口应为 0。
5. 摘要必须能追溯到响应字段；缺失就写缺失。

## How To Run

调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接用于调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才请参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 获取 `secret-key`，并在本机配置环境变量。不得在未检查环境变量的情况下声称缺少 API Key。Wenmai 个人中心为 https://agent.wenmai-ai.com/；额度或余额不足时，按该指南完成充值。

在套件根目录 `Skills/wenmai-damai/` 执行：

```bash
export WENMAI_API_KEY="replace-with-real-wenmai-api-key"
# 配额查询
python3 modules/quota-status/scripts/quota_status.py '{}'
# 类目搜索
python3 modules/search-categories/scripts/search_categories.py '{"market_code": "MLM", "query": "guantes", "limit": 2}'
# 商品搜索
python3 modules/search-products/scripts/search_products.py '{"market_code": "MLM", "category_id": "MLM190880", "page": 1, "limit": 1}'
# 行业概览
python3 modules/industry-overview/scripts/industry_overview.py '{"market_code": "MLM", "category_id": "MLM190880"}'
# 商品销量趋势
python3 modules/product-sales-trend/scripts/product_sales_trend.py '{"market_code": "MLM", "sku_id": "MLM2382207885", "days": 30}'
# 评论查询
python3 modules/review-search/scripts/review_search.py '{"market_code": "MLM", "sku_id": "MLM2382207885", "page": 1, "limit": 1}'
# 商品图搜
python3 modules/image-search/scripts/image_search.py '{"market_code": "MLM", "image_url": "https://http2.mlstatic.com/D_NQ_NP_752877-CBT98050360504_112025-O.webp", "page": 1, "limit": 2}'
```

脚本将 Wenmai API 原始响应输出为格式化 JSON。不得把 API Key 写入文件、日志或回答。

## Request Rules

- 顶层直接传业务字段，不要增加 `request` 包装层。
- 市场编码只允许 `MLM`、`MLB`、`MLA`、`MLC`、`MCO`；关键词只支持所选市场当地语言，不支持中文。
- 每个子 Skill 的必填字段、分页和枚举以该模块 `references/api.md` 为准。
- 只发送当前子 Skill 文档里的字段，不把其他接口的筛选混进去。

## Response Rules

- 先报告 `code`、`requestId` 和 `costCredit`。
- 大麦 `available_points` 与稳卖 `costCredit` 不是同一口径，不要混用。
- 所有摘要值必须能追溯到原始响应字段；缺失字段标记为缺失，不估算、推断或补造。
- 长列表先汇总再按需展开；存在 `warnings` 时原样保留。

## Error Handling

- 调用前先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- 参数错误时，对照对应子 Skill 的 `references/api.md` 检查必填字段、市场编码、分页和当地语言关键词。
- HTTP、网络、超时、网关错误、`error`、非 `OK` 状态或非 JSON 响应发生时，报告脱敏后的状态码、消息、`requestId` 和 `warnings`，不要把异常或部分数据当作成功。
- 额度或余额不足时，引导用户参考上述使用指南完成充值；不要反复重试或绕过上游限制。
