# Wenmai Onebound 1688 商品详情 API 参考

## 调用规范

- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/onebound/1688-item-get`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`onebound_1688_item_get`
- **凭据与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `num_iid` | string | 是 | 1688 商品（offer）ID，非 SKU ID；取商品链接 `detail.1688.com/offer/` 之后或 `offerId=` 之后的纯数字串，不得使用 `hotSaleSkuId`、`skuId`、`spm` 等参数值。 |
| `sales_data` | integer | 否 | 是否获取近 30 天成交数据；可选值：`0`、`1`。 |
| `agent` | integer | 否 | 是否获取 1688 分销代发价格；可选值：`0`、`1`。 |
| `cache` | string | 否 | 是否使用缓存；可选值：`yes`、`no`。 |
| `result_type` | string | 否 | 返回格式；可选值：`json`、`jsonu`。 |
| `lang` | string | 否 | 返回语言；可选值：`cn`、`en`、`ru`。 |

## 请求示例

```json
{"num_iid":"610947572360","sales_data":1,"agent":1}
```

## 响应结构

网关外层固定为 `code`、`message`、`data`、`usageCount`；以下字段路径均从外层 `data` 开始：

| 字段 | 类型 | 说明 |
|---|---|---|
| `item` | object | 宝贝详情数据 |
| `item.num_iid` | string | 宝贝ID |
| `item.title` | string | 商品标题 |
| `item.desc_short` | string | 商品简短描述 |
| `item.price` | number | 价格 |
| `item.batch_price` | number | 批发价格【如代发存在区间起批量 优先展示代发价格】 |
| `item.total_price` | number | 商品总价 |
| `item.suggestive_price` | number | 建议零售价 |
| `item.orginal_price` | number | 原价 |
| `item.nick` | string | 卖家昵称(以上2种参数都有可能输出，凡是_sopid@开头的即为加密openid) |
| `item.num` | integer | 可售库存数量 |
| `item.min_num` | integer | 最小起批量 |
| `item.detail_url` | string | 宝贝链接 |
| `item.pic_url` | string | 宝贝图片 |
| `item.rootCatId` | integer | 顶级分类ID |
| `item.cid` | integer | 叶子类目 ID |
| `item.desc` | string | 商品详情 HTML 内容 |
| `item.item_imgs[]` | array | 商品图片 |
| `item.item_imgs[].url` | string | 商品图片地址 |
| `item.item_weight` | string | 商品重量 |
| `item.video[]` | array | 商品视频 |
| `item.sample_id` | string | 拿样商品或样品标识 |
| `item.props_name` | string | 商品属性名 |
| `item.prop_imgs` | object | 商品属性图片列表 |
| `item.prop_imgs.prop_img[]` | array | 规格属性图片列表 |
| `item.prop_imgs.prop_img[].properties` | string | 属性组合编码 |
| `item.prop_imgs.prop_img[].url` | string | 属性图片地址 |
| `item.property_alias` | string | 属性别名 |
| `item.props[]` | array | 商品详情 |
| `item.total_sold` | integer | 累计售出数量 |
| `item.scale` | integer | 计量单位换算比例 |
| `item.sellUnit` | integer | 销售计量单位 |
| `item.skus` | object | 商品规格信息列表 |
| `item.skus.sku[]` | array | 商品 SKU 列表 |
| `item.skus.sku[].price` | string | SKU 价格 |
| `item.skus.sku[].total_price` | string | SKU 总价 |
| `item.skus.sku[].sales` | string | SKU 销量 |
| `item.skus.sku[].batch_price` | string | 批发价格【仅授权后展示】 |
| `item.skus.sku[].onepiece_price` | string | 一件代发价格【仅授权后展示】 |
| `item.skus.sku[].properties` | string | SKU 属性组合编码 |
| `item.skus.sku[].properties_name` | string | SKU 属性组合名称 |
| `item.skus.sku[].quantity` | string | SKU 库存数量 |
| `item.skus.sku[].sku_id` | string | SKU ID |
| `item.seller_id` | integer | 卖家ID |
| `item.sales` | integer | 销售额 |
| `item.shop_id` | integer | 店铺ID |
| `item.props_list` | object | 商品属性 |
| `item.tmall` | boolean | 是否天猫 |
| `item.data_from` | string | 数据来源标识 |
| `item.error` | string | 错误信息 |
| `item.unit` | string | 单位 |
| `item.is_support_mix` | boolean | 是否支持混批 |
| `item.mix_amount` | integer | 混批金额门槛 |
| `item.mix_Begin` | integer | 混批起始数量 |
| `item.mix_number` | integer | 混批件数门槛 |
| `item.sales_data` | string | 近 30 天成交数据 |
| `item.location` | string | 发货地 |
| `item.props_img` | object | 属性图片 |
| `item.sales_info` | object | 成交统计信息 |
| `item.desc_img[]` | array | 详情图片列表 |
| `item.shop_item[]` | array | 店铺内其他商品列表 |
| `item.relate_items[]` | array | 关联商品列表 |

## 使用要点

- `sales_data` 和 `agent` 是整数开关，不接受字符串形式的 `0` 或 `1`。
- 批发和代发价格可能需要上游授权；缺失时不推算。
- 保留上游字段 `orginal_price` 的原始拼写。

## 错误处理

调用前先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。使用指南：https://skill.wenmai-ai.com/wenmaiskills/use_guide.html；额度不足时前往 https://agent.wenmai-ai.com/ 充值。

## curl 示例

```bash
curl -sS -X POST \
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/onebound/1688-item-get" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"num_iid":"610947572360","sales_data":1,"agent":1}'
```

---
来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-08-18）。
