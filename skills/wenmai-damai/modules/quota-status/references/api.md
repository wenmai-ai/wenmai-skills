# Wenmai DAMAI damai_quota_status API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/quota-status`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`damai_quota_status`
- **脚本入口**：`modules/quota-status/scripts/quota_status.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `0`。大麦响应里的 `available_points` 是上游额度，不是稳卖积分。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| （无） | object | 否 | 无业务请求参数，传空对象 `{}`。 |

## 请求示例

```json
{}
```

```bash
python3 modules/quota-status/scripts/quota_status.py '{}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `customer_account_code` | integer | 当前调用方所属账号编码。 |
| `credit_policy` | object | 额度来源与套餐信息。 |
| `credit_policy.billing_source` | string | 当前计费来源。 |
| `credit_policy.plan_code` | string | 套餐编码。未开通套餐时为空。 |
| `credit_policy.plan_name` | string | 套餐名称。未开通套餐时为空。 |
| `plan_code` | string | 套餐编码。未开通套餐时为空。 |
| `plan_name` | string | 套餐名称。未开通套餐时为空。 |
| `quota_limit` | integer | 套餐总额度。未开通套餐时为空。 |
| `used_quota` | integer | 已使用额度。未开通套餐时为空。 |
| `credit_balance` | number | 当前可用请求额度。未开通套餐时为空。 |
| `quota_starts_at` | string | 当前额度周期开始时间。未开通套餐时为空。 |
| `quota_ends_at` | string | 当前额度周期结束时间。未开通套餐时为空。 |
| `available_points` | integer | 可用积分。 |
| `points_mode` | string | 积分模式。 |

## 使用要点

- 无业务请求参数，传 {}。返回的 available_points 是大麦上游额度，不是稳卖积分。此接口 Wenmai 积分为 0。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/damai/quota-status" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-11）。
