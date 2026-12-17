# Wenmai 亚马逊专利风险检查 API 参考

## 调用规范

- **请求地址**：`${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/patent/inspect`
- **请求方式**：`POST`，`Content-Type: application/json`
- **认证方式**：Header `secret-key: $WENMAI_API_KEY`（兼容 `WENMAI_SECRET_KEY`）。
  - 调用 API 前，先自主检查当前进程环境变量 `WENMAI_API_KEY`，未获取到时再检查 `WENMAI_SECRET_KEY`。任一变量存在时直接用于调用，不得展示、复述或记录密钥值；仅当两个环境变量都未获取到时，才请参考 https://skill.wenmai-ai.com/wenmaiskills/use_guide.html 获取 `secret-key`，并在本机配置环境变量。不得在未检查环境变量的情况下声称缺少 API Key。Wenmai 个人中心为 https://agent.wenmai-ai.com/；额度或余额不足时，按该指南完成充值。
- **接口编码**：`patent_inspect`（供应商 `WENMAI_PATENT`）
- **脚本入口**：`scripts/inspect_patent.py`（参数即 POST Body JSON）
- **计费说明**：每次成功调用（`code="OK"`）扣除 **50 稳卖积分**；网关参数拦截、余额不足或上游任意报错（4xx/5xx/超时）均自动回滚预扣，实扣 **0** 积分。相同的 `title` 与 `bullet_points` 短时间重复提交会命中上游缓存（返回更快），但**同样计费**。
- **耗时说明**：首次检查正常耗时 **10～20 秒**（AI 提炼品类/功能/场景 + 专利库检索），客户端超时务必设置在 **30 秒以上**（脚本默认 `120` 秒）。

### 运行时覆盖

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `WENMAI_API_ORIGIN` | Wenmai API 网关地址（兼容 `WENMAI_GATEWAY_ORIGIN`） | `https://all-api.wenmai-ai.com` |
| `WENMAI_API_BASE_PATH` | 标准 API Base Path | `/wmapi/v1` |
| `WENMAI_API_TIMEOUT` | 单次 HTTP 超时时间，单位秒（建议 >= 60） | `120` |

## 亚马逊专利风险检查（`POST /wmapi/v1/patent/inspect`）

传入一条 Amazon Listing 的标题和五点卖点，AI 识别核心品类、功能与使用场景并检索专利库，返回专利风险等级与风险提示文案。本接口为上架前自动化初筛，不构成法律结论。

### 请求参数

POST Body（JSON）：

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `title` | string | 是 | Amazon Listing 标题，1～500 字符；建议直接传真实英文营销文案，无需预清洗或翻译。 |
| `bullet_points` | array<string> | 是 | Listing 五点卖点数组，1～5 条，至少包含 1 条非空白字符串。 |

### 请求示例

```json
{
  "title": "Double Wall Glass Dessert Cups, 8oz Insulated Borosilicate Bowls, Set of 4",
  "bullet_points": [
    "DOUBLE-LAYER INSULATION keeps desserts cold longer",
    "BOROSILICATE GLASS resists thermal shock",
    "8OZ CAPACITY ideal for ice cream and parfait",
    "DISHWASHER SAFE for easy cleanup",
    "SET OF 4 for entertaining guests"
  ]
}
```

cURL 示例：

```bash
curl -sS -X POST "${WENMAI_API_ORIGIN:-https://all-api.wenmai-ai.com}/wmapi/v1/patent/inspect" \
  -H "secret-key: ${WENMAI_API_KEY}" \
  -H "Content-Type: application/json" \
  --max-time 120 \
  -d '{
    "title": "Double Wall Glass Dessert Cups, 8oz Insulated Borosilicate Bowls, Set of 4",
    "bullet_points": [
      "DOUBLE-LAYER INSULATION keeps desserts cold longer",
      "BOROSILICATE GLASS resists thermal shock",
      "8OZ CAPACITY ideal for ice cream and parfait",
      "DISHWASHER SAFE for easy cleanup",
      "SET OF 4 for entertaining guests"
    ]
  }'
```

### 响应字段

公共外层字段：`code`、`message`、`requestId`、`costCredit`、`supplier`、`apiCode`、`data`（响应头同步返回 `X-Cost-Credit`）。业务字段位于 `data`：

