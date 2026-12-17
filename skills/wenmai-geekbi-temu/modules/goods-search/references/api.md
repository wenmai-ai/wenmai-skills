# Wenmai GEEKBI geekbi_temu_goods_search API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-goods-search`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`geekbi_temu_goods_search`
- **脚本入口**：`modules/goods-search/scripts/goods_search.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `19`。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `keyword` | string | 否 | 搜索关键词 |
| `matchMode` | integer | 否 | 关键词匹配模式：1=精确，2=模糊（默认）。可选值：1、2 |
| `regionId` | integer | 否 | 地区 ID。商品详情官方默认 211；站点请优先传 siteId |
| `catIds` | array<integer> | 否 | 类目 ID 列表，可传多个 |
| `soldMin` | integer | 否 | 累计销量最小值 |
| `soldMax` | integer | 否 | 累计销量最大值 |
| `daySoldMin` | integer | 否 | 近 1 日销量最小值 |
| `daySoldMax` | integer | 否 | 近 1 日销量最大值 |
| `weekSoldMin` | integer | 否 | 近 7 日销量最小值 |
| `weekSoldMax` | integer | 否 | 近 7 日销量最大值 |
| `monthSoldMin` | integer | 否 | 近 30 日销量最小值 |
| `monthSoldMax` | integer | 否 | 近 30 日销量最大值 |
| `daySoldRateMin` | number | 否 | 近 1 日销量增长率最小值 |
| `daySoldRateMax` | number | 否 | 近 1 日销量增长率最大值 |
| `weekSoldRateMin` | number | 否 | 近 7 日销量增长率最小值 |
| `weekSoldRateMax` | number | 否 | 近 7 日销量增长率最大值 |
| `monthSoldRateMin` | number | 否 | 近 30 日销量增长率最小值 |
| `monthSoldRateMax` | number | 否 | 近 30 日销量增长率最大值 |
| `salesMin` | number | 否 | 累计销售额最小值 |
| `salesMax` | number | 否 | 累计销售额最大值 |
| `daySalesMin` | number | 否 | 近 1 日销售额最小值 |
| `daySalesMax` | number | 否 | 近 1 日销售额最大值 |
| `weekSalesMin` | number | 否 | 近 7 日销售额最小值 |
| `weekSalesMax` | number | 否 | 近 7 日销售额最大值 |
| `monthSalesMin` | number | 否 | 近 30 日销售额最小值 |
| `monthSalesMax` | number | 否 | 近 30 日销售额最大值 |
| `daySalesRateMin` | number | 否 | 近 1 日销售额增长率最小值 |
| `daySalesRateMax` | number | 否 | 近 1 日销售额增长率最大值 |
| `weekSalesRateMin` | number | 否 | 近 7 日销售额增长率最小值 |
| `weekSalesRateMax` | number | 否 | 近 7 日销售额增长率最大值 |
| `monthSalesRateMin` | number | 否 | 近 30 日销售额增长率最小值 |
| `monthSalesRateMax` | number | 否 | 近 30 日销售额增长率最大值 |
| `quantityMin` | integer | 否 | 库存最小值 |
| `quantityMax` | integer | 否 | 库存最大值 |
| `mallSoldMin` | integer | 否 | 店铺累计销量最小值 |
| `mallSoldMax` | integer | 否 | 店铺累计销量最大值 |
| `similarNumMin` | integer | 否 | 同款数（跟卖数）最小值 |
| `similarNumMax` | integer | 否 | 同款数（跟卖数）最大值 |
| `priceMin` | number | 否 | 商品价格（站点币种）最小值 |
| `priceMax` | number | 否 | 商品价格（站点币种）最大值 |
| `supplyPriceMin` | number | 否 | 供货价（人民币）最小值 |
| `supplyPriceMax` | number | 否 | 供货价（人民币）最大值 |
| `goodsScoreMin` | number | 否 | 商品评分最小值 |
| `goodsScoreMax` | number | 否 | 商品评分最大值 |
| `reviewNumMin` | integer | 否 | 评价数最小值 |
| `reviewNumMax` | integer | 否 | 评价数最大值 |
| `onSaleTimeMin` | string | 否 | 上架时间最小值，**必须为 UTC ISO-8601 格式 `yyyy-MM-ddTHH:mm:ssZ`**（例如 `2026-12-01T00:00:00Z`；不可传 `yyyy-MM-dd`、`yyyy-MM-dd HH:mm:ss` 或 `+08:00` 偏移） |
| `onSaleTimeMax` | string | 否 | 上架时间最大值，**必须为 UTC ISO-8601 格式 `yyyy-MM-ddTHH:mm:ssZ`**（例如 `2026-12-01T00:00:00Z`；不可传 `yyyy-MM-dd`、`yyyy-MM-dd HH:mm:ss` 或 `+08:00` 偏移） |
| `mallOpenTimeMin` | string | 否 | 开店时间最小值，**必须为 UTC ISO-8601 格式 `yyyy-MM-ddTHH:mm:ssZ`**（例如 `2026-01-01T00:00:00Z`） |
| `mallOpenTimeMax` | string | 否 | 开店时间最大值，**必须为 UTC ISO-8601 格式 `yyyy-MM-ddTHH:mm:ssZ`**（例如 `2026-12-01T00:00:00Z`） |
| `status` | array<integer> | 否 | 商品状态列表：1=在售，2=缺货，3=下架 |
| `hostingMode` | integer | 否 | 托管模式：0=不限，1=全托管，2=半托管。可选值：0、1、2 |
| `sort` | string | 否 | 排序字段，取值因接口而异，常见 totalSold、monthSold、dsr、mallSold |
| `order` | string | 否 | 排序方向：asc 或 desc（默认 desc）。可选值：asc、desc |
| `mode` | string | 否 | 分页模式：page（默认）或 cursor。可选值：page、cursor；格式 page\ |
| `cursor` | string | 否 | 上一页返回的分页游标，cursor 模式使用 |
| `page` | integer | 是 | 页码，从 1 开始。page 模式必填；cursor 模式保持 page=1 |
| `size` | integer | 是 | 每页数量，1～200。取值 1～200 |
| `siteId` | integer | 否 | Temu 站点 ID，官方默认 48（美国站）。默认 48 |

## 请求示例

```json
{
  "keyword": "phone",
  "siteId": 48,
  "page": 1,
  "size": 10,
  "sort": "monthSold",
  "order": "desc"
}
```

```bash
python3 modules/goods-search/scripts/goods_search.py '{"keyword": "phone", "siteId": 48, "page": 1, "size": 10, "sort": "monthSold", "order": "desc"}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `total` | integer | 符合条件的总记录数；游标模式不返回 |
| `list[]` | array<object> | 商品搜索结果对象列表。 |
| `list[].goodsId` | string | 平台商品 ID。 |
| `list[].linkUrl` | string | 商品、类目或店铺的访问地址。 |
| `list[].mallId` | string | 平台店铺 ID。 |
| `list[].thumbnail` | string | 缩略图地址。 |
| `list[].goodsName` | string | 商品标题。 |
| `list[].goodsNameCn` | string | 商品中文标题。 |
| `list[].goodsNameEn` | string | 商品英文标题。 |
| `list[].sold` | integer | 销量。 |
| `list[].sales` | number | 销售额，以站点货币计。 |
| `list[].minPrice` | number | 最低商品价格，以站点货币计。 |
| `list[].reviewNum` | integer | 评价数量。 |
| `list[].daySold` | integer | 近 1 日销量。 |
| `list[].monthSold` | integer | 近 30 日销量。 |
| `list[].daySales` | number | 近 1 日销售额。 |
| `list[].monthSales` | number | 近 30 日销售额。 |
| `list[].daySoldRate` | number | 近 1 日销量变化率。 |
| `list[].monthSoldRate` | number | 近 30 日销量变化率。 |
| `list[].daySalesRate` | number | 近 1 日销售额变化率。 |
| `list[].monthSalesRate` | number | 近 30 日销售额变化率。 |
| `list[].status` | integer | 平台状态。 |
| `list[].hostingMode` | integer | 商品或店铺的托管模式。 |
| `list[].isAd` | boolean | 是否为广告商品。 |
| `list[].isCustom` | boolean | 是否为定制商品。 |
| `list[].createTime` | string | 记录创建时间。 |
| `list[].updateTime` | string | 记录更新时间。 |
| `list[].siteId` | integer | 平台站点 ID。 |
| `list[].catIds` | array<integer> | 商品所属类目 ID 列表。官方文档字段；本次 page 模式探测未返回。 |
| `list[].catItems[]` | array<object> | 关联类目详情列表。官方文档字段；本次 page 模式探测未返回。 |
| `list[].catItems[].catId` | integer | 平台类目 ID。官方文档字段；本次 page 模式探测未返回。 |
| `list[].catItems[].catName` | string | 类目名称。官方文档字段；本次 page 模式探测未返回。 |
| `list[].catItems[].catLevel` | integer | 类目层级。官方文档字段；本次 page 模式探测未返回。 |
| `list[].catItems[].parentCatId` | integer | 父级类目 ID；0 通常表示顶级类目。官方文档字段；本次 page 模式探测未返回。 |
| `list[].catItems[].isLeaf` | boolean | 是否为末级类目。官方文档字段；本次 page 模式探测未返回。 |
| `list[].brand` | string | 品牌名称。官方文档字段；本次 page 模式探测未返回。 |
| `list[].quantity` | integer | 可售数量。官方文档字段；本次 page 模式探测未返回。 |
| `list[].maxPrice` | integer | 最高商品价格，以站点货币计。官方文档字段；本次 page 模式探测未返回。 |
| `list[].goodsScore` | integer | 商品评分。官方文档字段；本次 page 模式探测未返回。 |
| `list[].weekSold` | integer | 近 7 日销量。官方文档字段；本次 page 模式探测未返回。 |
| `list[].weekSales` | integer | 近 7 日销售额。官方文档字段；本次 page 模式探测未返回。 |
| `list[].weekSoldRate` | integer | 近 7 日销量变化率。官方文档字段；本次 page 模式探测未返回。 |
| `list[].weekSalesRate` | integer | 近 7 日销售额变化率。官方文档字段；本次 page 模式探测未返回。 |
| `list[].supplyPrice` | integer | 供货价格。官方文档字段；本次 page 模式探测未返回。 |
| `list[].minSupplyPrice` | integer | 最低供货价格。官方文档字段；本次 page 模式探测未返回。 |
| `list[].medianSupplyPrice` | integer | 供货价格中位数。官方文档字段；本次 page 模式探测未返回。 |
| `list[].maxSupplyPrice` | integer | 最高供货价格。官方文档字段；本次 page 模式探测未返回。 |
| `list[].sku` | string | 商品 SKU 规格信息；具体格式依平台而定。官方文档字段；本次 page 模式探测未返回。 |
| `list[].isPresale` | boolean | 是否为预售商品。官方文档字段；本次 page 模式探测未返回。 |
| `list[].similarNum` | integer | 相似商品数量。官方文档字段；本次 page 模式探测未返回。 |
| `list[].onSaleTime` | string | 商品上架时间。官方文档字段；本次 page 模式探测未返回。 |
| `list[].mallSold` | integer | 店铺累计销量。官方文档字段；本次 page 模式探测未返回。 |
| `list[].mallOpenTime` | string | 店铺开店时间。官方文档字段；本次 page 模式探测未返回。 |
| `cursor` | string | 下一页游标；无后续数据时可能为空。官方文档字段；本次 page 模式探测未返回。 |
| `hasMore` | boolean | 是否还有下一页。官方文档字段；本次 page 模式探测未返回。 |

## 使用要点

- page 与 size 必填。有 catIds 时更易命中目标品类。每次成功调用扣 19 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-goods-search" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "phone", "siteId": 48, "page": 1, "size": 10, "sort": "monthSold", "order": "desc"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-12）。
