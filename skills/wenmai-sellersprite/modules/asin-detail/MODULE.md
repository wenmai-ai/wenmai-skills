# 商品详情：asin_detail

只查名称、目前价格和评分时，`includeFields` 使用 `["title","price","currency","rating","recordUpdatedAt"]`，并说明记录日期。`resultStatus` 只属于响应，不能加入 `includeFields`；请求字段只从请求表的枚举选择，不能从响应表反推。未要求优惠时不追加 coupon 或其他指标。

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `asin_detail`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

按 1～20 个 ASIN 批量查询商品基础详情，包括标题、品牌、价格、评分、销量、BSR、变体等信息。未请求的 optional 字段不会返回。
