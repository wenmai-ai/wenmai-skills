# Keepa Product History

Keepa 商品历史接口，用于按 Amazon ASIN 查询价格、BSR、Buy Box、报价、评分、评论数、卖家数量和月销量等时间序列。

固定调用 Wenmai Keepa standard API `get_keepa_product_history`，不接受动态端点或其他操作。

- Provider: Keepa
- Platform: Amazon（亚马逊）
- Operation: `get_keepa_product_history`
- Endpoint: `POST /wmapi/v1/keepa/get-keepa-product-history`
- Script: `scripts/keepa_product_history.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Inputs: JSON 对象；必填字段、包装层、默认值和限制以 API 契约为准
- Output: 原始 JSON 响应；摘要必须可追溯并映射到响应字段，同时保留存在的 `requestId` 和 `warnings`
- Limitations: 不接受动态端点；不静默截断或补造数据；不绕过上游额度、参数、市场或分页限制
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
