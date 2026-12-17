# Wenmai DAMAI damai_search_products API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/search-products`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`damai_search_products`
- **脚本入口**：`modules/search-products/scripts/search_products.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `20`。大麦响应里的 `available_points` 是上游额度，不是稳卖积分。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `market_code` | string | 否 | 大写市场编码，默认 MLM。MLM=墨西哥，MLB=巴西，MLA=阿根廷，MLC=智利，MCO=哥伦比亚。 |
| `keyword` | string | 否 | 商品关键词。仅支持所选市场当地语言：MLB 使用葡萄牙语，其余站点使用西班牙语，不支持中文。 |
| `category_id` | string | 否 | 类目 ID。可先通过类目搜索获取。 |
| `sku_id` | string | 否 | 商品 ID，用于精确查询单个商品，例如 MLM178237632。 |
| `shop_query` | string | 否 | 店铺名或卖家名关键词。 |
| `shop_id` | string | 否 | 店铺或卖家 ID，用于精确筛选该店铺商品。 |
| `product_url` | string | 否 | 商品链接，用于按链接定位商品。 |
| `sales_30d_min` | integer | 否 | 近 30 天销量下限。 |
| `sales_30d_max` | integer | 否 | 近 30 天销量上限。 |
| `price_min` | number | 否 | 价格下限。 |
| `price_max` | number | 否 | 价格上限。 |
| `historical_total_sales_min` | integer | 否 | 历史累计销量下限。 |
| `historical_total_sales_max` | integer | 否 | 历史累计销量上限。 |
| `rating_min` | number | 否 | 评分下限。 |
| `rating_max` | number | 否 | 评分上限。 |
| `review_count_min` | integer | 否 | 评论数下限。 |
| `review_count_max` | integer | 否 | 评论数上限。 |
| `listing_date_min` | string | 否 | 最早上架日期，格式 YYYYMMDD 或 YYYY-MM-DD。 |
| `listing_date_max` | string | 否 | 最晚上架日期，格式 YYYYMMDD 或 YYYY-MM-DD。 |
| `stock_type` | string | 否 | 库存或履约类型：nor、ci、ful、USA。不传表示不限。 |
| `shop_type` | string | 否 | 卖家类型：cross_border（跨境）或 local（本土）。 |
| `product_status` | string | 否 | 商品状态：active（在售）或 paused（暂停销售），也可传上游原始状态数值。 |
| `sort_by` | string | 否 | 排序字段，默认 sales_30d。可选 sales_30d、historical_total_sales、price、listing_date、rating、review_count、title。 |
| `sort_order` | string | 否 | 排序方向：asc 或 desc，默认 desc。 |
| `page` | integer | 否 | 页码，从 1 开始，默认 1。 |
| `limit` | integer | 否 | 每页数量，默认 100，最大 100。 |

## 请求示例

```json
{
  "market_code": "MLM",
  "category_id": "MLM190880",
  "page": 1,
  "limit": 1
}
```

```bash
python3 modules/search-products/scripts/search_products.py '{"market_code": "MLM", "category_id": "MLM190880", "page": 1, "limit": 1}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `request_overview` | object | 请求摘要。 |
| `request_overview.market` | string | 实际查询市场。 |
| `request_overview.search_text` | string | 实际使用的商品关键词。未使用时为空。 |
| `request_overview.taxonomy_code` | string | 实际使用的类目 ID。未使用时为空。 |
| `request_overview.product_code` | string | 实际使用的商品 ID。未使用时为空。 |
| `request_overview.merchant_code` | string | 实际使用的店铺 ID。未使用时为空。 |
| `request_overview.merchant_search` | string | 实际使用的店铺关键词。未使用时为空。 |
| `request_overview.detail_link` | string | 实际解析的商品链接。未使用时为空。 |
| `request_overview.page_number` | integer | 实际页码。 |
| `request_overview.page_size` | integer | 实际每页数量。 |
| `request_overview.ordering` | string | 实际排序，例如 sales_30d_desc。 |
| `request_overview.filters` | object | 实际生效的筛选条件。未传的条件为空。 |
| `record_count` | integer | 本次返回商品数。 |
| `matched_count` | integer | 命中商品总数。 |
| `records` | array | 商品列表。 |
| `records[].product_code` | string | 商品 ID。 |
| `records[].product_name` | string | 商品名称。 |
| `records[].detail_link` | string | 商品详情链接。 |
| `records[].picture_link` | string | 商品图片链接。 |
| `records[].selling_price` | number | 售价。 |
| `records[].currency_code` | string | 币种。 |
| `records[].orders_last_7_days` | integer | 近 7 天销量。 |
| `records[].orders_last_30_days` | integer | 近 30 天销量。 |
| `records[].orders_last_60_days` | integer | 近 60 天销量。无数据时为空。 |
| `records[].orders_last_90_days` | integer | 近 90 天销量。 |
| `records[].lifetime_orders` | integer | 历史累计销量。 |
| `records[].revenue_last_30_days` | number | 近 30 天销售额。 |
| `records[].feedback_score` | number | 商品评分。 |
| `records[].feedback_count` | integer | 评论数。 |
| `records[].brand_label` | string | 品牌。 |
| `records[].merchant_code` | string | 店铺 ID。 |
| `records[].merchant_name` | string | 店铺名称。 |
| `records[].taxonomy_name` | string | 类目名称。 |
| `records[].taxonomy_trail` | array | 类目路径。 |
| `records[].first_listed_on` | string | 首次上架日期。 |
| `records[].fulfillment_type` | string | 履约类型。 |
| `records[].full_type` | string | 上游附加履约字段。无数据时为空。 |
| `records[].available_inventory` | integer | 可用库存。 |
| `records[].parcel_length_cm` | number | 包装长度，单位厘米。 |
| `records[].parcel_width_cm` | number | 包装宽度，单位厘米。 |
| `records[].parcel_height_cm` | number | 包装高度，单位厘米。 |
| `records[].dimensional_weight_kg` | number | 体积重。 |
| `records[].parcel_volume_cm3` | number | 包装体积，单位立方厘米。 |
| `records[].parcel_weight_kg` | number | 包装重量。 |
| `features` | object | 商品属性聚合。 |
| `features.record_count` | integer | 属性记录数。 |
| `features.matched_count` | integer | 属性匹配总数。 |
| `features.sample_product_count` | integer | 参与属性统计的商品样本数。 |
| `features.records` | array | 属性列表。 |
| `features.records[].feature_code` | string | 属性编码。 |
| `features.records[].feature_name` | string | 属性名称。 |
| `features.records[].feature_name_localized` | string | 本地化属性名称。无数据时为空。 |
| `features.records[].covered_product_count` | integer | 包含该属性的商品数。 |
| `features.records[].distinct_value_count` | integer | 不同属性值数量。 |
| `features.records[].popular_values` | array | 常见属性值。 |
| `features.records[].popular_values[].feature_value` | string | 属性值。 |
| `features.records[].popular_values[].covered_product_count` | integer | 使用该属性值的商品数。 |
| `features.records[].example_product_codes` | array | 示例商品 ID。 |
| `notices` | array | 提示信息。 |

## 使用要点

- 商品关键词只支持所选市场当地语言，不支持中文。至少提供关键词、类目、商品 ID、店铺或商品链接之一更易命中。每次成功调用扣 20 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/search-products" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"market_code": "MLM", "category_id": "MLM190880", "page": 1, "limit": 1}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-11）。
