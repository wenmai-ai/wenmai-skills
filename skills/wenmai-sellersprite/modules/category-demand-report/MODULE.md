# 选品指南针报告：category_demand_report

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `category_demand_report`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

查询类目商品需求趋势（数据来源亚马逊后台选品指南针）：商品总数、搜索量/点击趋势、最热门关键词、浏览量/销量趋势、退货率/搜索购买比。商品总数为官方全类目口径，与三方样本统计（category_stats_list）数值不同；数据更新可能滞后数月。热词搜索量为亚马逊官方口径、随 days 窗口变化，与三方月度估算（keyword_trend / keyword_asin_list）不可比。只在需要亚马逊后台选品指南针口径时使用，例如官方商品总数、退货率、搜索购买比。三方样本筛选用 category_stats_list，三方报告明细用 category_report_detail。
