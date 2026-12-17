# Wenmai Keepa `keepa_browsing_deals` API 参考

浏览优惠商品。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-browsing-deals`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`keepa_browsing_deals`
- **脚本入口**：`scripts/keepa_browsing_deals.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `selection` | object | 是 | Keepa 优惠筛选对象；分页期间除 page 外应保持其余条件不变，缓存窗口为 120 秒。 |
| `selection.page` | integer | 是 | 结果页码，从 0 开始；每页最多 150 条，返回少于 150 条时停止翻页。 |
| `selection.domainId` | integer；可选值：1、2、3、4、5、6、8、9、10、11、12、13、14 | 是 | Amazon 站点 domain ID：1（美国站（amazon.com））、2（英国站（amazon.co.uk））、3（德国站（amazon.de））、4（法国站（amazon.fr））、5（日本站（amazon.co.jp））、6（加拿大站（amazon.ca））、8（意大利站（amazon.it））、9（西班牙站（amazon.es））、10（印度站（amazon.in））、11（墨西哥站（amazon.com.mx））、12（巴西站（amazon.com.br））、13（澳大利亚站（amazon.com.au））、14（荷兰站（amazon.nl））。 |
| `selection.priceTypes[]` | array<integer> | 是 | 仅允许一个 CSV 价格类型；可用于优惠查询的 CSV 类型下标为 0、1、2、3、5、6、7、8、9、10、19、20、21、22、23、24、25、26、27、32、33。 |
| `selection.deltaPercentRange[]` | array<number> | 否 | 当前值相对 dateRange 起点值的百分比变化范围；价格最小变化为 10%，销售排名最小变化为 80%。 |
| `selection.currentRange[]` | array<number> | 否 | 当前值范围；价格按站点币种最小货币单位传入，销售排名按原始名次传入。 |
| `selection.salesRankRange[]` | array<number> | 否 | 销售排名范围；上界 -1 表示不封顶，启用后会排除无销售排名的商品。 |
| `selection.includeCategories[]` | array<integer> | 否 | 只包含直接归属这些 Amazon 分类节点的商品；根分类会包含其子类。 |
| `selection.excludeCategories[]` | array<integer> | 否 | 排除直接归属这些 Amazon 分类节点的商品；根分类会排除其子类。 |
| `selection.sortType` | integer | 是 | 排序值：1（优惠发现时间，新到旧且不可反转）、2（绝对变化值，大到小）、3（销售排名，小到大）、4（百分比变化，大到小）；2、3、4 可用负值反转。 |
| `selection.dateRange` | integer | 否 | 变化时间窗口：0（最近 24 小时）、1（最近 7 天）、2（最近 31 天）、3（最近 90 天）。 |

## 请求示例

