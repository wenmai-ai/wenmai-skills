# Wenmai Sorftime `tiktok_category_report` API 参考

类目数据报告。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/tiktok-category-report`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`tiktok_category_report`
- **脚本入口**：`scripts/tiktok_category_report.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `node_id` | String | 是 | 类目 node_id，可通过 `tiktok_category_name_search` 或 `tiktok_category_search_from_name` 获取。 |
| `site` | String；允许值："US"、"MY"、"PH"、"VN"、"TH"、"ID"、"GB"、"JP" | 是 | TikTok 站点。 实际调用必须明确指定。 |

## 请求示例

```json
{
  "node_id": "1055398",
  "site": "US"
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `data.is_sub_category` | Boolean | 是否为叶子类目。 |
| `data.products[]` | Array | 类目下 Best Seller 商品列表。 |
| `data.products[].author_count` | Integer | 关联带货达人数（仅 US 站点）。 |
| `data.products[].brand_name` | String | 品牌名称。 |
| `data.products[].category` | Object | 一级类目对象。 |
| `data.products[].cumulative_sale_count` | Integer | 累计销量。 |
| `data.products[].exposure_time` | String | 首次曝光日期（yyyy-MM-dd）。 |
| `data.products[].is_free_shipping` | Boolean | 是否包邮。 |
| `data.products[].location` | String | 发货地。 |
| `data.products[].monthly_sale_amount` | Number | 月销售额（本地货币）。 |
| `data.products[].monthly_sale_count` | Integer | 月销量。 |
| `data.products[].photo` | String | 商品主图 URL。 |
| `data.products[].price` | Number | 商品售价（本地货币）。 |
| `data.products[].product_id` | String | 商品 ID。 |
| `data.products[].product_name` | String | 商品标题。 |
| `data.products[].review_count` | Integer | 总评论数。 |
| `data.products[].seller_id` | String | 卖家 ID。 |
| `data.products[].shipping_fee` | Number | 运费（本地货币）。 |
| `data.products[].shop_type` | String | 店铺类型。 |
| `data.products[].star` | Number | 星级（满分 5）。 |
| `data.products[].store_name` | String | 店铺名称。 |
| `data.products[].sub_category[]` | Array | 叶子类目数组。 |
| `data.products[].video_count` | Integer | 带货视频数（仅 US 站点）。 |
| `data.products[].weekly_sale_amount` | Number | 周销售额（本地货币）。 |
| `data.products[].weekly_sale_count` | Integer | 近 7 天销量。 |


## 使用要点

- 变更说明（2026-10-28）：上游 `tiktok_category_report` 已移除，现经 `tiktok_category_request` 实现；响应由"类目统计汇总+Top50"改为"is_sub_category + Best Seller 商品列表"结构，原类目统计字段（avg_price、monthly_sale_count_mom、top10_* 占比等）不再返回。

- 必填字段：`node_id`, `site`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/tiktok-category-report" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"node_id":"1055398","site":"US"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-07-27）。
