# Wenmai Keepa `keepa_seller_info` API 参考

查询卖家信息。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-seller-info`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`keepa_seller_info`
- **脚本入口**：`scripts/keepa_seller_info.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `domain` | integer；可选值：1、2、3、4、5、6、8、9、10、11、12、13、14 | 是 | Amazon 站点 domain ID：1（美国站（amazon.com））、2（英国站（amazon.co.uk））、3（德国站（amazon.de））、4（法国站（amazon.fr））、5（日本站（amazon.co.jp））、6（加拿大站（amazon.ca））、8（意大利站（amazon.it））、9（西班牙站（amazon.es））、10（印度站（amazon.in））、11（墨西哥站（amazon.com.mx））、12（巴西站（amazon.com.br））、13（澳大利亚站（amazon.com.au））、14（荷兰站（amazon.nl））。 |
| `seller` | string | 是 | Amazon Seller ID；批量查询时用英文逗号分隔，最多 100 个。 |
| `storefront` | integer/boolean | 否 | 是否返回卖家店铺 ASIN 列表；为 true/1 时最多可返回 100,000 个 ASIN。 |

## 请求示例

```json
{
  "domain": 1,
  "seller": "ATVPDKIKX0DER"
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `sellers` | object | 卖家结果对象，key 为 Amazon Seller ID。 |
| `sellers.{sellerId}.sellerId` | string | Amazon Seller ID。 |
| `sellers.{sellerId}.sellerName` | string | Amazon 卖家显示名称。 |
| `sellers.{sellerId}.currentRating` | integer | 当前卖家评分。 |
| `sellers.{sellerId}.currentRatingCount` | integer | 当前评分数量。 |
| `sellers.{sellerId}.ratingsLast30Days` | integer | 近 30 天评分数量。 |
| `sellers.{sellerId}.trackedSince` | integer | Keepa 开始追踪该卖家的时间。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `sellers.{sellerId}.buyBoxNewOwnershipRate` | number | 新品 Buy Box 归属占比。 |
| `sellers.{sellerId}.buyBoxUsedOwnershipRate` | number | 二手 Buy Box 归属占比。 |
| `sellers.{sellerId}.avgBuyBoxCompetitors` | number | 平均 Buy Box 竞争卖家数量。 |
| `sellers.{sellerId}.competitors[]` | array | 竞争卖家列表。 |
| `sellers.{sellerId}.sellerBrandStatistics` | object | 卖家品牌统计信息。 |
| `sellers.{sellerId}.sellerCategoryStatistics` | object | 卖家分类统计信息。 |
| `sellers.{sellerId}.domainId` | integer | Amazon 站点 domain id。 |
| `sellers.{sellerId}.businessName` | string | 公司名称。 |
| `sellers.{sellerId}.address` | string | 卖家地址。 |
| `sellers.{sellerId}.phoneNumber` | string | 联系电话。 |
| `sellers.{sellerId}.email` | string | 邮箱。 |
| `sellers.{sellerId}.csv[]` | array | 卖家历史二维数组；第一维 CSV 类型下标为 0（卖家好评率百分比）和 1（累计评分数），第二维按 [Keepa Time 分钟, 值, ...] 记录。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `sellers.{sellerId}.lastUpdate` | integer | Keepa 最后更新该卖家信息的时间。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `sellers.{sellerId}.lastRatingUpdate` | integer | Keepa 最后更新该卖家评分数据的时间。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `sellers.{sellerId}.isScammer` | boolean | 是否被识别为风险卖家。 |
| `sellers.{sellerId}.hasFBA` | boolean | Keepa 当前是否观测到该卖家存在 FBA 报价；少量慢销商品可能导致 false 阴性。 |
| `sellers.{sellerId}.totalStorefrontAsins` | integer | 店铺 ASIN 总数。 |
| `sellers.{sellerId}.storefront[]` | array | 卖家店铺 ASIN 列表；仅传 storefront=true/1 且有数据时返回，最多 100,000 个。 |
| `sellers.{sellerId}.shipsFromChina` | boolean | 该卖家是否从中国发货。 |
| `sellers.{sellerId}.ratingCount[]` | array | 按最近 30 天、90 天、365 天和全生命周期顺序排列的评分数量。 |
| `sellers.{sellerId}.ratingCountLifetime` | integer | 累计评分数量。 |
| `sellers.{sellerId}.positiveRating[]` | array | 按最近 30 天、90 天、365 天和全生命周期顺序排列的 4 至 5 星好评百分比。 |

## 使用要点

- 必填字段：`domain`, `seller`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-seller-info" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain":1,"seller":"ATVPDKIKX0DER"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-08-05）。
