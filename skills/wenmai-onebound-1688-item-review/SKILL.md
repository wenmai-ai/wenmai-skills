---
name: wenmai-onebound-1688-item-review
description: "Use when a user needs Onebound 1688 product reviews by product ID and seller identity, including review content, seller replies, timestamps, buyer identity, purchase quantity, specifications, or star level through the Wenmai standard API."
metadata:
  author: wenmai-ai
  version: "1.0.0"
---

# Onebound 1688 商品评论

## Overview

调用 Wenmai Onebound standard API `onebound_1688_item_review`。只调用固定端点：

- Endpoint: `POST /wmapi/v1/onebound/1688-item-review`
- Auth: Header `secret-key: $WENMAI_API_KEY`
- Script: `scripts/onebound_1688_item_review.py`
- API contract: [`references/api.md`](references/api.md)

构造请求或解释字段前必须阅读 API contract，不接受动态端点。

## Workflow

1. 同时提取 `num_iid`、`user_id` 和 `nick`，三者均必填；其中 `num_iid` 为 1688 商品（offer）ID，取链接 `detail.1688.com/offer/` 之后或 `offerId=` 之后的纯数字串，不得使用 `hotSaleSkuId`、`skuId` 等 SKU 参数值。
2. 用户指定翻页时传递整数 `page`，否则不补造页码。
3. 运行固定脚本并保留原始 JSON。
4. 检查网关元数据与 `items.item[]` 评论记录。
5. 摘要只引用实际返回的评论、回复、时间、规格与评分。

## How To Run

调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 在本机配置。不得在未检查环境变量的情况下声称缺少 API Key。Wenmai 个人中心为 https://agent.wenmai-ai.com/；额度或余额不足时按指南充值。

```bash
python3 scripts/onebound_1688_item_review.py '{"num_iid":"612398037607","user_id":"3838217801","nick":"浙江祥珑科技","page":1}'
```

## Request Rules

- `num_iid`、`user_id`、`nick` 必填且均为 string；`page` 为 integer。
- `cache` 仅允许 `yes`/`no`；`result_type` 仅允许 `json`/`jsonu`；`lang` 仅允许 `cn`/`en`/`ru`。
- 仅发送 API contract 定义的字段。

## Response Rules

- 从 `data.items.item[]` 读取内容、卖家回复、发布时间、买家昵称、购买数量、规格与评分。
- 联合类型或空值字段保持原样，不强制转换。
- 保留 `requestId` 及错误/警告信息。

## Error Handling

- 缺少任一卖家身份字段时先向用户索取，不猜测。
- 两个 API Key 环境变量均缺失时才提示本机配置，不要求在对话中粘贴密钥。
- HTTP 或网关失败时报告脱敏状态码、消息和 `requestId`；额度不足时引导充值。
