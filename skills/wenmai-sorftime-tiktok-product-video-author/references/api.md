# Wenmai Sorftime `tiktok_product_video_author` API 参考

产品带货达人。

## 调用规范

- **standard API 地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/tiktok-product-video-author`
- **请求方式**：POST，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`，兼容 `WENMAI_SECRET_KEY`
- **接口代码**：`tiktok_product_video_author`
- **脚本入口**：`scripts/tiktok_product_video_author.py`
- **API key 与充值**：https://agent.wenmai-ai.com/

## 请求参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `product_id` | String | 是 | 商品 ID。 |
| `site` | String；允许值："US"、"MY"、"PH"、"VN"、"TH"、"ID"、"GB"、"JP" | 是 | TikTok 站点。 实际调用必须明确指定。 |

## 请求示例

```json
{
  "product_id": "1732349647191642367",
  "site": "US"
}
```

## 响应结构

Wenmai 网关外层通常包含 `code`、`message`、`requestId`、`supplier`、`apiCode` 和 `data`。下表忠实保留源文档列出的业务字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `data[].author_avatar` | String | 达人头像 URL。 |
| `data[].author_category` | String | 达人类目；无数据时返回 "未分类"。 |
| `data[].author_fans_count` | Integer | 达人粉丝数。 |
| `data[].author_id` | String | 达人 ID。 |
| `data[].author_like_count` | Integer | 达人累计获赞数。 |
| `data[].author_name` | String | 达人昵称。 |
| `data[].author_recent_30_day_fans_growth` | Integer | 达人近 30 天粉丝增量。 |
| `data[].author_recent_30_day_like_count` | Integer | 达人近 30 天获赞数。 |
| `data[].author_recent_30_day_video_count` | Integer | 达人近 30 天发布视频数。 |
| `data[].author_video_count` | Integer | 达人累计发布视频数。 |
| `data[].estimated_promo_sales` | Integer | 预估带货销量。 |
| `data[].estimated_promo_sales_amount` | Number | 预估带货销售额。 |
| `data[].like_interaction_rate` | Number | 点赞互动率（%）。 |
| `data[].likes` | Integer | 视频点赞数。 |
| `data[].product_id` | String | 关联商品 ID。 |
| `data[].publish_time` | String | 视频发布时间（yyyy-MM-dd）。 |
| `data[].review_count` | Integer | 评论数。 |
| `data[].review_interaction_rate` | Number | 评论互动率（%）。 |
| `data[].shares` | Integer | 分享数。 |
| `data[].tags` | Array | 视频话题标签数组。 |
| `data[].thumbnail` | String | 视频缩略图 URL。 |
| `data[].video_id` | String | 视频 ID。 |
| `data[].video_title` | String | 视频标题。 |
| `data[].views` | Integer | 播放数。 |


## 使用要点

- 变更说明（2026-10-28）：上游 `tiktok_product_video_author` 已移除，现经 `tiktok_video_search_from_name`（query_type=2）实现；达人统计改为随每条视频返回（`data[].author_*` 字段），原 `author_list`/`promo_author_count`/`promo_author_fans_count` 分布字段不再提供，如需达人总数请对结果按 `author_id` 去重统计。

- 必填字段：`product_id`, `site`。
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
  "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/sorftime/tiktok-product-video-author" \
  -H "secret-key: $WENMAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id":"1732349647191642367","site":"US"}'
```

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（来源日期：2026-07-27）。
