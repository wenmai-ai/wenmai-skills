# Wenmai GEEKBI geekbi_temu_mall_search API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-mall-search`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`geekbi_temu_mall_search`
- **脚本入口**：`modules/mall-search/scripts/mall_search.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `19`。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `mode` | string | 否 | 分页模式：page（默认）或 cursor。可选值：page、cursor；格式 page\ |
| `cursor` | string | 否 | 上一页返回的分页游标，cursor 模式使用 |
| `keyword` | string | 否 | 搜索关键词 |
| `regionId` | integer | 否 | 地区 ID。商品详情官方默认 211；站点请优先传 siteId |
| `catIds` | array<string> | 否 | 类目 ID 列表，可传多个 |
| `mallSoldMin` | integer | 否 | 店铺累计销量最小值 |
| `mallSoldMax` | integer | 否 | 店铺累计销量最大值 |
| `daySoldMin` | integer | 否 | 近 1 日销量最小值 |
| `daySoldMax` | integer | 否 | 近 1 日销量最大值 |
| `weekSoldMin` | integer | 否 | 近 7 日销量最小值 |
| `weekSoldMax` | integer | 否 | 近 7 日销量最大值 |
| `monthSoldMin` | integer | 否 | 近 30 日销量最小值 |
| `monthSoldMax` | integer | 否 | 近 30 日销量最大值 |
| `mallSalesMin` | number | 否 | 店铺累计销售额最小值 |
| `mallSalesMax` | number | 否 | 店铺累计销售额最大值 |
| `daySalesMin` | number | 否 | 近 1 日销售额最小值 |
| `daySalesMax` | number | 否 | 近 1 日销售额最大值 |
| `weekSalesMin` | number | 否 | 近 7 日销售额最小值 |
| `weekSalesMax` | number | 否 | 近 7 日销售额最大值 |
| `monthSalesMin` | number | 否 | 近 30 日销售额最小值 |
| `monthSalesMax` | number | 否 | 近 30 日销售额最大值 |
| `mallStarMin` | number | 否 | 店铺评分最小值 |
| `mallStarMax` | number | 否 | 店铺评分最大值 |
| `reviewNumMin` | integer | 否 | 评价数最小值 |
| `reviewNumMax` | integer | 否 | 评价数最大值 |
| `goodsNumMin` | integer | 否 | 店铺商品数最小值 |
| `goodsNumMax` | integer | 否 | 店铺商品数最大值 |
| `followerNumMin` | integer | 否 | 粉丝数最小值 |
| `followerNumMax` | integer | 否 | 粉丝数最大值 |
| `avgPriceMin` | number | 否 | 平均价格最小值 |
| `avgPriceMax` | number | 否 | 平均价格最大值 |
| `daySoldRateMin` | number | 否 | 近 1 日销量增长率最小值 |
| `daySoldRateMax` | number | 否 | 近 1 日销量增长率最大值 |
| `weekSoldRateMin` | number | 否 | 近 7 日销量增长率最小值 |
| `weekSoldRateMax` | number | 否 | 近 7 日销量增长率最大值 |
| `monthSoldRateMin` | number | 否 | 近 30 日销量增长率最小值 |
| `monthSoldRateMax` | number | 否 | 近 30 日销量增长率最大值 |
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
| `dayFollowerMin` | integer | 否 | 近 1 日粉丝变化最小值 |
| `dayFollowerMax` | integer | 否 | 近 1 日粉丝变化最大值 |
| `weekFollowerMin` | integer | 否 | 近 7 日粉丝变化最小值 |
| `weekFollowerMax` | integer | 否 | 近 7 日粉丝变化最大值 |
| `monthFollowerMin` | integer | 否 | 近 30 日粉丝变化最小值 |
| `monthFollowerMax` | integer | 否 | 近 30 日粉丝变化最大值 |
| `dayFollowerRateMin` | number | 否 | 近 1 日粉丝增长率最小值 |
| `dayFollowerRateMax` | number | 否 | 近 1 日粉丝增长率最大值 |
| `weekFollowerRateMin` | number | 否 | 近 7 日粉丝增长率最小值 |
| `weekFollowerRateMax` | number | 否 | 近 7 日粉丝增长率最大值 |
| `monthFollowerRateMin` | number | 否 | 近 30 日粉丝增长率最小值 |
| `monthFollowerRateMax` | number | 否 | 近 30 日粉丝增长率最大值 |
| `daySellthroughCountMin` | integer | 否 | 近 1 日动销商品数最小值 |
| `daySellthroughCountMax` | integer | 否 | 近 1 日动销商品数最大值 |
| `weekSellthroughCountMin` | integer | 否 | 近 7 日动销商品数最小值 |
| `weekSellthroughCountMax` | integer | 否 | 近 7 日动销商品数最大值 |
| `monthSellthroughCountMin` | integer | 否 | 近 30 日动销商品数最小值 |
| `monthSellthroughCountMax` | integer | 否 | 近 30 日动销商品数最大值 |
| `daySellthroughRateMin` | number | 否 | 近 1 日动销率最小值 |
| `daySellthroughRateMax` | number | 否 | 近 1 日动销率最大值 |
| `weekSellthroughRateMin` | number | 否 | 近 7 日动销率最小值 |
| `weekSellthroughRateMax` | number | 否 | 近 7 日动销率最大值 |
| `monthSellthroughRateMin` | number | 否 | 近 30 日动销率最小值 |
| `monthSellthroughRateMax` | number | 否 | 近 30 日动销率最大值 |
| `hostingMode` | integer | 否 | 托管模式：0=不限，1=全托管，2=半托管。可选值：0、1、2 |
| `mallOpenTimeMin` | string | 否 | 开店时间最小值 |
| `mallOpenTimeMax` | string | 否 | 开店时间最大值 |
| `sort` | string | 否 | 排序字段，取值因接口而异，常见 totalSold、monthSold、dsr、mallSold |
| `order` | string | 否 | 排序方向：asc 或 desc（默认 desc）。可选值：asc、desc |
| `page` | integer | 是 | 页码，从 1 开始。page 模式必填；cursor 模式保持 page=1 |
| `size` | integer | 是 | 每页数量，1～200。取值 1～200 |
| `siteId` | integer | 否 | Temu 站点 ID，官方默认 48（美国站）。默认 48 |

## 请求示例

```json
{
  "keyword": "phone",
  "siteId": 48,
  "page": 1,
  "size": 20,
  "sort": "mallSold",
  "order": "desc"
}
```

```bash
python3 modules/mall-search/scripts/mall_search.py '{"keyword": "phone", "siteId": 48, "page": 1, "size": 20, "sort": "mallSold", "order": "desc"}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `total` | integer | 符合条件的总记录数；游标模式不返回。官方 data schema；标准 API 落地后需用 /wmapi 校准。 |
| `list[]` | array<object> | 店铺搜索结果对象列表。 |
| `list[].id` | string | 数据记录 ID；区别于平台商品、类目或店铺 ID。 |
| `list[].mallId` | string | 平台店铺 ID。 |
| `list[].linkUrl` | string | 商品、类目或店铺的访问地址。 |
| `list[].mallLogo` | string | 店铺标志图片地址。 |
| `list[].mallName` | string | 店铺名称。 |
| `list[].mallStar` | integer | 店铺星级或评分。 |
| `list[].reviewNum` | integer | 评价数量。 |
| `list[].goodsNum` | integer | 店铺商品数量。 |
| `list[].followerNum` | integer | 关注人数。 |
| `list[].mallSold` | integer | 店铺累计销量。 |
| `list[].mallSales` | integer | 店铺累计销售额。 |
| `list[].avgPrice` | integer | 平均价格，以站点货币计。 |
| `list[].hot` | integer | 热度。 |
| `list[].catIds` | array<integer> | 商品所属类目 ID 列表。 |
| `list[].hostingMode` | integer | 商品或店铺的托管模式。 |
| `list[].catItems[]` | array<object> | 关联类目详情列表。 |
| `list[].catItems[].catId` | integer | 平台类目 ID。 |
| `list[].catItems[].catName` | string | 类目名称。 |
| `list[].catItems[].catLevel` | integer | 类目层级。 |
| `list[].catItems[].parentCatId` | integer | 父级类目 ID；0 通常表示顶级类目。 |
| `list[].catItems[].isLeaf` | boolean | 是否为末级类目。 |
| `list[].mallOpenTime` | string | 店铺开店时间。 |
| `list[].createTime` | string | 记录创建时间。 |
| `list[].updateTime` | string | 记录更新时间。 |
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
| `list[].dayFollower` | integer | 近 1 日新增关注人数。 |
| `list[].dayFollowerRate` | integer | 近 1 日关注人数变化率。 |
| `list[].weekFollower` | integer | 近 7 日新增关注人数。 |
| `list[].weekFollowerRate` | integer | 近 7 日关注人数变化率。 |
| `list[].monthFollower` | integer | 近 30 日新增关注人数。 |
| `list[].monthFollowerRate` | integer | 近 30 日关注人数变化率。 |
| `list[].dayItemCount` | integer | 近 1 日商品数量。 |
| `list[].dayItemCountRate` | integer | 近 1 日商品数量变化率。 |
| `list[].weekItemCount` | integer | 近 7 日商品数量。 |
| `list[].weekItemCountRate` | integer | 近 7 日商品数量变化率。 |
| `list[].monthItemCount` | integer | 近 30 日商品数量。 |
| `list[].monthItemCountRate` | integer | 近 30 日商品数量变化率。 |
| `list[].daySellthroughCount` | integer | 日/周/月动销商品数及动销率。 |
| `list[].weekSellthroughCount` | integer | 近 7 日售罄商品数量。 |
| `list[].monthSellthroughCount` | integer | 近 30 日售罄商品数量。 |
| `list[].daySellthroughRate` | integer | 近 1 日售罄率。 |
| `list[].weekSellthroughRate` | integer | 近 7 日售罄率。 |
| `list[].monthSellthroughRate` | integer | 近 30 日售罄率。 |
| `list[].siteId` | integer | 平台站点 ID。 |
| `cursor` | string | 下一页游标；无后续数据时可能为空 |
| `hasMore` | boolean | 是否还有下一页 |

## 使用要点

- page 与 size 必填。每次成功调用扣 19 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-mall-search" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "phone", "siteId": 48, "page": 1, "size": 20, "sort": "mallSold", "order": "desc"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-12）。
