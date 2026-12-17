# Wenmai Keepa 商品筛选器 API 参考

## 调用规范

- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-product-finder`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`；secret-key 在 https://agent.wenmai-ai.com/app/account 的个人中心获取，充值也在同一入口完成。
- **接口编码**：`keepa_product_finder`
- **脚本入口**：`scripts/keepa_product_detail.py`，脚本参数即标准 API POST Body JSON

### 运行时覆盖

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `WENMAI_API_ORIGIN` | Wenmai API 地址 | `https://all-api.wenmai-ai.com` |
| `WENMAI_API_BASE_PATH` | 标准 API Base Path | `/wmapi/v1` |
| `WENMAI_API_TIMEOUT` | HTTP 超时时间，单位秒 | `120` |

## 请求参数

POST Body（JSON）：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `domain` | integer | 是 | Amazon 站点 domain id。可选值：`1`、`2`、`3`、`4`、`5`、`6`、`8`、`9`、`10`、`11`；默认建议美国站用 `1`。 |
| `selection` | object | 是 | Keepa Product Finder 筛选条件对象；分页、排序、商品类型和其他筛选字段都放在此对象内。 |
| `selection.page` | integer | 否 | 页码，从 `0` 开始；示例 `0`。 |
| `selection.perPage` | integer | 否 | 每页数量；文档示例为 `50`。 |
| `selection.sort` | array | 否 | 排序规则数组；每项形如 `[字段名, 排序方向]`，示例 `[["current_SALES", "asc"]]`。 |
| `selection.productType` | array<integer> | 否 | 商品类型数组；文档示例为 `[0]`。 |
| `selection.current_SALES_lte` | number | 否 | 当前销量排名上限筛选；文档示例为 `1000`。这是 Product Finder 动态筛选字段的示例。 |

`selection` 可包含 Keepa Product Finder 支持的其他动态筛选字段。WMAPI 文档未列出完整字段枚举；应使用用户明确提供或已确认的 Keepa 字段名，不要猜测字段。

## 请求示例

脚本入参示例：

```json
{
  "domain": 1,
  "selection": {
    "page": 0,
    "sort": [["current_SALES", "asc"]],
    "perPage": 50,
    "productType": [0],
    "current_SALES_lte": 1000
  }
}
```


## 响应结构

Wenmai 标准 API 返回统一响应。成功时 `code` 为 `OK`，业务数据位于 `data`；失败时 `data` 通常为 `null`，错误信息位于 `message`。

| 字段 | 类型 | 说明 |
|------|------|------|
| `data.asinList[]` | array<string> | 匹配筛选条件的 Amazon ASIN 列表。 |
| `data.totalResults` | integer | 匹配结果总数。 |


## 使用要点

- `selection.page` 从 `0` 开始，不是从 `1` 开始。
- 接口只返回候选 ASIN 与结果总数；如需商品详情，需再调用相应的商品数据接口。
- `sort` 是二维数组，例如 `[["current_SALES", "asc"]]`，不要压平成字符串。

## 错误处理

| 场景 | 处理建议 |
|------|----------|
| 缺少 API Key | 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要在文件、日志或对话中写入密钥。 |
| 余额或额度不足 | 到 https://agent.wenmai-ai.com/app/account 的个人中心充值后重试。 |
| 参数错误 | 按上方请求参数表修正枚举值、日期格式、分页范围或必填字段。 |
| 非 OK 响应 | 读取响应 `message` 与 `requestId`，按接口文档或联系网关排查。 |

## curl 示例

```bash
curl -sS -X POST \
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/keepa/keepa-product-finder" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": 1, "selection": {"page": 0, "sort": [["current_SALES", "asc"]], "perPage": 50, "productType": [0], "current_SALES_lte": 1000}}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs。
