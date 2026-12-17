# 亚马逊专利风险检查（WENMAI_PATENT）

传入 Amazon Listing 标题和五点卖点（1～5 条），由 AI 识别核心品类、功能与使用场景并检索专利库，返回专利侵权风险等级（`none` / `low` / `medium` / `high`）、风险提示文案及疑似关联品牌（最多 3 个），用于上架前快速初筛。

特点：同步检查、正常耗时 10～20 秒；每次成功调用扣 50 稳卖积分，任何报错均回滚不扣费；结果为初筛参考，不构成法律结论。

固定调用 Wenmai 专利风险检查 standard API 的单一端点，不接受动态端点或其他操作。

- Provider: `WENMAI_PATENT`
- Platform: Amazon（亚马逊）
- Operation: `patent_inspect`
- Endpoint: `POST /wmapi/v1/patent/inspect`
- Script: `scripts/inspect_patent.py`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Inputs: JSON 对象，包含必填字段 `title`（1～500 字符）和 `bullet_points`（1～5 条字符串，至少 1 条非空）
- Output: 原始 JSON 响应；摘要需保留 `core_product_name`、`has_risk`、`risk_level`、`brands`、`risk_message`、`requestId`、`costCredit`
- Limitations: 正常耗时 10～20 秒（超时需 > 30 秒）；每次成功扣 50 稳卖积分（相同内容短时间重复提交命中上游缓存仍计费）；仅提供风险等级初筛，不含专利号明细，不构成无侵权法律担保
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
