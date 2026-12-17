# Wenmai DAMAI damai_product_sales_trend API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/product-sales-trend`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`damai_product_sales_trend`
- **脚本入口**：`modules/product-sales-trend/scripts/product_sales_trend.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `20`。大麦响应里的 `available_points` 是上游额度，不是稳卖积分。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `sku_id` | string | 是 | 商品 ID。 |
| `market_code` | string | 否 | 大写市场编码，默认 MLM。MLM=墨西哥，MLB=巴西，MLA=阿根廷，MLC=智利，MCO=哥伦比亚。 |
| `days` | integer | 否 | 查询天数，默认 730，范围 1 到 731。 |

## 请求示例

```json
{
  "market_code": "MLM",
  "sku_id": "MLM2382207885",
  "days": 30
}
```

```bash
python3 modules/product-sales-trend/scripts/product_sales_trend.py '{"market_code": "MLM", "sku_id": "MLM2382207885", "days": 30}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `market_code` | string | 市场编码。 |
| `product_code` | string | 商品 ID。 |
| `range_start_date` | string | 实际查询开始日期。 |
| `range_end_date` | string | 实际查询结束日期。 |
| `requested_day_count` | integer | 请求查询天数。 |
| `covered_day_count` | integer | 实际覆盖天数。 |
| `data_available` | boolean | 是否有销量数据。 |
| `data_coverage` | object | 数据覆盖情况。 |
| `data_coverage.requested_day_count` | integer | 覆盖统计请求天数。 |
| `data_coverage.covered_day_count` | integer | 覆盖统计实际天数。 |
| `data_coverage.full_coverage` | boolean | 是否完整覆盖请求区间。 |
| `data_coverage.coverage_start_date` | string | 覆盖开始日期。 |
| `data_coverage.coverage_end_date` | string | 覆盖结束日期。 |
| `aggregation_period` | object | 聚合方式。 |
| `aggregation_period.month_mode` | string | 月聚合模式。 |
| `aggregation_period.week_mode` | string | 周聚合模式。 |
| `aggregation_period.timezone_mode` | string | 日期时区模式。 |
| `monthly_order_series` | array | 月销量序列。 |
| `monthly_order_series[].month` | string | 月份，格式 YYYY-MM。 |
| `monthly_order_series[].orders` | number | 该月销量。 |
| `weekly_order_series` | array | 周销量序列。 |
| `weekly_order_series[].week` | string | ISO 周，例如 2026-W42。 |
| `weekly_order_series[].orders` | number | 该周销量。 |
| `notices` | array | 数据覆盖提示。 |
| `input_method` | string | 数据输入方式。 |

## 使用要点

- sku_id 是商品 ID。每次成功调用扣 20 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/product-sales-trend" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"market_code": "MLM", "sku_id": "MLM2382207885", "days": 30}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-11）。
