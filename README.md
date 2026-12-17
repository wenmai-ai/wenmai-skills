# Wenmai Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Open%20Standard-orange)](https://agentskills.io)
[![Skills](https://img.shields.io/badge/skills-192-brightgreen)](#skills-catalog)
[![npm](https://img.shields.io/npm/v/%40wenmai-ai%2Fwenmai-skills.svg)](https://www.npmjs.com/package/@wenmai-ai/wenmai-skills)

**Wenmai Skills** 是面向跨境电商的数据型 AI Skill 集合，提供 192 个 API 驱动的 Skill，覆盖多平台商品与内容采集、Amazon 评论、YY数据、FastMoss、JIIMORE、Keepa、卖家精灵（SellerSprite V2）、SIF、Sorftime、ScrapeCreators、大麦数据（Damai）、GeekBI、Onebound 及稳卖自有数据能力。

本仓库遵循 [Agent Skills](https://agentskills.io) 开放标准，可用于稳卖 Agent、Codex、Claude Code、Cursor、GitHub Copilot 等支持 Agent Skills 的 AI 编程与智能体平台。

---

## Installation

请先安装 [Node.js](https://nodejs.org/)，Node.js 会同时提供 `npx`。

### Install all skills

使用交互式安装器选择目标 Agent 和安装方式：

```bash
npx skills add wenmai-ai/wenmai-skills
```

### Install specific skills

```bash
npx skills add wenmai-ai/wenmai-skills --skill wenmai-sif-asin-keywords wenmai-yy-review-monitor
```

### List available skills

```bash
npx skills add wenmai-ai/wenmai-skills --list
```

### Install for a specific agent

```bash
npx skills add wenmai-ai/wenmai-skills --agent wenmai-agent
npx skills add wenmai-ai/wenmai-skills --agent codex
npx skills add wenmai-ai/wenmai-skills --agent claude-code
npx skills add wenmai-ai/wenmai-skills --agent cursor
```

### Install the npm package

`@wenmai-ai/wenmai-skills` 是包含全部 Skills 的 npm 聚合包：

```bash
npm install @wenmai-ai/wenmai-skills
```

npm 会把完整集合下载到 `node_modules/@wenmai-ai/wenmai-skills`，但不会自动注册到 Agent。可以继续使用 Skills CLI 从本地包中安装指定 Skill：

```bash
npx skills add ./node_modules/@wenmai-ai/wenmai-skills \
  --skill wenmai-sif-asin-keywords \
  -g -a codex -y
```

### Install for Wenmai Agent

安装器要求显式指定目标 Agent；不传 `--agent` 时不会执行安装。

更新最新的版本的Wenmai Agent。

安装全部 Skills：

```bash
npx @wenmai-ai/wenmai-skills install --agent wenmai-agent
```

安装单个 Skill：

```bash
npx @wenmai-ai/wenmai-skills install wenmai-sif-asin-keywords --agent wenmai-agent
```

更新已经安装的 Skills：

```bash
npx @wenmai-ai/wenmai-skills install --agent wenmai-agent --force
```

安装器只更新当前包提供的 Skill，不会自动卸载本地已安装的下架 Skill。

安装器会自动识别系统并使用以下目录：

- macOS：`~/Library/Application Support/Wenmai Agent/wenmai-cli/skills`
- Windows：`%APPDATA%\wenmaiAgent\wenmai-cli\skills`

### Install for Codex with the npm package

安装全部 Skills：

```bash
npx @wenmai-ai/wenmai-skills install --agent codex
```

安装单个 Skill：

```bash
npx @wenmai-ai/wenmai-skills install wenmai-sif-asin-keywords --agent codex
```

默认安装目录为 `${CODEX_HOME:-~/.codex}/skills`。

## Setup

所有 Skills 通过稳卖网关获取数据，包含标准 API 和 MCP 接口。使用前请配置 API Key：

1. 参考[稳卖 Skills 使用指南](https://skill.wenmai-ai.com/wenmaiskills/use_guide.html)获取 `secret-key`。
2. 设置环境变量：

   ```bash
   export WENMAI_API_KEY=sk-...
   ```

也可使用兼容变量 `WENMAI_SECRET_KEY`。每个 Skill 的完整参数、响应字段和调用示例见其 `references/api.md`。

## Skills Catalog

以下按数据源列出当前 192 个可独立安装的 Skill，集合型 Skill 的子模块随整包安装，不重复计数。

2026 年 12 月 17 日同步了稳卖数据能力矩阵（`wenmai-skill`，`96555f3`，2026 年 12 月 15 日快照）展示的 192 个 Skill 包，内容来自 `wenmai-ai-skills`（`ba4b79e`）。仅提供该矩阵展示的顶层 Skill，未展示的旧 Skill 不再随本仓库及 npm 包分发。

### ScrapeCreators 社媒采集

| Skill | Description |
| --- | --- |
| `wenmai-scrapecreators-facebook` | Facebook 主页、帖子、群组、Marketplace、活动与广告库调研套件 |
| `wenmai-scrapecreators-instagram` | Instagram 账号、帖子、Reels、故事精选与评论调研套件 |
| `wenmai-scrapecreators-reddit` | Reddit 社群、帖子、评论、搜索与视频字幕调研套件 |
| `wenmai-scrapecreators-tiktok` | TikTok 达人、视频、评论、粉丝、直播与音乐调研套件 |
| `wenmai-scrapecreators-twitter` | Twitter / X 帖子搜索、账号、推文、视频转写与社群调研套件 |
| `wenmai-scrapecreators-youtube` | YouTube 频道、视频、字幕、评论、Shorts 与播放列表调研套件 |

### Keepa

| Skill | Description |
| --- | --- |
| `wenmai-keepa-best-sellers` | Amazon 平台：查询分类畅销榜 |
| `wenmai-keepa-browsing-deals` | Amazon 平台：浏览优惠商品 |
| `wenmai-keepa-category-lookup` | Amazon 平台：查询分类详情 |
| `wenmai-keepa-category-search` | Amazon 平台：搜索分类 |
| `wenmai-keepa-graph-image` | Amazon 平台：生成价格历史图 |
| `wenmai-keepa-lightning-deals` | Amazon 平台：查询秒杀优惠 |
| `wenmai-keepa-product-detail` | Amazon 平台：Product Finder 商品筛选，建立候选 ASIN 池 |
| `wenmai-keepa-product-history` | Amazon 平台：查询价格、BSR、Buy Box、评分与评论等历史走势 |
| `wenmai-keepa-product-search` | Amazon 平台：按关键词搜索 Keepa 商品池 |
| `wenmai-keepa-seller-info` | Amazon 平台：查询卖家信息 |
| `wenmai-keepa-top-sellers` | Amazon 平台：查询头部卖家 |

### 大麦数据（Damai）与 GeekBI

| Skill | Description |
| --- | --- |
| `wenmai-damai` | 美客多（Mercado Libre）套件：配额、类目、商品、行业概览、销量趋势、评论和图搜，共 7 个子模块 |
| `wenmai-geekbi-temu` | Temu 选品套件：站点、类目、商品、详情、关键词、店铺、评论、原始详情和图搜，共 10 个子模块 |

### Onebound 1688

| Skill | Description |
| --- | --- |
| `wenmai-onebound-1688-item-get` | 按商品 ID 查询商品详情、价格、批发/代发、库存、SKU、卖家及成交信息 |
| `wenmai-onebound-1688-item-review` | 按商品 ID 与卖家身份查询评论、回复、时间、规格和评分 |
| `wenmai-onebound-1688-item-search` | 按关键词、价格、类目、卖家、属性、图片等条件搜索商品 |

### 稳卖自有能力

| Skill | Description |
| --- | --- |
| `wenmai-patent-inspect` | 根据 Amazon Listing 标题与五点卖点快速初筛专利风险（仅供参考） |
| `wenmai-usage-ai-analysis` | 面向获授权企业管理员的非内容型用量统计、趋势与成员排行分析 |

### YY数据

| Skill | Description |
| --- | --- |
| `wenmai-yy-review-monitor` | Amazon 平台：按 1 个 ASIN 异步抓取最新评论（每页 10 条，1～10 页），可区分变体，并查询任务进度与抓取次数 |

### JIIMORE

| Skill | Description |
| --- | --- |
| `wenmai-jiimore-expand-aba-keywords-by-keyword` | Amazon 平台：按种子关键词扩展 Amazon ABA 关键词 |
| `wenmai-jiimore-find-aba-asins-by-keyword` | Amazon 平台：按关键词查询 ABA 关联商品与 ASIN |
| `wenmai-jiimore-find-asins-batch` | Amazon 平台：批量查询 Amazon ASIN 摘要信息 |
| `wenmai-jiimore-find-asins-by-keyword` | Amazon 平台：按关键词搜索 Amazon 商品与 ASIN |
| `wenmai-jiimore-find-niches-by-asin` | Amazon 平台：按 ASIN 查找所属或相关细分市场 |
| `wenmai-jiimore-find-niches-by-keyword` | Amazon 平台：按关键词查找相关细分市场 |
| `wenmai-jiimore-find-same-niche-asins` | Amazon 平台：查询与指定 ASIN 同细分市场的商品 |
| `wenmai-jiimore-find-similar-asins` | Amazon 平台：基于 ABA 关系查询相似 ASIN |
| `wenmai-jiimore-get-asin-details` | Amazon 平台：查询一个或多个 Amazon ASIN 的商品详情 |
| `wenmai-jiimore-get-keyword-rankings` | Amazon 平台：反查 ASIN 的关联关键词与排名 |
| `wenmai-jiimore-get-niche-asins` | Amazon 平台：查询指定细分市场中的商品与 ASIN |
| `wenmai-jiimore-get-niche-details` | Amazon 平台：查询 Amazon 细分市场详情与指标 |
| `wenmai-jiimore-get-niche-keywords` | Amazon 平台：查询指定细分市场的关键词池 |
| `wenmai-jiimore-search-aba-keywords` | Amazon 平台：按 ASIN 查询 ABA 关键词 |
| `wenmai-jiimore-search-keywords-batch` | Amazon 平台：批量查询 Amazon 关键词指标 |
| `wenmai-jiimore-search-keywords-by-asin` | Amazon 平台：按 ASIN 查询关联关键词 |
| `wenmai-jiimore-search-keywords-by-keyword` | Amazon 平台：围绕种子词扩展 Amazon 相关关键词 |

### SellerSprite（卖家精灵）

卖家精灵 V1 原子 Skill 已从本仓库下架。请使用 [`wenmai-sellersprite`](skills/wenmai-sellersprite/SKILL.md)（V2），按查询任务选择对应模块。

| Skill | Description |
| --- | --- |
| `wenmai-sellersprite` | Amazon 平台：卖家精灵 V2 集合，28 个固定 MCP 工具覆盖商品、销量价格、类目、关键词与 ABA、广告和评论，模块按需读取 |

### SIF 搜索智能

| Skill | Description |
| --- | --- |
| `wenmai-sif-ads-get-ad-group-keyword-breakdown` | Amazon 平台：查询单个广告组在指定周的关键词明细，包含每个关键词的流量占比以及该关键词在哪些 ASIN 上展示 |
| `wenmai-sif-ads-get-ad-group-traffic-trend` | Amazon 平台：查询单个广告组从创建至今的完整历史流量趋势，可附带用户选中窗口的上下文便于对比定位 |
| `wenmai-sif-ads-get-asin-ad-feature-profile` | Amazon 平台：ads_get_asin_ad_window_feature_profile 的兼容别名，执行逻辑完全相同 |
| `wenmai-sif-ads-get-asin-ad-historical-feature-profile` | Amazon 平台：基于 ASIN 的历史全量广告数据，生成长期广告特征画像，描述投放节奏、渠道组合、集中度和增长轨迹 |
| `wenmai-sif-ads-get-asin-ad-structure` | Amazon 平台：查询某 ASIN 的广告结构总览，统计历史全量范围内各广告类型的 campaign 数量 |
| `wenmai-sif-ads-get-asin-ad-traffic-trend` | Amazon 平台：查询某 ASIN 历史全量的广告流量趋势，按 SP/SB/SBV 三个渠道分别输出曝光量时序 |
| `wenmai-sif-ads-get-asin-ad-window-feature-profile` | Amazon 平台：基于 ASIN 广告数据，生成指定时间窗口内的广告特征画像，描述窗口期内的结构、集中度、投放节奏和稳定性 |
| `wenmai-sif-ads-get-asin-campaign-changes` | Amazon 平台：查询某 ASIN 在历史各周内新上线的 campaign 变更事件，即 campaign_created 事件列表 |
| `wenmai-sif-ads-get-asin-campaign-contribution-overview` | Amazon 平台：基于曝光得分，查询某 ASIN 在指定时间窗口内各 campaign 的贡献总览，按贡献从高到低排序 |
| `wenmai-sif-ads-get-campaign-contribution-breakdown` | Amazon 平台：查询某 campaign 在单个自然周内的贡献明细，支持按 keyword 或 ad_group 维度拆解 |
| `wenmai-sif-ads-get-campaign-structure` | Amazon 平台：查询单个 campaign 的历史广告组结构，列出该 campaign 下所有广告组的详情 |
| `wenmai-sif-ads-get-campaign-traffic-trend` | Amazon 平台：查询单个 campaign 从创建至今的全生命周期流量趋势，并附带广告组创建事件作为结构性上下文 |
| `wenmai-sif-analyze-traffic-anomaly` | Amazon 平台：所有流量变化分析的主入口工具 |
| `wenmai-sif-asin-keywords` | Amazon 平台：ASIN 反查关键词接口，用于获取流量关键词、自然排名、广告排名、关键词贡献变化、排名差距以及上升或下降关键词 |
| `wenmai-sif-asin-summary` | Amazon 平台：ASIN 流量概览接口，用于汇总 Listing 的自然与广告流量占比、SP／SB／SBV 渠道结构、推荐流量来源和整体流量健康度 |
| `wenmai-sif-keyword-overview` | Amazon 平台：关键词需求概览接口，用于查询搜索量历史、ABA 排名历史、Top 3 点击或转化集中度、市场需求规模和关键词趋势 |
| `wenmai-sif-keyword-traffic` | Amazon 平台：关键词流量与竞争分析接口，用于查看头部 ASIN 的流量份额、自然／SP／SB／SBV 占比、集中度、竞争位置和关键词机会 |
| `wenmai-sif-market-get-keyword-demand` | Amazon 平台：需求判断层——回答'这个词的需求处于什么生命周期阶段，是在增长、在萎缩还是只是季节性低谷，以及现在是进场、加速、收割还是收缩的时机' |
| `wenmai-sif-market-get-keyword-root-trend` | Amazon 平台：需求边界层——回答'这个词背后的整个市场有多大，买家需求是集中在精确词上，还是分散在大量长尾变体词里' |
| `wenmai-sif-ops-get-asin-sales-list` | Amazon 平台：以列表视图查询一个或多个 ASIN 的销量数据，返回各变体的销量、价格、属性及月度趋势迷你图 |
| `wenmai-sif-ops-get-asin-sales-trend` | Amazon 平台：查看 ASIN Listing 下各变体的月度销量历史趋势，用于分析销量走势和季节性规律 |
| `wenmai-sif-ops-get-asin-traffic-trend` | Amazon 平台：查看 ASIN 的流量趋势时间序列，按周期返回总流量分数及自然/广告渠道拆解 |
| `wenmai-sif-ops-get-asin-traffic-trend-detail` | Amazon 平台：查看 ASIN 在指定时间窗口内的关键词级流量明细，按关键词分页返回各渠道排名与分数拆解 |
| `wenmai-sif-ops-get-listing-keyword-distribution` | Amazon 平台：查看各变体的关键词数量分布，返回每个变体在自然流量、SP、SB、SBV 各渠道中覆盖的流量词数量 |
| `wenmai-sif-ops-get-listing-traffic-structure` | Amazon 平台：查看 Listing 内各变体的流量结构拆解，返回每个变体在自然流量、SP、SB、SBV 渠道中各自的分数与占比 |
| `wenmai-sif-ping` | Amazon 平台：检查 SIF 服务连通性 |
| `wenmai-sif-sif-catalog` | Amazon 平台：返回 SIF 可用接口的分类目录 |

### Sorftime

| Skill | Description |
| --- | --- |
| `wenmai-sorftime-ali1688-product-request` | 1688 平台产品详情查询 |
| `wenmai-sorftime-ali1688-product-search` | 1688 平台产品多维度搜索 |
| `wenmai-sorftime-ali1688-product-search-from-image` | 1688 平台以图搜产品 |
| `wenmai-sorftime-ali1688-product-variations` | 1688 平台产品SKU数据查询 |
| `wenmai-sorftime-ali1688-similar-product` | 1688 平台查询货源 |
| `wenmai-sorftime-category-keywords` | Amazon 平台：类目核心关键词 |
| `wenmai-sorftime-category-name-search` | Amazon 平台：类目名称搜索 |
| `wenmai-sorftime-category-report` | Amazon 平台：类目实时市场报告 |
| `wenmai-sorftime-category-report-from-history` | Amazon 平台：类目历史市场报告 |
| `wenmai-sorftime-category-search-from-product-name` | Amazon 平台：按产品名称搜类目 |
| `wenmai-sorftime-category-search-from-top-node` | Amazon 平台：查大类下的细分类目市场 |
| `wenmai-sorftime-category-tree` | Amazon 平台：类目树查询 |
| `wenmai-sorftime-category-trend` | Amazon 平台：类目市场趋势 |
| `wenmai-sorftime-change-favorite-keyword` | Amazon 平台：移动收藏关键词 |
| `wenmai-sorftime-competitor-product-keywords` | Amazon 平台：竞品关键词分析 |
| `wenmai-sorftime-del-favorite-keyword` | Amazon 平台：删除收藏关键词 |
| `wenmai-sorftime-favorite-keyword` | Amazon 平台：收藏关键词 |
| `wenmai-sorftime-get-favorite-keyword` | Amazon 平台：查询收藏关键词 |
| `wenmai-sorftime-get-favorite-keyword-dict` | Amazon 平台：查询收藏夹列表 |
| `wenmai-sorftime-keyword-detail` | Amazon 平台：关键词详情 |
| `wenmai-sorftime-keyword-extends` | Amazon 平台：查延伸关键词 |
| `wenmai-sorftime-keyword-list` | Amazon 平台：实时热搜关键词榜 |
| `wenmai-sorftime-keyword-list-from-history` | Amazon 平台：历史热搜关键词榜 |
| `wenmai-sorftime-keyword-search-results` | Amazon 平台：关键词搜索结果 |
| `wenmai-sorftime-keyword-trend` | Amazon 平台：关键词历史趋势 |
| `wenmai-sorftime-potential-product` | Amazon 平台：潜力产品搜索 |
| `wenmai-sorftime-product-customers-say` | Amazon 平台：总结产品评论 |
| `wenmai-sorftime-product-detail` | Amazon 平台：产品详情 |
| `wenmai-sorftime-product-ranking-trend-by-keyword` | Amazon 平台：产品关键词排名趋势 |
| `wenmai-sorftime-product-report` | Amazon 平台：产品分析报告 |
| `wenmai-sorftime-product-reviews` | Amazon 平台：产品评论 |
| `wenmai-sorftime-product-search` | Amazon 平台：选产品（实时） |
| `wenmai-sorftime-product-search-from-history` | Amazon 平台：选产品（历史） |
| `wenmai-sorftime-product-traffic-terms` | Amazon 平台：产品流量词反查 |
| `wenmai-sorftime-product-trend` | Amazon 平台：产品历史趋势 |
| `wenmai-sorftime-product-variations` | Amazon 平台：产品变体查询 |
| `wenmai-sorftime-search-categories-broadly` | Amazon 平台：细分类目（品类）市场 |
| `wenmai-sorftime-shopee-category-request` | Shopee 平台：类目Best Seller查询 |
| `wenmai-sorftime-shopee-category-search-from-name` | Shopee 平台：类目名称搜索 |
| `wenmai-sorftime-shopee-category-trend` | Shopee 平台：类目市场趋势 |
| `wenmai-sorftime-shopee-change-favorite-keyword` | Shopee 平台：移动收藏关键词 |
| `wenmai-sorftime-shopee-del-favorite-keyword` | Shopee 平台：删除收藏关键词 |
| `wenmai-sorftime-shopee-favorite-keyword` | Shopee 平台：收藏关键词 |
| `wenmai-sorftime-shopee-get-favorite-keyword` | Shopee 平台：查询收藏关键词 |
| `wenmai-sorftime-shopee-get-favorite-keyword-dict` | Shopee 平台：查询收藏夹列表 |
| `wenmai-sorftime-shopee-keyword-relation-results` | Shopee 平台：关键词关联产品 |
| `wenmai-sorftime-shopee-keyword-search` | Shopee 平台：热搜关键词榜单 |
| `wenmai-sorftime-shopee-product-request` | Shopee 平台：产品详情 |
| `wenmai-sorftime-shopee-product-search` | Shopee 平台：选产品 |
| `wenmai-sorftime-shopee-product-search-from-name` | Shopee 平台：按名称搜产品 |
| `wenmai-sorftime-shopee-product-trend` | Shopee 平台：产品历史趋势 |
| `wenmai-sorftime-shopee-shop-request` | Shopee 平台：店铺详情 |
| `wenmai-sorftime-similar-product-feature` | Amazon 平台：相似产品特征 |
| `wenmai-sorftime-temu-category-request` | Temu 平台：类目Best Seller查询 |
| `wenmai-sorftime-temu-category-search` | Temu 平台：选类目 |
| `wenmai-sorftime-temu-category-search-from-name` | Temu 平台：按产品名称搜类目 |
| `wenmai-sorftime-temu-product-request` | Temu 平台：产品详情 |
| `wenmai-sorftime-temu-product-search` | Temu 平台：选产品 |
| `wenmai-sorftime-temu-product-search-from-name` | Temu 平台：按名称搜产品 |
| `wenmai-sorftime-temu-product-trend` | Temu 平台：产品历史趋势 |
| `wenmai-sorftime-temu-shop-request` | Temu 平台：店铺详情 |
| `wenmai-sorftime-tiktok-author` | TikTok 平台：达人搜索 |
| `wenmai-sorftime-tiktok-category-name-search` | TikTok 平台：按产品名称搜类目 |
| `wenmai-sorftime-tiktok-category-report` | TikTok 平台：类目数据报告 |
| `wenmai-sorftime-tiktok-category-search-from-name` | TikTok 平台：按名称搜索 TikTok 类目 |
| `wenmai-sorftime-tiktok-product-detail` | TikTok 平台：产品详情 |
| `wenmai-sorftime-tiktok-product-trend` | TikTok 平台：产品历史趋势 |
| `wenmai-sorftime-tiktok-product-video` | TikTok 平台：产品带货视频 |
| `wenmai-sorftime-tiktok-product-video-author` | TikTok 平台：产品带货达人 |
| `wenmai-sorftime-tiktok-similar-product` | TikTok 平台：相似产品查询 |
| `wenmai-sorftime-walmart-category-report-by-node-id` | Walmart 平台：类目实时销量报告 |
| `wenmai-sorftime-walmart-keyword-detail` | Walmart 平台：关键词详情 |
| `wenmai-sorftime-walmart-keyword-extends` | Walmart 平台：关键词延伸 |
| `wenmai-sorftime-walmart-keyword-list` | Walmart 平台：实时热搜关键词列表 |
| `wenmai-sorftime-walmart-keyword-search-from-name` | Walmart 平台：按名称查询 Walmart 热搜关键词 |
| `wenmai-sorftime-walmart-keyword-search-results` | Walmart 平台：关键词搜索结果 |
| `wenmai-sorftime-walmart-product-detail-by-product-id` | Walmart 平台：产品详情 |
| `wenmai-sorftime-walmart-product-traffic-terms` | Walmart 平台：产品流量词反查 |
| `wenmai-sorftime-walmart-product-trend-by-product-id` | Walmart 平台：产品历史趋势 |
| `wenmai-sorftime-walmart-product-variation-sales-by-product-id` | Walmart 平台：产品变体查询 |

### FastMoss TikTok Shop

| Skill | Description |
| --- | --- |
| `wenmai-fastmoss-*` | FastMoss 标准 API 原子 Skill，共 42 个，覆盖 TikTok Shop 的商品、店铺、达人、直播、视频、市场和 MCN 机构分析；每个 Skill 固定调用一个 `/wmapi/v1/fastmoss/...` 端点。 |

## Skill Structure

每个 Skill 都是独立、可安装的目录：

```text
skills/<skill-name>/
├── SKILL.md
├── skill-card.md
├── agents/
│   └── openai.yaml
├── references/
│   └── api.md
└── scripts/
    ├── _wenmai_api.py
    └── <endpoint>.py
```

`SKILL.md` 描述触发条件与工作流，`skill-card.md` 提供简要能力卡片，`references/api.md` 保存接口契约，`scripts/` 提供可直接执行的 Python 客户端。

## Requirements

- **Node.js** — 用于运行 `npx skills` 安装器。
- **Python 3.9+** — 所有 Skill 脚本仅使用 Python 标准库，无需安装第三方依赖。
- **环境变量** — 使用前必须设置 `WENMAI_API_KEY`，也兼容 `WENMAI_SECRET_KEY`。

## Compatible Platforms

本项目遵循 [Agent Skills](https://agentskills.io) 开放标准：

| Platform | Status |
| --- | --- |
| 稳卖 Agent | Supported |
| Codex | Supported |
| Claude Code | Supported |
| Cursor | Supported |
| GitHub Copilot | Supported |
| OpenClaw | Supported |
| Gemini CLI | Supported |

## License

本项目基于 [MIT License](LICENSE) 开源。
