# Wenmai Sorftime `temu_product_search_from_name` API 参考

按名称搜产品。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/temu-product-search-from-name`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`temu_product_search_from_name`
- **脚本入口**：`scripts/temu_product_search_from_name.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | String | 是 | 要搜索的商品名称。 |
| `site` | String；允许值："US"、"EU" | 是 | Temu 站点，支持：701:US、705:EU。 实际调用必须明确指定。 |
| `page` | Integer | 否 | 查询结果的页码。默认第 1 页。 |

## 请求示例

```json
{
  "name": "wireless earbuds",
  "site": "US"
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `data[].product_id` | string | Temu 商品 ID。 |
| `data[].product_name` | string | 商品标题。 |
| `data[].photo` | string | 商品主图 URL。 |
| `data[].store_name` | string | 店铺名称，可能是店铺展示名称或数字 ShopId。 |
| `data[].brand_name` | string | Temu 商品页面展示的品牌；商品未提供品牌时可能为空。 |
| `data[].cumulative_sale_count` | integer | 商品累计销量。 |
| `data[].monthly_sale_count` | integer | 商品月销量。 |
| `data[].monthly_sale_amount` | number | 商品月销售额。 |
| `data[].monthly_sale_count_growth` | number | 商品月销量的环比增长率。 |
| `data[].price` | number | 商品售价。 |
| `data[].managed_type` | string | 经营模式，例如半托管或全托管。 |
| `data[].review_count` | integer | 商品评论数。 |
| `data[].star` | number | 商品星级。 |
| `data[].sale_time` | string | 商品上架日期，格式为 yyyy-MM-dd。 |
| `data[].department` | object | 商品所属的一级类目信息。 |
| `data[].department.name` | string | 一级类目名称。 |
| `data[].department.node_id` | string | 一级类目节点 ID。 |
| `data[].bsr_category[]` | array | 商品参与排名的畅销榜类目数组。 |
| `data[].bsr_category[].name` | string | 畅销榜类目名称。 |
| `data[].bsr_category[].node_id` | string | 畅销榜类目节点 ID。 |

## 使用要点

- 必填字段：`name`, `site`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/temu-product-search-from-name" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"wireless earbuds","site":"US"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-07-27）。
