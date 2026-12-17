# Wenmai DAMAI damai_image_search API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/image-search`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`damai_image_search`
- **脚本入口**：`modules/image-search/scripts/image_search.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `20`。大麦响应里的 `available_points` 是上游额度，不是稳卖积分。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `market_code` | string | 否 | 大写市场编码，默认 MLM。MLM=墨西哥，MLB=巴西，MLA=阿根廷，MLC=智利，MCO=哥伦比亚。 |
| `token` | string | 否 | 图搜令牌。不传时使用上游默认令牌，传入则只覆盖本次请求。 |
| `image_url` | string | 条件必填 | 可直接访问的图片 URL。与 image_base64 至少提供一个。 |
| `image_base64` | string | 条件必填 | 图片 Base64 字符串。与 image_url 至少提供一个。 |
| `page` | integer | 否 | 页码，从 1 开始，默认 1。 |
| `limit` | integer | 否 | 返回数量，默认 50。 |

## 请求示例

```json
{
  "market_code": "MLM",
  "image_url": "https://http2.mlstatic.com/D_NQ_NP_752877-CBT98050360504_112025-O.webp",
  "page": 1,
  "limit": 2
}
```

```bash
python3 modules/image-search/scripts/image_search.py '{"market_code": "MLM", "image_url": "https://http2.mlstatic.com/D_NQ_NP_752877-CBT98050360504_112025-O.webp", "page": 1, "limit": 2}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `request_overview` | object | 请求摘要。 |
| `request_overview.market` | string | 实际查询市场。 |
| `request_overview.input_type` | string | 图片输入方式，例如 image_url。 |
| `request_overview.page_number` | integer | 当前页码。 |
| `request_overview.page_size` | integer | 当前页数量。 |
| `provider_status` | string | 图搜处理状态。 |
| `display_message` | string | 图搜提示。无提示时为空。 |
| `record_count` | integer | 相似商品返回数量。 |
| `product_code` | array | 相似商品 ID 列表。 |

## 使用要点

- image_url 与 image_base64 至少提供一个。图搜可能接近 60 秒，默认超时 120 秒。每次成功调用扣 20 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/image-search" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"market_code": "MLM", "image_url": "https://http2.mlstatic.com/D_NQ_NP_752877-CBT98050360504_112025-O.webp", "page": 1, "limit": 2}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-11）。
