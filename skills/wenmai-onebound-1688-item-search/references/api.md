# Wenmai Onebound 1688 商品搜索 API 参考

## 调用规范

- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/onebound/1688-item-search`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`onebound_1688_item_search`
- **凭据与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `q` | string | 是 | 搜索关键词。 |
| `start_price` | number\|string | 否 | 最低价格。 |
| `end_price` | number\|string | 否 | 最高价格。 |
| `page` | integer | 否 | 页码，从 1 开始。 |
| `cat` | string | 否 | 1688 类目 ID。 |
| `discount_only` | string | 否 | 仅返回优惠商品的筛选值。 |
| `sort` | string | 否 | 排序；可选值：`bid`、`_bid`、`_sale`、`_credit`。 |
| `page_size` | integer | 否 | 每页商品数，默认 40。 |
| `seller_info` | string | 否 | 是否返回卖家信息；可选值：`yes`、`no`。 |
| `nick` | string | 否 | 卖家昵称。 |
| `ppath` | string | 否 | 商品属性路径。 |
| `imgid` | string | 否 | 以图搜货图片 ID。 |
| `filter` | string | 否 | 组合过滤表达式，支持 filtId、activityType、city、quantityBegin。 |
| `cache` | string | 否 | 是否使用缓存；可选值：`yes`、`no`。 |
| `result_type` | string | 否 | 返回格式；可选值：`json`、`jsonu`。 |
| `lang` | string | 否 | 返回语言；可选值：`cn`、`en`、`ru`。 |

## 请求示例

```json
{"q":"女装","cat":"0","page":1,"start_price":0,"end_price":0,"page_size":40,"seller_info":"no"}
```

## 响应结构

网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`；下表字段均相对于 `data`。

| 字段 | 类型 | 说明 |
|---|---|---|
| `items` | object | 搜索结果。 |
| `items.page` | integer | 页码。 |
| `items.real_total_results` | integer | 平台商品数。 |
| `items.total_results` | integer | 接口商品数。 |
| `items.page_size` | integer | 返回数量。 |
| `items.pagecount` | integer | 总页数。 |
| `items.data_from` | string | 数据来源。 |
| `items.item[]` | array | 商品列表。 |
| `items.item[].title` | string | 商品标题。 |
| `items.item[].pic_url` | string | 商品图片。 |
| `items.item[].price` | number | 价格。 |
| `items.item[].sales` | integer | 销量。 |
| `items.item[].num_iid` | integer | 1688 商品（offer）ID，可直接作为 `1688-item-get` / `1688-item-review` 的 `num_iid` 参数。 |
| `items.item[].tag_percent` | string | 标签占比。 |
| `items.item[].area` | string | 卖家区域。 |
| `items.item[].detail_url` | string | 商品链接。 |

## 使用要点

- `bid` 为总价升序，`_bid` 为总价降序，`_sale` 为销量降序，`_credit` 为信用降序。
- 价格字段允许 number 或 string；脚本原样传递。
- `filter` 是上游组合表达式，不自行拼造未定义条件。

## 错误处理

调用前先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。使用指南：https://skill.wenmai-ai.com/wenmaiskills/use_guide.html；额度不足时前往 https://agent.wenmai-ai.com/ 充值。

## curl 示例

```bash
curl -sS -X POST "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/onebound/1688-item-search" -H "secret-key: $WENMAI_API_KEY" -H "Content-Type: application/json" -d '{"q":"女装","cat":"0","page":1,"start_price":0,"end_price":0,"page_size":40,"seller_info":"no"}'
```

---
来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-08-18）。
