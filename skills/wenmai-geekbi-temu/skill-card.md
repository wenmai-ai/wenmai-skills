# GeekBI Temu 选品套件

一个顶层 Skill 索引 10 个 Temu 数据接口：站点、类目、商品、详情、关键词、店铺、评论、原始详情、图搜。

- Provider: GeekBI
- Platform: Temu
- Runtime: 顶层 `$wenmai-geekbi-temu`，子 Skill 在 `modules/`
- Authentication: `WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）作为 `secret-key`
- Billing: 类目列表和站点列表 1 积分；搜索/详情 19 积分；原始详情和图搜 91 积分
- Limitations: 不作为 10 个独立顶层 Skill 安装；按用户需求只调用所需接口
- API contract: [`references/api.md`](references/api.md)
- 使用指南: https://skill.wenmai-ai.com/wenmaiskills/use_guide.html
- API key / 充值: https://agent.wenmai-ai.com/
