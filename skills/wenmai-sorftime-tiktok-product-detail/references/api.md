# Wenmai Sorftime `tiktok_product_detail` API 参考

产品详情。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/tiktok-product-detail`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`tiktok_product_detail`
- **脚本入口**：`scripts/tiktok_product_detail.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `product_id` | String | 是 | 商品 ID。 |
| `site` | String；允许值："US"、"MY"、"PH"、"VN"、"TH"、"ID"、"GB"、"JP" | 是 | TikTok 站点。 实际调用必须明确指定。 |

## 请求示例

```json
{
  "product_id": "1732349647191642367",
  "site": "US"
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `data.author_count` | Integer | 关联带货达人数（仅 US 站点）。 |
| `data.brand_name` | String | 品牌名称（缺失时为空字符串）。 |
| `data.category` | Object | 商品所属一级类目对象。 |
| `data.category.name` | String | 一级类目名称。 |
| `data.category.node_id` | String | 一级类目 NodeId。 |
| `data.cumulative_sale_count` | Integer | 上架以来累计销量。 |
| `data.exposure_time` | String | 商品首次曝光日期（yyyy-MM-dd）。 |
| `data.is_free_shipping` | Boolean | 是否包邮。 |
| `data.location` | String | 发货地（缺失时为空字符串）。 |
| `data.monthly_sale_amount` | Number | 月销售额（本地货币）。 |
| `data.monthly_sale_count` | Integer | 月销量。 |
| `data.photo` | String | 商品主图 URL。 |
| `data.price` | Number | 商品售价（本地货币）。 |
| `data.product_id` | String | 商品 ID。 |
| `data.product_name` | String | 商品标题。 |
| `data.review_count` | Integer | 总评论数。 |
| `data.seller_id` | String | 卖家 ID。 |
| `data.shipping_fee` | Number | 运费（本地货币；包邮时为 0）。 |
| `data.shop_type` | String | 店铺类型（如 普通商家 / 金牌卖家）。 |
| `data.star` | Number | 星级（满分 5；无评论时为 0）。 |
| `data.store_name` | String | 店铺名称。 |
| `data.sub_category[]` | Array | 叶子类目对象数组。 |
| `data.sub_category[].name` | String | 叶子类目名称。 |
| `data.sub_category[].node_id` | String | 叶子类目 NodeId。 |
| `data.video_count` | Integer | 带货视频数（仅 US 站点）。 |
| `data.weekly_sale_amount` | Number | 周销售额（本地货币）。 |
| `data.weekly_sale_count` | Integer | 近 7 天销量。 |


## 使用要点

- 变更说明（2026-10-28）：上游 `tiktok_product_detail` 已合并为 `tiktok_product_request`；原 `price_trend`、`sale_count_trend`、`category`（字符串）等字段不再返回，响应改为店铺/类目/销量明细结构（下表为实测真实字段）。

- 必填字段：`product_id`, `site`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/tiktok-product-detail" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id":"1732349647191642367","site":"US"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-07-27）。
