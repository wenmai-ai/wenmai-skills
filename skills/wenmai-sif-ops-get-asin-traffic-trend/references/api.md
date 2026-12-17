# Wenmai SIF `ops_get_asin_traffic_trend` API 参考

功能：查看 ASIN 的流量趋势时间序列，按周期返回总流量分数及自然/广告渠道拆解。。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sif/ops-get-asin-traffic-trend`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`ops_get_asin_traffic_trend`
- **脚本入口**：`scripts/ops_get_asin_traffic_trend.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `asin` | string | 是 | ASIN，例如 B01NBNDC1T。 |
| `country` | string | 否 | 站点代码（country字段），如 US(美国) / UK(英国) / DE(德国) / CA(加拿大) / JP(日本) / FR(法国) / ES(西班牙) / IT(意大利) / MX(墨西哥) / AU(澳大利亚) / AE(阿联酋) / BR(巴西) / SA(沙特阿拉伯)（默认 US）。 |
| `beginDate` | string | 否 | 起始日期，格式 yyyy-MM-dd；按日粒度取数时与 lastDays 二选一，两者都不传会报参数错误 |
| `dateAlignment` | boolean | 否 | 是否对齐开始时间。 |
| `fetchKeepa` | boolean | 否 | 是否返回 Keepa 相关信息。 |
| `fetchScore` | boolean | 否 | 是否返回得分相关信息。 |
| `granularity` | string；可选值：“day”、“week”、“month” | 否 | 时间粒度；枚举含义：day=按日汇总，week=按周汇总，month=按月汇总。 |
| `lastDays` | integer | 否 | 最近天数窗口，>=0；默认 granularity=day 时必填，与 beginDate 二选一 |
| `lastMonths` | integer | 否 | 最近月数窗口，可选 1/2/3/6/12/24，默认 3；官方列出的候选值说明：1=回溯 1 个月，2=回溯 2 个月，3=回溯 3 个月，6=回溯 6 个月，12=回溯 12 个月，24=回溯 24 个月。 |
| `listingSearch` | boolean | 否 | 是否使用 listingSearch 口径。 |

## 请求示例

```json
{
  "asin": "B08GHW4TBS",
  "country": "US",
  "lastDays": 30
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `dates[]` | array | 时间点列表 |
| `scores[]` | array | 各时间点总流量分数 |
| `channelBreakdown[]` | array | 各时间点渠道拆解 |
| `natural` | string | 自然流量分数 |
| `ad` | string | 广告流量分数 |
| `sp` | string | SP 常规广告分数 |
| `recSp` | string | SP 推荐广告分数 |
| `sb` | string | SB 广告分数 |
| `sbv` | string | SBV 广告分数 |

## 使用要点

- 必填字段：`asin`。
- 保留源文档字段名、类型和层级；数组字段以 `[]` 标识。
- 结果摘要必须保留到原始响应字段的映射，不推断缺失值。

## 错误处理

| 场景 | 处理建议 |
|---|---|
| 缺少 API Key | 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要在文件、日志或对话中写入密钥。 |
| 余额或额度不足 | 前往 https://agent.wenmai-ai.com/ 充值。 |
| 参数错误 | 按请求表检查必填字段、字段类型、站点、日期和分页范围。 |
| HTTP、网络或超时错误 | 保留状态码和脱敏错误摘要，检查网关地址、网络和超时配置。 |
| 响应不是 JSON | 停止解析并报告响应格式错误，不把异常正文当作业务数据。 |

## curl 示例

```bash
curl -sS -X POST \
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sif/ops-get-asin-traffic-trend" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin":"B08GHW4TBS"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-08-05）。
