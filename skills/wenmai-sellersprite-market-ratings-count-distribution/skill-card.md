# 卖家精灵（SellerSprite） market_ratings_count_distribution（旧版）

> 本 Skill 使用卖家精灵（SellerSprite）旧版接口，将于 **2026 年 12 月 8 日下线**。建议迁移至新版 `wenmai-sellersprite`（V2），根据查询任务选择对应模块。

卖家精灵（SellerSprite） Amazon（亚马逊） 用于分析指定 Amazon 市场类目节点下的商品评分数区间分布与新品进入难度接口，通过固定 Wenmai standard API `market_ratings_count_distribution` 返回可追溯的原始网关数据。

固定调用 Wenmai 卖家精灵（SellerSprite） standard API `market_ratings_count_distribution`，不接受动态端点或其他操作。

- Provider: 卖家精灵（SellerSprite）
- Platform: Amazon（亚马逊）
- Operation: `market_ratings_count_distribution`
- Endpoint: `POST /wmapi/v1/sellersprite/market-ratings-count-distribution`
- Script: `scripts/market_ratings_count_distribution.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Inputs: JSON 对象；必填字段、包装层、默认值和限制以 API 契约为准
- Output: 原始 JSON 响应；摘要必须可追溯并映射到响应字段，同时保留存在的 `requestId` 和 `warnings`
- Limitations: 不接受动态端点；不静默截断或补造数据；不绕过上游额度、参数、市场或分页限制
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
