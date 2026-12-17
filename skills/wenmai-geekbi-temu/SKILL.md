---
name: wenmai-geekbi-temu
description: "GeekBI Temu 标准 API 套件。一个顶层 Skill 索引 10 个子 Skill：站点列表、类目列表、类目搜索、商品搜索、商品详情、关键词搜索、店铺搜索、评论搜索、商品前台原始详情、图搜同款。类目列表和站点列表每次成功 1 积分，搜索/详情类 19 积分，原始详情和图搜 91 积分。当用户需要 Temu 选品、类目、站点、商品、关键词、店铺、评论、图搜，或提到 GeekBI / Temu 数据时使用；即使用户未明确提及 GeekBI，只要任务需要该数据源也应触发本套件，再按索引只调用所需子 Skill。"
metadata:
  author: wenmai-ai
  version: "1.0.0"
  short-description: 查 Temu 站点、类目、商品、店铺、评论和图搜同款；按需只调需要的接口
---

# GeekBI Temu 选品套件

## Overview

这是 GeekBI Temu 的**索引 Skill**。官方包和 Polaris 都只安装这一个顶层 Skill；整个 ZIP 里只能有这一份 `SKILL.md`。
10 个接口的完整契约放在 `modules/<name>/MODULE.md`，不作为独立 Skill 安装，也不要 `load_skill(wenmai-geekbi-temu-xxx)`。

先加载 `$wenmai-geekbi-temu`，再按用户目标只阅读并调用需要的子模块。用户要图搜就打图搜，要原始详情就打原始详情；不要因为套件有 10 个接口就全打一遍。

- Platform: Temu
- Provider: GeekBI
- Auth: Header `secret-key: $WENMAI_API_KEY`
- 总契约: [`references/api.md`](references/api.md)

## 子 Skill 索引

| 场景 | 子 Skill | Endpoint | 稳卖积分 | 脚本 |
|---|---|---|---|---|
| Temu 站点列表 | [`modules/site-list`](modules/site-list/MODULE.md) | `POST /wmapi/v1/geekbi/temu-site-list` | 1 | `modules/site-list/scripts/site_list.py` |
| Temu 类目列表 | [`modules/category-list`](modules/category-list/MODULE.md) | `POST /wmapi/v1/geekbi/temu-category-list` | 1 | `modules/category-list/scripts/category_list.py` |
| Temu 类目搜索 | [`modules/category-search`](modules/category-search/MODULE.md) | `POST /wmapi/v1/geekbi/temu-category-search` | 19 | `modules/category-search/scripts/category_search.py` |
| Temu 商品搜索 | [`modules/goods-search`](modules/goods-search/MODULE.md) | `POST /wmapi/v1/geekbi/temu-goods-search` | 19 | `modules/goods-search/scripts/goods_search.py` |
| Temu 商品详情 | [`modules/goods-detail`](modules/goods-detail/MODULE.md) | `POST /wmapi/v1/geekbi/temu-goods-detail` | 19 | `modules/goods-detail/scripts/goods_detail.py` |
| Temu 关键词搜索 | [`modules/keyword-search`](modules/keyword-search/MODULE.md) | `POST /wmapi/v1/geekbi/temu-keyword-search` | 19 | `modules/keyword-search/scripts/keyword_search.py` |
| Temu 店铺搜索 | [`modules/mall-search`](modules/mall-search/MODULE.md) | `POST /wmapi/v1/geekbi/temu-mall-search` | 19 | `modules/mall-search/scripts/mall_search.py` |
| Temu 评论搜索 | [`modules/review-search`](modules/review-search/MODULE.md) | `POST /wmapi/v1/geekbi/temu-review-search` | 19 | `modules/review-search/scripts/review_search.py` |
| Temu 商品前台原始详情 | [`modules/goods-raw-detail`](modules/goods-raw-detail/MODULE.md) | `POST /wmapi/v1/geekbi/temu-goods-raw-detail` | 91 | `modules/goods-raw-detail/scripts/goods_raw_detail.py` |
| Temu 图搜同款 | [`modules/goods-search-image`](modules/goods-search-image/MODULE.md) | `POST /wmapi/v1/geekbi/temu-goods-search-image` | 91 | `modules/goods-search-image/scripts/goods_search_image.py` |

## 怎么选

1. 还不知道站点：先跑 `site-list`（1 积分）。美国站常见 `siteId=48`。
2. 查类目树：跑 `category-list`，`parentCatId=0` 拿一级，再按返回的 `catId` 往下钻（1 积分）。
3. 按关键词搜类目：用 `category-search`（19 积分），`page` 与 `size` 必填。
4. 搜商品：用 `goods-search`（19 积分）。有类目 ID 时带 `catIds`。
5. 已有 `goodsId`：普通详情用 `goods-detail`（19）；口碑用 `review-search`（19）；要前台原始 JSON 用 `goods-raw-detail`（91）。
6. 搜关键词或店铺：用 `keyword-search` / `mall-search`（19 积分）。
7. 用户给了图片或要图搜同款：用 `goods-search-image`（91 积分），`file` 传 https URL、data URI 或 base64。

