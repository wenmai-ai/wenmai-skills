# Wenmai Onebound 1688 商品评论 API 参考

## 调用规范

- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/onebound/1688-item-review`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`onebound_1688_item_review`
- **凭据与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `num_iid` | string | 是 | 1688 商品（offer）ID，非 SKU ID；取商品链接 `detail.1688.com/offer/` 之后或 `offerId=` 之后的纯数字串，不得使用 `hotSaleSkuId`、`skuId` 等参数值。 |
| `user_id` | string | 是 | 卖家用户 ID。 |
| `nick` | string | 是 | 卖家昵称。 |
| `page` | integer | 否 | 页码，从 1 开始。 |
| `cache` | string | 否 | 是否使用缓存；可选值：`yes`、`no`。 |
| `result_type` | string | 否 | 返回格式；可选值：`json`、`jsonu`。 |
| `lang` | string | 否 | 返回语言；可选值：`cn`、`en`、`ru`。 |

## 请求示例

```json
{"num_iid":"612398037607","user_id":"3838217801","nick":"浙江祥珑科技","page":1}
```

## 响应结构

网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`；下表字段均相对于 `data`。

| 字段 | 类型 | 说明 |
|---|---|---|
| `items` | object | 商品评论数据。 |
| `items.num_iid` | string | 商品 ID。 |
| `items.total_results` | string | 货品评分。 |
| `items.detail_url` | string | 评论链接。 |
| `items.item[]` | array | 评论记录。 |
| `items.item[].content` | string | 评论内容。 |
| `items.item[].explanation` | string\|object\|null | 卖家解释或回复。 |
| `items.item[].gmtExplanation` | string\|null | 回复时间。 |
| `items.item[].gmtPublished` | string | 评论时间。 |
| `items.item[].isSystemRemark` | boolean\|integer\|null | 是否系统评价。 |
| `items.item[].isTaobaoMember` | boolean\|integer\|null | 是否淘宝会员。 |
| `items.item[].levelImg` | string | 评论图片。 |
| `items.item[].quantity` | number | 购买数量。 |
| `items.item[].raterUserNick` | string | 旺旺名。 |
| `items.item[].specInfo` | string | 商品规格。 |
| `items.item[].starLevel` | string | 评分等级。 |
| `items.item[].unit` | string | 单位。 |

## 使用要点

- 商品 ID、卖家用户 ID 和卖家昵称三者均必填。
- 联合类型和空值按原始响应保留，不强制归一化。

## 错误处理

调用前先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。使用指南：https://skill.wenmai-ai.com/wenmaiskills/use_guide.html；额度不足时前往 https://agent.wenmai-ai.com/ 充值。

## curl 示例

```bash
curl -sS -X POST "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/onebound/1688-item-review" -H "secret-key: $WENMAI_API_KEY" -H "Content-Type: application/json" -d '{"num_iid":"612398037607","user_id":"3838217801","nick":"浙江祥珑科技","page":1}'
```

---
来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-08-18）。
