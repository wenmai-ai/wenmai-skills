# Wenmai DAMAI damai_industry_overview API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/industry-overview`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`damai_industry_overview`
- **脚本入口**：`modules/industry-overview/scripts/industry_overview.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `20`。大麦响应里的 `available_points` 是上游额度，不是稳卖积分。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `category_id` | string | 是 | 类目 ID。可先通过类目搜索获取。 |
| `market_code` | string | 否 | 大写市场编码，默认 MLM。MLM=墨西哥，MLB=巴西，MLA=阿根廷，MLC=智利，MCO=哥伦比亚。 |

## 请求示例

```json
{
  "market_code": "MLM",
  "category_id": "MLM190880"
}
```

```bash
python3 modules/industry-overview/scripts/industry_overview.py '{"market_code": "MLM", "category_id": "MLM190880"}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `market_code` | string | 市场编码。 |
| `taxonomy_code` | string | 类目 ID。 |
| `data_available` | boolean | 是否查询到行业数据。 |
| `industry_summary` | object | 行业汇总。无数据时为空。 |
| `industry_summary.monthly_order_trend` | array | 月销量趋势。 |
| `industry_summary.monthly_order_trend[].month` | string | 月份，格式 YYYYMM。 |
| `industry_summary.monthly_order_trend[].orders` | number | 该月销量。 |
| `industry_summary.monthly_average_price_trend` | array | 月均价趋势。 |
| `industry_summary.monthly_average_price_trend[].month` | string | 月份，格式 YYYYMM。 |
| `industry_summary.monthly_average_price_trend[].average_selling_price` | number | 月均成交价。 |
| `industry_summary.monthly_revenue_trend` | array | 月交易额趋势。 |
| `industry_summary.monthly_revenue_trend[].month` | string | 月份，格式 YYYYMM。 |
| `industry_summary.monthly_revenue_trend[].revenue` | number | 月交易额。 |
| `industry_summary.total_listing_count` | integer | 商品总数。 |
| `industry_summary.active_listing_count` | integer | 活跃商品数。 |
| `industry_summary.average_daily_orders_last_30_days` | number | 近 30 天平均日销量。 |
| `industry_summary.monthly_order_growth_rate` | number | 月销量环比增长率。 |
| `industry_summary.average_selling_price` | number | 平均成交价格。 |
| `industry_summary.revenue_last_30_days` | number | 近 30 天交易额。 |

## 使用要点

- category_id 可先通过类目搜索获取。每次成功调用扣 20 稳卖积分。
- 市场编码只允许 `MLM`, `MLB`, `MLA`, `MLC`, `MCO`。
- 顶层直接传业务字段，不要增加 `request` 包装层。
- 返回 `warnings` 时，在结果摘要中明确保留截断、部分失败或完整性警告。

## 错误处理

| 场景 | 处理建议 |
|---|---|
| 缺少 API Key | 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要在文件、日志或对话中写入密钥。 |
| 余额或额度不足 | 前往 https://agent.wenmai-ai.com/app/account 充值。 |
| 参数错误 | 检查必填字段、市场编码、分页范围和当地语言关键词。 |
| HTTP 或网关错误 | 保留状态码、`requestId` 和脱敏后的错误消息用于排查。 |

## curl 示例

```bash
curl -sS -X POST \
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/industry-overview" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"market_code": "MLM", "category_id": "MLM190880"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-11）。
