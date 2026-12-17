# Onebound 1688 商品搜索

按关键词、价格、类目、卖家、属性、图片或组合条件搜索 1688 商品。

- Provider: Onebound（ONEBOUND）
- Platform: 1688
- Operation: `onebound_1688_item_search`
- Endpoint: `POST /wmapi/v1/onebound/1688-item-search`
- Script: `scripts/onebound_1688_item_search.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Output: standard API 原始 JSON；摘要保留可追溯字段和 `requestId`
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