| 字段 | 类型 | 说明 |
|------|------|------|
| `core_product_name` | string | AI 从标题、卖点中识别出的核心品类（含相关功能、使用场景）。 |
| `has_risk` | boolean | 是否存在专利风险，`risk_level` 不是 `none` 时为 `true`。 |
| `risk_level` | string | 风险等级：`none`（未检测到同类专利风险）/ `low`（低风险）/ `medium`（中风险）/ `high`（高风险）。 |
| `risk_message` | string | 可直接展示给用户的风险提示文案（初筛提示，不构成侵权与否的法律结论）。 |
| `brands` | array<string> | 涉及风险的品牌名称列表，去重后最多展示 3 个；无风险时为空数组 `[]`。 |
| `request_id` | string | 上游本次请求的唯一标识，反馈问题时提供给服务方排查。 |

#### `risk_level` 枚举说明

| `risk_level` | 含义 | `has_risk` |
|--------------|------|------------|
| `none` | 未检测到同类专利风险（不代表绝对无侵权担保） | `false` |
| `low` | 低风险 | `true` |
| `medium` | 中风险 | `true` |
| `high` | 高风险 | `true` |

### 响应示例（实测样本）

#### 零风险示例（`risk_level = none`）

```json
{
  "code": "OK",
  "message": "成功",
  "requestId": "baf0c2298b9b47a59b0576cf208277a0",
  "costCredit": 50,
  "supplier": "WENMAI_PATENT",
  "apiCode": "patent_inspect",
  "data": {
    "core_product_name": "Glass Dessert Cup",
    "has_risk": false,
    "risk_level": "none",
    "risk_message": "未检测到同类专利商品。注意：本结果基于提炼出的核心产品名「Glass Dessert Cup」以及相关功能、使用场景进行检索，不构成侵权与否的法律结论，建议上架前仍做人工确认。",
    "brands": [],
    "request_id": "22ca43c6e13f4af88f90e6c35b81ac0e"
  }
}
```

#### 有风险示例（`risk_level = medium`）

```json
{
  "code": "OK",
  "message": "成功",
  "requestId": "7fdd96e78fb54988939446f6d53d1626",
  "costCredit": 50,
  "supplier": "WENMAI_PATENT",
  "apiCode": "patent_inspect",
  "data": {
    "core_product_name": "Insulated Water Bottle",
    "has_risk": true,
    "risk_level": "medium",
    "risk_message": "疑似有专利风险，与品牌：HydroJug、Owala、BrüMate存在侵权风险，建议核查专利范围后再决定是否上架。",
    "brands": [
      "HydroJug",
      "Owala",
      "BrüMate"
    ],
    "request_id": "084f865ed3d8437b9a87a0dca5f76592"
  }
}
```

## 错误码与处理

所有网关错误与上游错误均**不扣费**（`costCredit = 0`，预扣自动回滚）；调用方遇到 `5xx` 对应的 `PROVIDER_001` / `PROVIDER_002` 可直接重试，其余错误需先核对入参、Key 或联系平台处理：

| 网关错误码 | 对应场景 / 上游原始错误 | 是否扣费 | 处理建议 |
|------------|--------------------------|----------|----------|
| `REQ_001` | 网关前置参数拦截（缺 `title`/`bullet_points`、非数组或卖点超过 5 条） | 否（0） | 按参数表修正请求体后重新调用 |
| `AUTH_001` | 网关 `secret-key` 缺失或无效 | 否（0） | 检查本机 `WENMAI_API_KEY` / `WENMAI_SECRET_KEY` 环境变量 |
| `BILL_001` | 稳卖账户积分不足（单次需 50 积分） | 否（0） | 前往 https://agent.wenmai-ai.com/ 充值 |
| `PROVIDER_012` | 上游参数校验失败（HTTP 422 `validation_error`，如空白卖点、标题超 500 字符） | 否（0） | 按参数表修正请求体内容（不擅自改写用户核心词） |
| `PROVIDER_001` | 上游响应超时（HTTP 504 `upstream_timeout` 或网关等待超时） | 否（0） | 保留 `requestId`，可直接重试 |
| `PROVIDER_002` | 上游服务异常或暂时不可用（HTTP 500 `internal_error`、502 `upstream_error`/`extraction_failed`，以及平台侧上游余额异常脱敏） | 否（0） | 保留 `requestId`，可稍后重试；持续出现联系平台排查 |
| `PROVIDER_003` | 上游返回其他业务错误 | 否（0） | 保留 `requestId` 和上游原因，核实后再决定是否重试 |
| `PROVIDER_004` | 上游请求频率或配额超限（HTTP 429 `quota_exceeded`） | 否（0） | 降低并发稍后重试或联系平台排查 |
| `PROVIDER_005` | 上游服务鉴权或权限异常（HTTP 401 `unauthorized`） | 否（0） | 平台侧上游凭证异常，保留 `requestId` 联系平台处理 |