```json
{
  "selection": {
    "page": 0,
    "domainId": 1,
    "sortType": 4,
    "priceTypes": [
      0
    ],
    "deltaPercentRange": [
      20,
      100
    ]
  }
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `deals` | object | 优惠商品返回对象。 |
| `deals.categoryCount[]` | array<integer> | 各分类下命中的优惠商品数量，与 categoryIds、categoryNames 按数组下标对应。 |
| `deals.categoryIds[]` | array<integer> | 分类 ID 列表。 |
| `deals.categoryNames[]` | array<string> | 分类名称列表。 |
| `deals.dr[]` | array<object> | 优惠商品明细列表。 |
| `deals.dr[].asin` | string | 优惠商品 ASIN。 |
| `deals.dr[].title` | string | 优惠商品标题；少数情况下可能包含 HTML 标记。 |
| `deals.dr[].rootCat` | integer | 商品根分类节点 ID；未知时为 0 或 9223372036854775807。 |
| `deals.dr[].categories[]` | array<integer> | 商品直接归属的 Amazon 分类节点 ID 数组，可能为空。 |
| `deals.dr[].creationDate` | integer | Keepa 发现该优惠的时间。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `deals.dr[].lastUpdate` | integer | Keepa 最后更新该优惠信息的时间。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `deals.dr[].current[]` | array<number> | 按 CSV 类型下标排列的当前价格或排名；0（Amazon 价格）、1（Marketplace 新品最低价）、2（Marketplace 二手最低价）、3（销售排名）、4（标价）、5（收藏品最低价）、6（翻新商品最低价）、7（第三方新品 FBM 含运费最低价）、8（秒杀价）、9（Amazon Warehouse 价格）、10（第三方新品 FBA 最低价）、11（新品报价数）、12（二手报价数）、13（翻新报价数）、14（收藏品报价数）、15（offers 相关数据更新时间和抓取报价数）、16（商品评分（0 至 50，45 表示 4.5 星））、17（评论数）、18（新品 Buy Box 含运费价格）、19（二手 Like New 含运费价格）、20（二手 Very Good 含运费价格）、21（二手 Good 含运费价格）、22（二手 Acceptable 含运费价格）、23（收藏品 Like New 含运费价格）、24（收藏品 Very Good 含运费价格）、25（收藏品 Good 含运费价格）、26（收藏品 Acceptable 含运费价格）、27（翻新商品含运费价格）、28（eBay 新品含运费最低价）、29（eBay 二手含运费最低价）、30（Amazon Trade-In 回收价）、31（租赁价格）、32（二手 Buy Box 含运费价格）、33（Prime 专享新品最低价）、34（新品 FBA 报价数（含 Amazon））、35（新品 FBM 报价数）。价格以对应 Amazon 站点币种的最小货币单位记录（如美元/欧元为分、日元为元）。无报价时为 -1。 |
| `deals.dr[].currentSince[]` | array<integer> | 与 current[] 使用同一 CSV 类型下标；每项表示当前值开始生效的时间。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `deals.dr[].avg[]` | array<array<number>> | 各时间窗口的加权平均值；第一维使用 CSV 类型下标，第二维使用 0（48 小时）、1（7 天）、2（31 天）、3（90 天）窗口。价格使用站点币种最小货币单位。 |
| `deals.dr[].delta[]` | array<array<number>> | 当前值相对相应时间窗口平均值的绝对变化；第一维使用 CSV 类型下标，第二维使用优惠时间窗口下标，0 表示未变化或无法计算。 |
| `deals.dr[].deltaLast[]` | array<number> | 当前值相对上一条记录的绝对变化，按 CSV 类型下标排列；0 表示未变化或无法计算。 |
| `deals.dr[].deltaPercent[]` | array<array<number>> | 与 delta[] 对应的百分比变化，第一维使用 CSV 类型下标、第二维使用优惠时间窗口下标。 |
| `deals.dr[].backInStock[]` | array<boolean> | 各指标是否重新有货的状态数组。 |
| `deals.dr[].image[]` | array<integer> | 主图文件名的 US-ASCII 字符码数组；解码后拼接到 https://m.media-amazon.com/images/I/。 |
| `deals.dr[].dateIntervalIndex` | integer | 当前商品命中的时间区间索引。 |
| `deals.dr[].lightningStart` | integer | 秒杀开始时间，0 表示无秒杀。 |
| `deals.dr[].lightningEnd` | integer | 秒杀计划结束时间；非秒杀优惠为 0。采用 Keepa Time 分钟，即自 2011-01-01 00:00 UTC 起累计的分钟数。 |
| `deals.dr[].salesRankDrops30` | integer | 近 30 天销售排名下降次数。 |
| `deals.dr[].salesRankDrops90` | integer | 近 90 天销售排名下降次数。 |
| `deals.dr[].salesRankDrops180` | integer | 近 180 天销售排名下降次数。 |
| `deals.dr[].salesRankDrops365` | integer | 近 365 天销售排名下降次数。 |
| `deals.dr[].warehouseCondition` | integer | 最低价 Warehouse 报价成色：0（未知或非 Warehouse）、2（Used - Like New）、3（Used - Very Good）、4（Used - Good）、5（Used - Acceptable）。 |
| `deals.dr[].parentAsin` | string | 商品父体 ASIN；无父体时为空。 |
| `deals.drDateIndex[]` | array<integer> | 优惠结果日期索引数组，可能为空。 |
| `dealsCached` | boolean | 优惠结果是否来自缓存。 |

## 使用要点

- 必填字段：`selection`, `selection.page`, `selection.domainId`, `selection.priceTypes[]`, `selection.sortType`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-browsing-deals" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"selection":{"page":0,"domainId":1,"sortType":4,"priceTypes":[0],"deltaPercentRange":[20,100]}}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-08-05）。
