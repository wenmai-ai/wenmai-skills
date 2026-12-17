# Wenmai GEEKBI geekbi_temu_review_search API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-review-search`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`geekbi_temu_review_search`
- **脚本入口**：`modules/review-search/scripts/review_search.py`
- **凭据与充值**：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`，额度不足时在同一入口充值
- **稳卖积分**：成功时 `costCredit` 为 `19`。

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `mode` | string | 否 | 分页模式：page（默认）或 cursor。可选值：page、cursor；格式 page\ |
| `cursor` | string | 否 | 上一页返回的分页游标，cursor 模式使用 |
| `goodsId` | string | 是 | Temu 商品 ID。raw-detail 要求 1～32 位数字 |
| `regionId` | integer | 否 | 地区 ID。商品详情官方默认 211；站点请优先传 siteId |
| `skuId` | string | 否 | SKU ID |
| `scoreMin` | integer | 否 | 评分最小值。取值 1～5 |
| `scoreMax` | integer | 否 | 评分最大值。取值 1～5 |
| `helpfulMin` | integer | 否 | 有用数最小值 |
| `helpfulMax` | integer | 否 | 有用数最大值 |
| `commentTimeMin` | string | 否 | 评论时间最小值 |
| `commentTimeMax` | string | 否 | 评论时间最大值 |
| `sort` | string | 否 | 排序字段，取值因接口而异，常见 totalSold、monthSold、dsr、mallSold。格式 commentTime\ |
| `order` | string | 否 | 排序方向：asc 或 desc（默认 desc）。可选值：asc、desc；格式 (?i)asc\ |
| `page` | integer | 是 | 页码，从 1 开始。page 模式必填；cursor 模式保持 page=1 |
| `size` | integer | 是 | 每页数量，1～200。取值 1～200 |
| `siteId` | integer | 否 | Temu 站点 ID，官方默认 48（美国站）。默认 48 |

## 请求示例

```json
{
  "goodsId": "606320061173122",
  "siteId": 48,
  "page": 1,
  "size": 10,
  "order": "desc"
}
```

```bash
python3 modules/review-search/scripts/review_search.py '{"goodsId": "606320061173122", "siteId": 48, "page": 1, "size": 10, "order": "desc"}'
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode`、`costCredit` 和 `data`；下表描述文档所列业务数据字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `total` | integer | 符合条件的总记录数；游标模式不返回。官方 data schema；标准 API 落地后需用 /wmapi 校准。 |
| `list[]` | array<object> | 评论搜索结果对象列表。 |
| `list[].id` | string | 数据记录 ID；区别于平台商品、类目或店铺 ID。 |
| `list[].reviewId` | string | 平台评论 ID。 |
| `list[].comment` | string | 评论内容。 |
| `list[].score` | integer | 评分。 |
| `list[].goodsId` | string | 平台商品 ID。 |
| `list[].skuId` | string | 商品规格 SKU ID。 |
| `list[].specs` | string | 商品规格描述。 |
| `list[].pictures` | array<string> | 图片地址列表。 |
| `list[].video` | string | 视频地址。 |
| `list[].helpful` | integer | 评论获得的有用票数。 |
| `list[].commentTime` | string | 评论发表时间。 |
| `list[].createTime` | string | 记录创建时间。 |
| `list[].siteId` | integer | 平台站点 ID。 |
| `cursor` | string | 下一页游标；无后续数据时可能为空 |
| `hasMore` | boolean | 是否还有下一页 |

## 使用要点

- goodsId、page、size 必填。每次成功调用扣 19 稳卖积分。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/geekbi/temu-review-search" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"goodsId": "606320061173122", "siteId": 48, "page": 1, "size": 10, "order": "desc"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-12）。
