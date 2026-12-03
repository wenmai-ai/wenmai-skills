# 广告转化分析：keyword_conversion_analysis

构造请求或解释结果前，先阅读本模块的 [`references/api.md`](references/api.md)：参数表、必填和约束、请求示例、响应字段及错误处理均在该文档中。从 Skill 根目录使用共用 `scripts/query.py` 调用 `keyword_conversion_analysis`；`--describe` 和 `--describe-full` 仅用于辅助核对随包原始 schema，不需要为常规调用先运行一次。

分析关键词的 PPC 点击、转化、ACOS、CPA、竞价等广告口径指标。searches 为所选时间窗（WEEK/90D）的估算值，与 keyword_trend 的月度口径不同源不同窗，绝对值不可比；可靠的是转化率/CPA/竞价类指标。
