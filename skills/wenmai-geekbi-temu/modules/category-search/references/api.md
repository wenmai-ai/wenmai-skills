# Wenmai GEEKBI geekbi_temu_category_search API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-category-search`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`geekbi_temu_category_search`
- **脚本入口**：`modules/category-search/scripts/category_search.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `19`。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `mode` | string | 否 | 分页模式：page（默认）或 cursor。可选值：page、cursor；格式 page\ |
| `cursor` | string | 否 | 上一页返回的分页游标，cursor 模式使用 |
| `keyword` | string | 否 | 搜索关键词 |
| `regionId` | integer | 否 | 地区 ID。商品详情官方默认 211；站点请优先传 siteId |
| `catLevel` | integer | 否 | 类目层级，常见 1～4 |
| `parentCatId` | integer | 否 | 父类目 ID；0 表示根/顶级类目 |
| `dsrMin` | number | 否 | 蓝海指数（需求供给比）最小值 |
| `dsrMax` | number | 否 | 蓝海指数（需求供给比）最大值 |
| `totalSoldMin` | integer | 否 | 累计销量最小值 |
| `totalSoldMax` | integer | 否 | 累计销量最大值 |
| `avgPriceMin` | number | 否 | 平均价格最小值 |
| `avgPriceMax` | number | 否 | 平均价格最大值 |
| `totalSalesMin` | number | 否 | 累计销售额最小值 |
| `totalSalesMax` | number | 否 | 累计销售额最大值 |
| `itemCountMin` | integer | 否 | 商品数最小值 |
| `itemCountMax` | integer | 否 | 商品数最大值 |
| `semiManagedItemCountMin` | integer | 否 | 半托管商品数最小值 |
| `semiManagedItemCountMax` | integer | 否 | 半托管商品数最大值 |
| `mallCountMin` | integer | 否 | 店铺数最小值 |
| `mallCountMax` | integer | 否 | 店铺数最大值 |
| `semiManagedMallCountMin` | integer | 否 | 半托管店铺数最小值 |
| `semiManagedMallCountMax` | integer | 否 | 半托管店铺数最大值 |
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
| `dayItemCountMin` | integer | 否 | 近 1 日商品数变化最小值 |
| `dayItemCountMax` | integer | 否 | 近 1 日商品数变化最大值 |
| `weekItemCountMin` | integer | 否 | 近 7 日商品数变化最小值 |
| `weekItemCountMax` | integer | 否 | 近 7 日商品数变化最大值 |
| `monthItemCountMin` | integer | 否 | 近 30 日商品数变化最小值 |
| `monthItemCountMax` | integer | 否 | 近 30 日商品数变化最大值 |
| `dayItemCountRateMin` | number | 否 | 近 1 日商品数增长率最小值 |
| `dayItemCountRateMax` | number | 否 | 近 1 日商品数增长率最大值 |
| `weekItemCountRateMin` | number | 否 | 近 7 日商品数增长率最小值 |
| `weekItemCountRateMax` | number | 否 | 近 7 日商品数增长率最大值 |
| `monthItemCountRateMin` | number | 否 | 近 30 日商品数增长率最小值 |
| `monthItemCountRateMax` | number | 否 | 近 30 日商品数增长率最大值 |
| `dayMallCountMin` | integer | 否 | 近 1 日店铺数变化最小值 |
| `dayMallCountMax` | integer | 否 | 近 1 日店铺数变化最大值 |
| `weekMallCountMin` | integer | 否 | 近 7 日店铺数变化最小值 |
| `weekMallCountMax` | integer | 否 | 近 7 日店铺数变化最大值 |
| `monthMallCountMin` | integer | 否 | 近 30 日店铺数变化最小值 |
| `monthMallCountMax` | integer | 否 | 近 30 日店铺数变化最大值 |
| `dayMallCountRateMin` | number | 否 | 近 1 日店铺数增长率最小值 |
| `dayMallCountRateMax` | number | 否 | 近 1 日店铺数增长率最大值 |
| `weekMallCountRateMin` | number | 否 | 近 7 日店铺数增长率最小值 |
| `weekMallCountRateMax` | number | 否 | 近 7 日店铺数增长率最大值 |
| `monthMallCountRateMin` | number | 否 | 近 30 日店铺数增长率最小值 |
| `monthMallCountRateMax` | number | 否 | 近 30 日店铺数增长率最大值 |
| `sort` | string | 否 | 排序字段，取值因接口而异，常见 totalSold、monthSold、dsr、mallSold |
| `order` | string | 否 | 排序方向：asc 或 desc（默认 desc）。可选值：asc、desc |
| `page` | integer | 是 | 页码，从 1 开始。page 模式必填；cursor 模式保持 page=1 |
| `size` | integer | 是 | 每页数量，1～200。取值 1～200 |
| `siteId` | integer | 否 | Temu 站点 ID，官方默认 48（美国站）。默认 48 |

## 请求示例

```json
{
  "keyword": "clothing",
  "siteId": 48,
  "catLevel": 2,
  "page": 1,
  "size": 20,
  "sort": "totalSold",
  "order": "desc"
}
```

```bash
python3 modules/category-search/scripts/category_search.py '{"keyword": "clothing", "siteId": 48, "catLevel": 2, "page": 1, "size": 20, "sort": "totalSold", "order": "desc"}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `total` | integer | 符合条件的总记录数；游标模式不返回。官方 data schema；标准 API 落地后需用 /wmapi 校准。 |
| `list[]` | array<object> | 类目搜索结果。 |
| `list[].catId` | integer | 平台类目 ID。 |
| `list[].linkUrl` | string | 商品、类目或店铺的访问地址。 |
| `list[].thumbnail` | string | 缩略图地址。 |
| `list[].catName` | string | 类目名称。 |
| `list[].catLevel` | integer | 类目层级。 |
| `list[].parentCatId` | integer | 父级类目 ID；0 通常表示顶级类目。 |
| `list[].isLeaf` | boolean | 是否为末级类目。 |
| `list[].optId` | integer | Temu前台ID。 |
| `list[].dsr` | integer | 需求与供给比指标。 |
| `list[].totalSold` | integer | 累计销量。 |
| `list[].avgPrice` | integer | 平均价格，以站点货币计。 |
| `list[].totalSales` | integer | 累计销售额，以站点货币计。 |
| `list[].itemCount` | integer | 商品数量。 |
| `list[].mallCount` | integer | 店铺数量。 |
| `list[].daySold` | integer | 近 1 日销量。 |
| `list[].daySoldRate` | integer | 近 1 日销量变化率。 |
| `list[].weekSold` | integer | 近 7 日销量。 |
| `list[].weekSoldRate` | integer | 近 7 日销量变化率。 |
| `list[].monthSold` | integer | 近 30 日销量。 |
| `list[].monthSoldRate` | integer | 近 30 日销量变化率。 |
| `list[].daySales` | integer | 近 1 日销售额。 |
| `list[].daySalesRate` | integer | 近 1 日销售额变化率。 |
| `list[].weekSales` | integer | 近 7 日销售额。 |
| `list[].weekSalesRate` | integer | 近 7 日销售额变化率。 |
| `list[].monthSales` | integer | 近 30 日销售额。 |
| `list[].monthSalesRate` | integer | 近 30 日销售额变化率。 |
| `list[].dayItemCount` | integer | 近 1 日商品数量。 |
| `list[].dayItemCountRate` | integer | 近 1 日商品数量变化率。 |
| `list[].weekItemCount` | integer | 近 7 日商品数量。 |
| `list[].weekItemCountRate` | integer | 近 7 日商品数量变化率。 |
| `list[].monthItemCount` | integer | 近 30 日商品数量。 |
| `list[].monthItemCountRate` | integer | 近 30 日商品数量变化率。 |
| `list[].dayMallCount` | integer | 近 1 日店铺数量。 |
| `list[].dayMallCountRate` | integer | 近 1 日店铺数量变化率。 |
| `list[].weekMallCount` | integer | 近 7 日店铺数量。 |
| `list[].weekMallCountRate` | integer | 近 7 日店铺数量变化率。 |
| `list[].monthMallCount` | integer | 近 30 日店铺数量。 |
| `list[].monthMallCountRate` | integer | 近 30 日店铺数量变化率。 |
| `list[].semiManagedItemCount` | integer | 半托管模式的商品数量。 |
| `list[].semiManagedMallCount` | integer | 半托管模式的店铺数量。 |
| `list[].parentCatItems[]` | array<object> | 上级类目路径。 |
| `list[].parentCatItems[].catId` | integer | 平台类目 ID。 |
| `list[].parentCatItems[].catName` | string | 类目名称。 |
| `list[].parentCatItems[].catLevel` | integer | 类目层级。 |
| `list[].parentCatItems[].parentCatId` | integer | 父级类目 ID；0 通常表示顶级类目。 |
| `list[].parentCatItems[].isLeaf` | boolean | 是否为末级类目。 |
| `list[].createTime` | string | 记录创建时间。 |
| `list[].updateTime` | string | 记录更新时间。 |
| `list[].siteId` | integer | 平台站点 ID。 |
| `cursor` | string | 下一页游标；无后续数据时可能为空 |
| `hasMore` | boolean | 是否还有下一页 |

## 使用要点

- page 与 size 必填。siteId 默认 48（美国站）。每次成功调用扣 19 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-category-search" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "clothing", "siteId": 48, "catLevel": 2, "page": 1, "size": 20, "sort": "totalSold", "order": "desc"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-12）。
