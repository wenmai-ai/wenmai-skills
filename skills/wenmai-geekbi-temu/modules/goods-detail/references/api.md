# Wenmai GEEKBI geekbi_temu_goods_detail API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-goods-detail`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`geekbi_temu_goods_detail`
- **脚本入口**：`modules/goods-detail/scripts/goods_detail.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `19`。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `goodsId` | string | 是 | Temu 商品 ID。raw-detail 要求 1～32 位数字 |
| `regionId` | integer | 否 | 地区 ID。商品详情官方默认 211；站点请优先传 siteId。默认 211 |

## 请求示例

```json
{
  "goodsId": "606320061173122",
  "regionId": 211
}
```

```bash
python3 modules/goods-detail/scripts/goods_detail.py '{"goodsId": "606320061173122", "regionId": 211}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `goods` | object | 商品详情对象。官方 data schema；标准 API 落地后需用 /wmapi 校准。 |
| `goods.goodsId` | string | 平台商品 ID。 |
| `goods.linkUrl` | string | 商品、类目或店铺的访问地址。 |
| `goods.mallId` | string | 平台店铺 ID。 |
| `goods.thumbnail` | string | 缩略图地址。 |
| `goods.catIds` | array<integer> | 商品所属类目 ID 列表。 |
| `goods.catItems[]` | array<object> | 关联类目详情列表。 |
| `goods.catItems[].catId` | integer | 平台类目 ID。 |
| `goods.catItems[].catName` | string | 类目名称。 |
| `goods.catItems[].catLevel` | integer | 类目层级。 |
| `goods.catItems[].parentCatId` | integer | 父级类目 ID；0 通常表示顶级类目。 |
| `goods.catItems[].isLeaf` | boolean | 是否为末级类目。 |
| `goods.brand` | string | 品牌名称。 |
| `goods.goodsName` | string | 商品标题。 |
| `goods.goodsNameCn` | string | 商品中文标题。 |
| `goods.goodsNameEn` | string | 商品英文标题。 |
| `goods.quantity` | integer | 可售数量。 |
| `goods.sold` | integer | 销量。 |
| `goods.sales` | integer | 销售额，以站点货币计。 |
| `goods.minPrice` | integer | 最低商品价格，以站点货币计。 |
| `goods.maxPrice` | integer | 最高商品价格，以站点货币计。 |
| `goods.goodsScore` | integer | 商品评分。 |
| `goods.reviewNum` | integer | 评价数量。 |
| `goods.daySold` | integer | 近 1 日销量。 |
| `goods.weekSold` | integer | 近 7 日销量。 |
| `goods.monthSold` | integer | 近 30 日销量。 |
| `goods.daySales` | integer | 近 1 日销售额。 |
| `goods.weekSales` | integer | 近 7 日销售额。 |
| `goods.monthSales` | integer | 近 30 日销售额。 |
| `goods.daySoldRate` | integer | 近 1 日销量变化率。 |
| `goods.weekSoldRate` | integer | 近 7 日销量变化率。 |
| `goods.monthSoldRate` | integer | 近 30 日销量变化率。 |
| `goods.daySalesRate` | integer | 近 1 日销售额变化率。 |
| `goods.weekSalesRate` | integer | 近 7 日销售额变化率。 |
| `goods.monthSalesRate` | integer | 近 30 日销售额变化率。 |
| `goods.supplyPrice` | integer | 供货价格。 |
| `goods.minSupplyPrice` | integer | 最低供货价格。 |
| `goods.medianSupplyPrice` | integer | 供货价格中位数。 |
| `goods.maxSupplyPrice` | integer | 最高供货价格。 |
| `goods.sku` | string | 商品 SKU 规格信息；具体格式依平台而定。 |
| `goods.status` | integer | 平台状态。 |
| `goods.hostingMode` | integer | 商品或店铺的托管模式。 |
| `goods.isAd` | boolean | 是否为广告商品。 |
| `goods.isPresale` | boolean | 是否为预售商品。 |
| `goods.isCustom` | boolean | 是否为定制商品。 |
| `goods.similarNum` | integer | 相似商品数量。 |
| `goods.onSaleTime` | string | 商品上架时间。 |
| `goods.mallSold` | integer | 店铺累计销量。 |
| `goods.mallOpenTime` | string | 店铺开店时间。 |
| `goods.createTime` | string | 记录创建时间。 |
| `goods.updateTime` | string | 记录更新时间。 |
| `history[]` | array<object> | 历史快照或趋势记录列表 |
| `history[].id` | string | 数据记录 ID；区别于平台商品、类目或店铺 ID。 |
| `history[].sold` | integer | 销量。 |
| `history[].sales` | integer | 销售额，以站点货币计。 |
| `history[].minPrice` | integer | 最低商品价格，以站点货币计。 |
| `history[].maxPrice` | integer | 最高商品价格，以站点货币计。 |
| `history[].quantity` | integer | 可售数量。 |
| `history[].goodsScore` | integer | 商品评分。 |
| `history[].reviewNum` | integer | 评价数量。 |
| `history[].daySold` | integer | 近 1 日销量。 |
| `history[].weekSold` | integer | 近 7 日销量。 |
| `history[].monthSold` | integer | 近 30 日销量。 |
| `history[].daySales` | integer | 近 1 日销售额。 |
| `history[].weekSales` | integer | 近 7 日销售额。 |
| `history[].monthSales` | integer | 近 30 日销售额。 |
| `history[].daySoldRate` | integer | 近 1 日销量变化率。 |
| `history[].weekSoldRate` | integer | 近 7 日销量变化率。 |
| `history[].monthSoldRate` | integer | 近 30 日销量变化率。 |
| `history[].daySalesRate` | integer | 近 1 日销售额变化率。 |
| `history[].weekSalesRate` | integer | 近 7 日销售额变化率。 |
| `history[].monthSalesRate` | integer | 近 30 日销售额变化率。 |
| `history[].createTime` | string | 记录创建时间。 |

## 使用要点

- goodsId 必填。regionId 官方默认 211。每次成功调用扣 19 稳卖积分。
- 站点请优先传 `siteId`；美国站常见 `48`。
- 顶层直接传业务字段，不要增加 `request` 包装层。
- 返回 `warnings` 时，在结果摘要中明确保留截断、部分失败或完整性警告。

## 错误处理

| 场景 | 处理建议 |
|---|---|
| 缺少 API Key | 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要在文件、日志或对话中写入密钥。 |
| 余额或额度不足 | 前往 https://agent.wenmai-ai.com/app/account 充值。 |
| 参数错误 | 检查必填字段、站点 ID、分页范围和筛选条件。 |
| HTTP 或网关错误 | 保留状态码、`requestId` 和脱敏后的错误消息用于排查。 |

## curl 示例

```bash
curl -sS -X POST \
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-goods-detail" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"goodsId": "606320061173122", "regionId": 211}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-12）。
