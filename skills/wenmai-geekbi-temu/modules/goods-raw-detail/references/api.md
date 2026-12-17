# Wenmai GEEKBI geekbi_temu_goods_raw_detail API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-goods-raw-detail`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`geekbi_temu_goods_raw_detail`
- **脚本入口**：`modules/goods-raw-detail/scripts/goods_raw_detail.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `91`。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `goodsId` | string | 是 | Temu 商品 ID。raw-detail 要求 1～32 位数字。格式 [0-9]{1,32} |

## 请求示例

```json
{
  "goodsId": "606320061173122"
}
```

```bash
python3 modules/goods-raw-detail/scripts/goods_raw_detail.py '{"goodsId": "606320061173122"}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `goodsId` | string | 平台商品 ID。 |
| `json` | object | Temu 前台商品详情页的原始 JSON 对象。官方 data schema；标准 API 落地后需用 /wmapi 校准。 |

## 使用要点

- goodsId 必填，须为 1～32 位数字。返回前台原始 JSON，费用高于普通详情。每次成功调用扣 91 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-goods-raw-detail" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"goodsId": "606320061173122"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-12）。
