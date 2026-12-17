---
name: wenmai-onebound-1688-item-search
description: "Use when a user needs Onebound 1688 product search by keyword, price, category, seller, attribute, image, discount, location, quantity, sort order, or seller-info preference through the Wenmai standard API."
metadata:
  author: wenmai-ai
  version: "1.0.0"
---

# Onebound 1688 商品搜索

## Overview

调用 Wenmai Onebound standard API `onebound_1688_item_search`。只调用固定端点：

- Endpoint: `POST /wmapi/v1/onebound/1688-item-search`
- Auth: Header `secret-key: $WENMAI_API_KEY`
- Script: `scripts/onebound_1688_item_search.py`
- API contract: [`references/api.md`](references/api.md)

构造请求或解释字段前必须阅读 API contract，不接受动态端点。

## Workflow

1. 提取必填搜索词 `q`，保留用户提供的价格、类目、卖家、图片或组合过滤条件。
2. 仅使用文档定义的排序和 `seller_info` 枚举。
3. 运行固定脚本并保留原始 JSON。
4. 检查网关元数据、分页统计与 `items.item[]`。
5. 摘要明确页码、结果规模和实际返回字段。

## How To Run

调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 在本机配置。不得在未检查环境变量的情况下声称缺少 API Key。Wenmai 个人中心为 https://agent.wenmai-ai.com/；额度或余额不足时按指南充值。

```bash
python3 scripts/onebound_1688_item_search.py '{"q":"女装","cat":"0","page":1,"start_price":0,"end_price":0,"page_size":40,"seller_info":"no"}'
```

## Request Rules

- `q` 必填且为 string；`page`、`page_size` 为 integer；价格可按文档使用 number 或 string。
- `sort` 仅允许 `bid`、`_bid`、`_sale`、`_credit`；`seller_info` 仅允许 `yes`/`no`。
- 公共枚举：`cache`=`yes|no`、`result_type`=`json|jsonu`、`lang`=`cn|en|ru`。

## Response Rules

- 从 `data.items` 读取页码、结果数、页数和商品列表；字段缺失时标记为未返回，不默认成空对象或空数组。
- 商品摘要只使用标题、图片、价格、销量、ID、标签、地区与详情链接等真实字段。
- 保留 `requestId` 及错误/警告信息。

## Error Handling

- 组合过滤条件必须原样传递，不自行扩展语法。
- 两个 API Key 环境变量均缺失时才提示本机配置，不要求在对话中粘贴密钥。
- HTTP 或网关失败时报告脱敏状态码、消息和 `requestId`；额度不足时引导充值。
