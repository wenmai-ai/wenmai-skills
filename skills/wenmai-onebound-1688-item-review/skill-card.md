# Onebound 1688 商品评论

按商品 ID 与卖家身份获取 1688 评论、回复、时间、买家、规格和评分。

- Provider: Onebound（ONEBOUND）
- Platform: 1688
- Operation: `onebound_1688_item_review`
- Endpoint: `POST /wmapi/v1/onebound/1688-item-review`
- Script: `scripts/onebound_1688_item_review.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Output: standard API 原始 JSON；摘要保留可追溯字段和 `requestId`
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
