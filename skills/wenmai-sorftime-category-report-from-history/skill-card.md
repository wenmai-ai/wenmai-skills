# Sorftime Amazon（亚马逊） category_report_from_history

Sorftime Amazon（亚马逊） 类目历史市场报告接口，通过固定 Wenmai standard API `category_report_from_history` 返回可追溯的原始网关数据。

固定调用 Wenmai Sorftime standard API `category_report_from_history`，不接受动态端点或其他操作。

## 接口说明

- **当前状态**：consolidated。上游已将 category_report_from_history 合并进 category_report；网关将本端点透明转发到 category_report 并映射参数 start_date→query_start、end_date→query_date。
- **补充说明**：无需改用其他端点；如需当前快照可用 `/wmapi/v1/sorftime/category-report`（category_report），月度历史商品快照可用 `/wmapi/v1/sorftime/product-search-from-history`（product_search_from_history）。

- Provider: Sorftime
- Platform: Amazon（亚马逊）
- Operation: `category_report_from_history`
- Endpoint: `POST /wmapi/v1/sorftime/category-report-from-history`
- Script: `scripts/category_report_from_history.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Inputs: JSON 对象；必填字段、包装层、默认值和限制以 API 契约为准
- Output: 原始 JSON 响应；摘要必须可追溯并映射到响应字段，同时保留存在的 `requestId` 和 `warnings`
- Limitations: 不接受动态端点；不静默截断或补造数据；不绕过上游额度、参数、市场或分页限制
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