按用户当前问题选接口。缺站点/类目时可以先跑 1 积分接口补齐 ID；用户已经给出商品 ID、图片或关键词时，直接打对应接口，不要因为费用高就替用户跳过。

## Workflow

1. 从用户问题映射到上表中的 1 个子 Skill；链路任务按「站点/类目 → 商品 → 详情/评论/关键词/店铺/图搜」展开，仍只调用当前步骤需要的接口。
2. 阅读对应 `modules/<name>/MODULE.md` 和 `modules/<name>/references/api.md`，不要凭记忆补字段；子模块不是独立 Skill。
3. 在套件根目录运行该子 Skill 脚本，保留原始 JSON。
4. 检查 `code`、`requestId`、`costCredit`；类目/站点列表成功应为 1，搜索/详情应为 19，原始详情/图搜应为 91。
5. 摘要必须能追溯到响应字段；缺失就写缺失。

## How To Run

调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接用于调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才请参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 获取 `secret-key`，并在本机配置环境变量。不得在未检查环境变量的情况下声称缺少 API Key。Wenmai 个人中心为 https://agent.wenmai-ai.com/；额度或余额不足时，按该指南完成充值。

在套件根目录 `Skills/wenmai-geekbi-temu/` 执行：

```bash
export WENMAI_API_KEY="replace-with-real-wenmai-api-key"
# Temu 站点列表
python3 modules/site-list/scripts/site_list.py '{}'
# Temu 类目列表
python3 modules/category-list/scripts/category_list.py '{"parentCatId": 0}'
# Temu 类目搜索
python3 modules/category-search/scripts/category_search.py '{"keyword": "clothing", "siteId": 48, "catLevel": 2, "page": 1, "size": 20, "sort": "totalSold", "order": "desc"}'
# Temu 商品搜索
python3 modules/goods-search/scripts/goods_search.py '{"keyword": "phone", "siteId": 48, "page": 1, "size": 10, "sort": "monthSold", "order": "desc"}'
# Temu 商品详情
python3 modules/goods-detail/scripts/goods_detail.py '{"goodsId": "606320061173122", "regionId": 211}'
# Temu 关键词搜索
python3 modules/keyword-search/scripts/keyword_search.py '{"keyword": "phone case", "siteId": 48, "page": 1, "size": 20, "sort": "totalSold", "order": "desc"}'
# Temu 店铺搜索
python3 modules/mall-search/scripts/mall_search.py '{"keyword": "phone", "siteId": 48, "page": 1, "size": 20, "sort": "mallSold", "order": "desc"}'
# Temu 评论搜索
python3 modules/review-search/scripts/review_search.py '{"goodsId": "606320061173122", "siteId": 48, "page": 1, "size": 10, "order": "desc"}'
# Temu 商品前台原始详情
python3 modules/goods-raw-detail/scripts/goods_raw_detail.py '{"goodsId": "606320061173122"}'
# Temu 图搜同款
python3 modules/goods-search-image/scripts/goods_search_image.py '{"file": "https://img.kwcdn.com/product/fancy/762b5d59-7ac8-4b46-a0b7-0de05c5e0c9f.jpg", "siteId": 48, "page": 1, "size": 10}'
```

脚本将 Wenmai API 原始响应输出为格式化 JSON。不得把 API Key 写入文件、日志或回答。

## Request Rules

- 顶层直接传业务字段，不要增加 `request` 包装层。
- 站点请优先传 `siteId`；美国站常见 `48`。
- 每个子 Skill 的必填字段、分页和枚举以该模块 `references/api.md` 为准。
- 只发送当前子 Skill 文档里的字段，不把其他接口的筛选混进去。

## Response Rules

- 先报告 `code`、`requestId` 和 `costCredit`。
- 所有摘要值必须能追溯到原始响应字段；缺失字段标记为缺失，不估算、推断或补造。
- 长列表先汇总再按需展开；存在 `warnings` 时原样保留。

## Error Handling

- 调用前先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`；仅当两个环境变量都未获取到时，才提示用户在本机配置。不得在未检查环境变量的情况下声称缺少 API Key，也不要要求用户在对话中粘贴密钥。
- 参数错误时，对照对应子 Skill 的 `references/api.md` 检查必填字段、站点 ID 和分页。
- HTTP、网络、超时、网关错误、`error`、非 `OK` 状态或非 JSON 响应发生时，报告脱敏后的状态码、消息、`requestId` 和 `warnings`，不要把异常或部分数据当作成功。
- 额度或余额不足时，引导用户参考上述使用指南完成充值；不要反复重试或绕过上游限制。
