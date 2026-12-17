# Wenmai GEEKBI Temu 套件 API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- 顶层 Skill 是索引目录，真正请求发到下表 10 个 `/wmapi/v1/geekbi/temu-**` 端点。
- 认证：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- 凭据与充值：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`
- 站点：优先传 `siteId`，美国站常见 `48`
- 稳卖积分：类目列表、站点列表为 1；搜索/详情为 19；原始详情、图搜为 91。

## 接口索引

| 子 Skill | 接口代码 | 请求地址 | 稳卖积分 | 详细契约 |
|---|---|---|---|---|
| Temu 站点列表 | `geekbi_temu_site_list` | `/wmapi/v1/geekbi/temu-site-list` | 1 | [modules/site-list/references/api.md](../modules/site-list/references/api.md) |
| Temu 类目列表 | `geekbi_temu_category_list` | `/wmapi/v1/geekbi/temu-category-list` | 1 | [modules/category-list/references/api.md](../modules/category-list/references/api.md) |
| Temu 类目搜索 | `geekbi_temu_category_search` | `/wmapi/v1/geekbi/temu-category-search` | 19 | [modules/category-search/references/api.md](../modules/category-search/references/api.md) |
| Temu 商品搜索 | `geekbi_temu_goods_search` | `/wmapi/v1/geekbi/temu-goods-search` | 19 | [modules/goods-search/references/api.md](../modules/goods-search/references/api.md) |
| Temu 商品详情 | `geekbi_temu_goods_detail` | `/wmapi/v1/geekbi/temu-goods-detail` | 19 | [modules/goods-detail/references/api.md](../modules/goods-detail/references/api.md) |
| Temu 关键词搜索 | `geekbi_temu_keyword_search` | `/wmapi/v1/geekbi/temu-keyword-search` | 19 | [modules/keyword-search/references/api.md](../modules/keyword-search/references/api.md) |
| Temu 店铺搜索 | `geekbi_temu_mall_search` | `/wmapi/v1/geekbi/temu-mall-search` | 19 | [modules/mall-search/references/api.md](../modules/mall-search/references/api.md) |
| Temu 评论搜索 | `geekbi_temu_review_search` | `/wmapi/v1/geekbi/temu-review-search` | 19 | [modules/review-search/references/api.md](../modules/review-search/references/api.md) |
| Temu 商品前台原始详情 | `geekbi_temu_goods_raw_detail` | `/wmapi/v1/geekbi/temu-goods-raw-detail` | 91 | [modules/goods-raw-detail/references/api.md](../modules/goods-raw-detail/references/api.md) |
| Temu 图搜同款 | `geekbi_temu_goods_search_image` | `/wmapi/v1/geekbi/temu-goods-search-image` | 91 | [modules/goods-search-image/references/api.md](../modules/goods-search-image/references/api.md) |

每个子 Skill 的请求参数、响应字段、示例和 curl 写在对应模块的 `references/api.md`，不要在索引页发明字段。

## 错误处理

| 场景 | 处理建议 |
|---|---|
| 缺少 API Key | 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要在文件、日志或对话中写入密钥。 |
| 余额或额度不足 | 前往 https://agent.wenmai-ai.com/app/account 充值。 |
| 参数错误 | 打开对应子 Skill 的 `references/api.md` 核对必填字段和站点 ID。 |
| HTTP 或网关错误 | 保留状态码、`requestId` 和脱敏后的错误消息用于排查。 |

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-12）。
