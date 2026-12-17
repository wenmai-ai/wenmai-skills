# Wenmai DAMAI 套件 API 参考

## 调用规范

- 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- 顶层 Skill 是索引目录，真正请求发到下表 7 个 `/wmapi/v1/damai/**` 端点。
- 认证：Header `secret-key: $WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`
- 凭据与充值：在 https://agent.wenmai-ai.com/app/account 获取 `secret-key`
- 市场编码：`MLM` 墨西哥、`MLB` 巴西、`MLA` 阿根廷、`MLC` 智利、`MCO` 哥伦比亚
- 稳卖积分：类目搜索、配额查询为 0；其余成功一次为 20。大麦 `available_points` 不是稳卖积分。

## 接口索引

| 子 Skill | 接口代码 | 请求地址 | 稳卖积分 | 详细契约 |
|---|---|---|---|---|
| 配额查询 | `damai_quota_status` | `/wmapi/v1/damai/quota-status` | 0 | [modules/quota-status/references/api.md](../modules/quota-status/references/api.md) |
| 类目搜索 | `damai_search_categories` | `/wmapi/v1/damai/search-categories` | 0 | [modules/search-categories/references/api.md](../modules/search-categories/references/api.md) |
| 商品搜索 | `damai_search_products` | `/wmapi/v1/damai/search-products` | 20 | [modules/search-products/references/api.md](../modules/search-products/references/api.md) |
| 行业概览 | `damai_industry_overview` | `/wmapi/v1/damai/industry-overview` | 20 | [modules/industry-overview/references/api.md](../modules/industry-overview/references/api.md) |
| 商品销量趋势 | `damai_product_sales_trend` | `/wmapi/v1/damai/product-sales-trend` | 20 | [modules/product-sales-trend/references/api.md](../modules/product-sales-trend/references/api.md) |
| 评论查询 | `damai_review_search` | `/wmapi/v1/damai/review-search` | 20 | [modules/review-search/references/api.md](../modules/review-search/references/api.md) |
| 商品图搜 | `damai_image_search` | `/wmapi/v1/damai/image-search` | 20 | [modules/image-search/references/api.md](../modules/image-search/references/api.md) |

每个子 Skill 的请求参数、响应字段、示例和 curl 写在对应模块的 `references/api.md`，不要在索引页发明字段。

## 错误处理

| 场景 | 处理建议 |
|---|---|
| 缺少 API Key | 先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要在文件、日志或对话中写入密钥。 |
| 余额或额度不足 | 前往 https://agent.wenmai-ai.com/app/account 充值。 |
| 参数错误 | 打开对应子 Skill 的 `references/api.md` 核对必填字段和市场编码。 |
| HTTP 或网关错误 | 保留状态码、`requestId` 和脱敏后的错误消息用于排查。 |

---

来源：Wenmai WMAPI 文档 https://all-api.wenmai-ai.com/wmapi/docs（访问日期：2026-11-11）。
