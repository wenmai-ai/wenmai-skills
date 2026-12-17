---
name: wenmai-onebound-1688-item-get
description: "Use when a user needs Onebound 1688 product details by product ID, including pricing, wholesale or dropshipping data, inventory, images, attributes, SKUs, seller, sales, location, or related products through the Wenmai standard API."
metadata:
  author: wenmai-ai
  version: "1.0.0"
---

# Onebound 1688 商品详情

## Overview

调用 Wenmai Onebound standard API `onebound_1688_item_get`。只调用固定端点：

- Endpoint: `POST /wmapi/v1/onebound/1688-item-get`
- Auth: Header `secret-key: $WENMAI_API_KEY`
- Script: `scripts/onebound_1688_item_get.py`
- API contract: [`references/api.md`](references/api.md)

构造请求或解释字段前必须阅读 API contract，不接受动态端点。

## Workflow

1. 提取必填 1688 商品 ID `num_iid`，即商品详情页的 offer ID：取链接 `detail.1688.com/offer/` 之后或 `offerId=` 之后的纯数字串（如 `https://detail.1688.com/offer/651711755703.html?offerId=651711755703&hotSaleSkuId=...` 中的 `651711755703`）。它不是 SKU ID，`hotSaleSkuId`、`skuId`、`spm` 等参数值均不可作为 `num_iid`。
2. 仅在用户需要近 30 天成交或分销代发价格时设置 `sales_data`、`agent`。
3. 运行固定脚本并保留原始 JSON。
4. 检查网关 `code`、`message`、`requestId`、`supplier`、`apiCode` 与业务数据。
5. 摘要必须映射到真实响应字段，缺失或授权不可见字段标记为缺失。

## How To Run

调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 在本机配置。不得在未检查环境变量的情况下声称缺少 API Key。Wenmai 个人中心为 https://agent.wenmai-ai.com/；额度或余额不足时按指南充值。

```bash
python3 scripts/onebound_1688_item_get.py '{"num_iid":"610947572360","sales_data":1,"agent":1}'
```

## Request Rules

- `num_iid` 必填，类型为 string。
- `sales_data`、`agent` 仅允许整数 `0` 或 `1`。
- `cache` 仅允许 `yes` 或 `no`；`result_type` 仅允许 `json` 或 `jsonu`；`lang` 仅允许 `cn`、`en` 或 `ru`。
- 仅发送 API contract 定义的字段，不补造默认值。

## Response Rules

- 从 `data.item` 读取价格、起批量、库存、图片、属性、SKU、卖家、成交和发货信息。
- `batch_price`、`onepiece_price` 等授权字段缺失时不得推算。
- 始终保留响应中的 `requestId` 和错误/警告信息（如存在）。

## Error Handling

- 两个 API Key 环境变量均缺失时才提示本机配置，不要求用户在对话中粘贴密钥。
- 参数错误时检查商品 ID、整数开关及公共枚举值。
- HTTP 或网关失败时报告脱敏后的状态码、消息和 `requestId`；额度不足时引导充值。
