# 大麦数据（Damai）商品销量趋势

大麦数据（Damai）Mercado Libre / 美客多商品销量趋势接口，固定调用 Wenmai standard API `damai_product_sales_trend`，不接受动态端点或其他操作。

- Provider: 大麦数据（Damai）
- Platform: Mercado Libre（美客多）
- Operation: `damai_product_sales_trend`
- Endpoint: `POST /wmapi/v1/damai/product-sales-trend`
- Parent: `$wenmai-damai`
- Script: `modules/product-sales-trend/scripts/product_sales_trend.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Inputs: JSON 对象；必填字段、默认值和限制以 API 契约为准
- Output: 原始 JSON 响应；摘要必须可追溯，并保留存在的 `requestId`、`costCredit` 和 `warnings`
- Limitations: 不接受动态端点；不静默截断或补造数据；不绕过上游额度、参数、市场或分页限制；关键词不支持中文
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
