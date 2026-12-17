# Wenmai DAMAI damai_search_categories API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/search-categories`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`damai_search_categories`
- **脚本入口**：`modules/search-categories/scripts/search_categories.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `0`。大麦响应里的 `available_points` 是上游额度，不是稳卖积分。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `market_code` | string | 否 | 大写市场编码，默认 MLM。MLM=墨西哥，MLB=巴西，MLA=阿根廷，MLC=智利，MCO=哥伦比亚。 |
| `query` | string | 否 | 类目关键词，建议传品类词而不是具体型号。仅支持所选市场当地语言：MLB 使用葡萄牙语，MLM、MLA、MLC、MCO 使用西班牙语，不支持中文。 |
| `limit` | integer | 否 | 返回类目数量，默认 100，最大 100。 |

## 请求示例

```json
{
  "market_code": "MLM",
  "query": "guantes",
  "limit": 2
}
```

```bash
python3 modules/search-categories/scripts/search_categories.py '{"market_code": "MLM", "query": "guantes", "limit": 2}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `request_overview` | object | 请求摘要。 |
| `request_overview.market` | string | 实际查询市场。 |
| `request_overview.search_text` | string | 实际使用的类目关键词。 |
| `request_overview.page_size` | integer | 实际返回数量上限。 |
| `record_count` | integer | 本次返回类目数。 |
| `records` | array | 类目列表。 |
| `records[].taxonomy_code` | string | 类目 ID。 |
| `records[].taxonomy_name` | string | 类目名称。 |
| `records[].taxonomy_name_localized` | string | 本地化类目名称。 |
| `records[].taxonomy_depth` | integer | 类目层级。 |
| `records[].taxonomy_trail` | array | 类目路径。 |
| `records[].taxonomy_trail_localized` | array | 本地化类目路径。 |
| `records[].taxonomy_trail_english` | array | 英文类目路径。 |
| `records[].is_terminal_taxonomy` | boolean | 是否为叶子类目。 |
| `records[].orders_last_30_days` | integer | 近 30 天销量。无数据时为空。 |
| `records[].revenue_last_30_days` | number | 近 30 天交易额。无数据时为空。 |
| `records[].average_selling_price` | number | 平均售价。无数据时为空。 |
| `records[].merchant_count` | integer | 商家数。无数据时为空。 |
| `records[].active_listings_last_30_days` | integer | 近 30 天活跃商品数。无数据时为空。 |

## 使用要点

- 类目关键词只支持所选市场当地语言，不支持中文。MLB 用葡萄牙语，其余站点用西班牙语。此接口 Wenmai 积分为 0。
- 市场编码只允许 `MLM`, `MLB`, `MLA`, `MLC`, `MCO`。
- 顶层直接传业务字段，不要增加 `request` 包装层。
- 返回 `warnings` 时，在结果摘要中明确保留截断、部分失败或完整性警告。

## 错误处理

| 场景 | 处理建议 |
|---|---|
| 缺少 API Key | 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要在文件、日志或对话中写入密钥。 |
| 余额或额度不足 | 前往 https://agent.wenmai-ai.com/app/account 充值。 |
| 参数错误 | 检查必填字段、市场编码、分页范围和当地语言关键词。 |
| HTTP 或网关错误 | 保留状态码、`requestId` 和脱敏后的错误消息用于排查。 |

## curl 示例

```bash
curl -sS -X POST \
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/search-categories" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"market_code": "MLM", "query": "guantes", "limit": 2}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-11）。
