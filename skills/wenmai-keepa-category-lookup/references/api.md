# Wenmai Keepa `keepa_category_lookup` API 参考

查询分类详情。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-category-lookup`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`keepa_category_lookup`
- **脚本入口**：`scripts/keepa_category_lookup.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `domain` | integer；可选值：1、2、3、4、5、6、8、9、10、11、12、13、14 | 是 | Amazon 站点 domain ID：1（美国站（amazon.com））、2（英国站（amazon.co.uk））、3（德国站（amazon.de））、4（法国站（amazon.fr））、5（日本站（amazon.co.jp））、6（加拿大站（amazon.ca））、8（意大利站（amazon.it））、9（西班牙站（amazon.es））、10（印度站（amazon.in））、11（墨西哥站（amazon.com.mx））、12（巴西站（amazon.com.br））、13（澳大利亚站（amazon.com.au））、14（荷兰站（amazon.nl））。 |
| `category` | string/integer | 是 | Amazon 分类节点 ID；传 0 查询根分类。 |
| `parents` | boolean/integer | 否 | 是否同时返回父级分类链；true/1 表示返回 categoryParents。 |

## 请求示例

```json
{
  "domain": 1,
  "parents": 1,
  "category": "172282"
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `categories` | object | 分类结果对象，key 为 Amazon 分类节点 ID。 |
| `categories.{catId}.catId` | integer | Amazon 分类节点 ID，始终为正整数。 |
| `categories.{catId}.name` | string | 分类名称。 |
| `categories.{catId}.contextFreeName` | string | 不依赖上级语境的分类名称。 |
| `categories.{catId}.domainId` | integer | 分类所属 Amazon 站点 domain ID。 |
| `categories.{catId}.parent` | integer | 父分类节点 ID；0 表示根分类。 |
| `categories.{catId}.children[]` | array | 直接子分类节点 ID 数组；没有子分类时为空或 null。 |
| `categories.{catId}.isBrowseNode` | boolean | 是否为可浏览节点。 |
| `categories.{catId}.productCount` | integer | Keepa 商品库中归属该分类的商品估算数量。 |
| `categories.{catId}.lowestRank` | integer | Keepa 商品库观测到的该分类最低（最好）根类销售排名估算值。 |
| `categories.{catId}.highestRank` | integer | Keepa 商品库观测到的该分类最高（最差）根类销售排名估算值。 |
| `categories.{catId}.avgBuyBox` | integer | 分类商品当前 Buy Box 平均价；价格以对应 Amazon 站点币种的最小货币单位记录（如美元/欧元为分、日元为元）。无数据时为 null。 |
| `categories.{catId}.avgBuyBox90` | integer | 分类商品近 90 天 Buy Box 平均价；价格以对应 Amazon 站点币种的最小货币单位记录（如美元/欧元为分、日元为元）。无数据时为 null。 |
| `categories.{catId}.avgBuyBox365` | integer | 分类商品近 365 天 Buy Box 平均价；价格以对应 Amazon 站点币种的最小货币单位记录（如美元/欧元为分、日元为元）。无数据时为 null。 |
| `categories.{catId}.avgBuyBoxDeviation` | integer | 分类商品近 30 天 Buy Box 价格标准差；价格以对应 Amazon 站点币种的最小货币单位记录（如美元/欧元为分、日元为元）。无数据时为 null。 |
| `categories.{catId}.avgRating` | integer | 分类商品平均评分的 10 倍整数，例如 45 表示 4.5 星；无数据时为 null。 |
| `categories.{catId}.avgReviewCount` | integer | 分类商品平均评论数；无数据时为 null。 |
| `categories.{catId}.brandCount` | integer | 至少有一个商品归属该分类的不同品牌数量；无数据时为 null。 |
| `categories.{catId}.sellerCount` | integer | 至少有一个有效报价的不同卖家数量；无数据时为 null。 |
| `categories.{catId}.isFBAPercent` | number | 分类商品由 Amazon 履约（FBA）的百分比；无数据时为 null。 |
| `categories.{catId}.soldByAmazonPercent` | number | 分类商品由 Amazon 直接销售的百分比；无数据时为 null。 |
| `categories.{catId}.hasCouponPercent` | number | 分类商品存在有效优惠券的百分比；无数据时为 null。 |
| `categories.{catId}.avgOfferCountNew` | number | 分类商品新品报价的平均数量；无数据时为 null。 |
| `categories.{catId}.avgOfferCountUsed` | number | 分类商品二手报价的平均数量；无数据时为 null。 |
| `categories.{catId}.avgDeltaPercent30Amazon` | number | 近 30 天 Amazon 价格变化百分比。 |
| `categories.{catId}.avgDeltaPercent30BuyBox` | number | 近 30 天 Buy Box 价格变化百分比。 |
| `categories.{catId}.avgDeltaPercent90Amazon` | number | 近 90 天 Amazon 价格变化百分比。 |
| `categories.{catId}.avgDeltaPercent90BuyBox` | number | 近 90 天 Buy Box 价格变化百分比。 |
| `categories.{catId}.relatedCategories[]` | array | 相关分类 id 列表。 |
| `categories.{catId}.topBrands[]` | array | 头部品牌列表。 |
| `categories.{catId}.topSellers[]` | array | 头部卖家 id 列表。 |
| `categories.{catId}.topSellersAny[]` | array | 任意履约方式下的头部卖家 id 列表。 |
| `categories.{catId}.relatedSellerNames[]` | array | 相关卖家名称列表。 |
| `categories.{catId}.websiteDisplayGroup` | string | Amazon 页面展示分组。 |
| `categoryParents` | object | 父分类链对象；请求 parents=1 且有父级数据时返回。 |

## 使用要点

- 必填字段：`domain`, `category`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-category-lookup" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain":1,"parents":1,"category":"172282"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-08-05）。
