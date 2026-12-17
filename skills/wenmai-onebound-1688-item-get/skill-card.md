# Onebound 1688 商品详情

按商品 ID 获取 1688 价格、批发/代发、库存、图片、属性、SKU、卖家与成交信息。

- Provider: Onebound（ONEBOUND）
- Platform: 1688
- Operation: `onebound_1688_item_get`
- Endpoint: `POST /wmapi/v1/onebound/1688-item-get`
- Script: `scripts/onebound_1688_item_get.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Output: standard API 原始 JSON；摘要保留可追溯字段和 `requestId`
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
