# 关联商品：asin_related_list

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `asin_related_list`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询 ASIN 站内关联流量：组合购买、看了又看、相似对比、关联广告等。仅支持近30天数据，不支持历史月份。结果是 Amazon 行为关联，不代表语义相似；FBT（组合购买）基于共同购买行为，经常包含跨类目、与目标商品看似无关的商品，这是该数据类型的正常特征，不代表数据质量问题，也不代表语义相似。relations 可选，不传时查询全部关联类型。
