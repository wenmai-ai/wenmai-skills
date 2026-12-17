# GeekBI Temu 商品前台原始详情

GeekBI Temu Temu 商品前台原始详情接口，固定调用 Wenmai standard API `geekbi_temu_goods_raw_detail`，不接受动态端点或其他操作。

- Provider: GeekBI
- Platform: Temu
- Operation: `geekbi_temu_goods_raw_detail`
- Endpoint: `POST /wmapi/v1/geekbi/temu-goods-raw-detail`
- Parent: `$wenmai-geekbi-temu`
- Script: `modules/goods-raw-detail/scripts/goods_raw_detail.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Inputs: JSON 对象；必填字段、默认值和限制以 API 契约为准
- Output: 原始 JSON 响应；摘要必须可追溯，并保留存在的 `requestId`、`costCredit` 和 `warnings`
- Limitations: 不接受动态端点；不静默截断或补造数据；不绕过上游额度、参数、站点或分页限制
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
