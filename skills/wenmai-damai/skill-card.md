# 大麦数据（Damai）Mercado Libre 套件

一个顶层 Skill 索引 7 个美客多数据接口：配额、类目、商品、行业、销量、评论、图搜。

- Provider: 大麦数据（Damai）
- Platform: Mercado Libre（美客多）
- Runtime: 顶层 `$wenmai-damai`，子 Skill 在 `modules/`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Billing: 类目搜索和配额查询 0 积分；其余每次成功 20 积分
- Limitations: 不作为 7 个独立顶层 Skill 安装；关键词不支持中文；不默认打全量付费接口
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
