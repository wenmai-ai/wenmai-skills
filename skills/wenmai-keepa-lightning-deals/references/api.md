# Wenmai Keepa `keepa_lightning_deals` API 参考

查询秒杀优惠。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-lightning-deals`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`keepa_lightning_deals`
- **脚本入口**：`scripts/keepa_lightning_deals.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `domain` | integer；可选值：1、2、3、4、5、6、8、9、10、11、12、13、14 | 是 | Amazon 站点 domain ID：1（美国站（amazon.com））、2（英国站（amazon.co.uk））、3（德国站（amazon.de））、4（法国站（amazon.fr））、5（日本站（amazon.co.jp））、6（加拿大站（amazon.ca））、8（意大利站（amazon.it））、9（西班牙站（amazon.es））、10（印度站（amazon.in））、11（墨西哥站（amazon.com.mx））、12（巴西站（amazon.com.br））、13（澳大利亚站（amazon.com.au））、14（荷兰站（amazon.nl））。 |
| `asin` | string | 否 | 可选 ASIN；传入后只查询该商品的秒杀信息。 |

## 请求示例

```json
{
  "asin": "B08GHW4TBS",
  "domain": 1
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `deals[]` | array | 优惠商品列表；当前样例可为空。 |
| `dealsCached` | integer/boolean | 优惠结果是否来自缓存或缓存状态。 |
| `deals[].asin` | string | 优惠商品 ASIN。 |
| `deals[].title` | string | 商品标题。 |
| `deals[].current` | array/object | 当前价格或指标。 |
| `deals[].avg` | array/object | 平均价格或指标。 |
| `deals[].delta` | array/object | 价格变化值。 |
| `deals[].deltaPercent` | array/object | 价格变化百分比。 |
| `deals[].domainId` | integer | Amazon 站点 domain id。 |
| `deals[].image` | string | 商品图片。 |
| `deals[].isLowest` | boolean | 是否为低价状态。 |
| `deals[].lightningStart` | integer | 秒杀开始时间。 |
| `deals[].lightningEnd` | integer | 秒杀结束时间。 |

## 使用要点

- 必填字段：`domain`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-lightning-deals" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin":"B08GHW4TBS","domain":1}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-08-05）。
