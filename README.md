# Company Data API（公司数据 API）

[English](#english) · [中文](#中文)

## English

This repo reads public Company Data data with Python or curl. You can read a company profile by domain, find a company's peers and competitors, and search companies with a one-sentence description. You need one EveryInfra API key. You do not need to sign in or send a cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 3 capabilities cost $3.19 to $20.00 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra Company Data API has 4 capabilities, all listed on the platform page: <https://everyinfra.com/en/company-data-api?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/company-data-api.git
cd company-data-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py enrich stripe.com --out company.json
python main.py peers canva.com --out peers.csv
python main.py search "payment infrastructure companies in Ireland" --out companies.csv
```

- For `enrich` and `peers`, pass a domain or website link such as stripe.com; `peers` returns up to 10 companies.
- For `search`, describe the companies in one sentence; it returns 10 per call. Narrow it with `--country`, `--employees-min` and `--employees-max`.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"company_data","action":"enrich","params":{"domain":"stripe.com"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `peers` and `search` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `enrich` | $10.40 |
| `peers` | $20.00 |
| `search` | $3.19 |

- Billing is per call, about $0.0032 to $0.02 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `search` is billed by the rows you ask for: every 10 rows count as one call, and blocks that come back with no rows are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_pricing>
- Prices for the 1 other Company Data capability are on the platform page: <https://everyinfra.com/en/company-data-api?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_pricing>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `enrich` (company profile)

| Field | Meaning |
|---|---|
| `name` | Company or brand name, as the dataset writes it (enrich names are often lower case). |
| `domain` | The company's main domain, such as stripe.com. |
| `description` | What the company does. |
| `industry` | Industry (enrich). |
| `company_type` | Company type (enrich), such as private or public. |
| `size` | Headcount range (enrich), such as 5001-10000. |
| `founded` | Year founded (enrich). |
| `linkedin_url` | The company's LinkedIn page (enrich). |
| `socials` | The company's social accounts (enrich), each with network (such as x, facebook or crunchbase) and url. |
| `locations` | Office locations (enrich), each with street_address, city, state, country, country_code, postal_code and primary (true for headquarters). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/company-data-api/enrich?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_fields_enrich>

#### `peers` (peers and competitors)

| Field | Meaning |
|---|---|
| `name` | Company or brand name, as the dataset writes it (enrich names are often lower case). |
| `domain` | The company's main domain, such as stripe.com. |
| `description` | What the company does. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/company-data-api/peers?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_fields_peers>

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `name` | Company or brand name, as the dataset writes it (enrich names are often lower case). |
| `domain` | The company's main domain, such as stripe.com. |
| `description` | What the company does. |
| `hq_country_code` | Headquarters country, two-letter code (search). |
| `hq_city` | Headquarters city (search). |
| `hq_street_address` | Headquarters street address (search). |
| `employee_count` | Headcount (search); absent when only a range is known. |
| `latest_round` | Most recent funding round (search): type, date and amount_usd. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `founded_year` | Year founded (search). |
| `revenue_min_usd` | Lower bound of the annual revenue estimate, US dollars (search). |
| `revenue_max_usd` | Upper bound of the annual revenue estimate, US dollars (search). |
| `funding_total_usd` | Total funding raised, US dollars (search); absent without funding records. |

All parameters and fields: <https://everyinfra.com/en/company-data-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_fields_search>

### FAQ

**Do I need to sign in or send a cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $0.56 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_faq>

**Can I connect the Company Data API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_faq>.

**What legal points apply when I use Company Data data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Company Data data can I get?**

The EveryInfra Company Data API has 4 capabilities:

- company profile
- peers and competitors
- keyword search
- brand search

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/company-data-api?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=en_faq>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py enrich stripe.com --out company.json` | 2026-12-06 01:33 | 1 | $0.010403 |
| `python main.py peers canva.com --out peers.csv` | 2026-12-06 01:33 | 10 | $0.020000 |
| `python main.py search "payment infrastructure companies in Ireland" --out companies.csv` | 2026-12-06 01:33 | 10 | $0.003194 |

## 中文

本仓库用 Python 或 curl 读公司数据公开数据：按域名读公司画像、找同行和竞争对手，用一句话描述搜公司。只需一把 EveryInfra API Key，不用登录和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 3 个能力每千次 $3.19 到 $20.00，失败和空结果不收费。公司数据共 4 个能力：<https://everyinfra.com/company-data-api?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/company-data-api.git
cd company-data-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py enrich stripe.com --out company.json
python main.py peers canva.com --out peers.csv
python main.py search "payment infrastructure companies in Ireland" --out companies.csv
```

- `enrich` 和 `peers` 传公司域名或官网链接（如 stripe.com）；`peers` 最多给 10 家。
- `search` 用一句话描述要找的公司（英文效果最好），一次给 10 家，可用 `--country`、`--employees-min`、`--employees-max` 收窄。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"company_data","action":"enrich","params":{"domain":"stripe.com"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`peers`、`search` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 公司画像 | `enrich` | $10.40 |
| 同行与竞争对手 | `peers` | $20.00 |
| 关键词搜索 | `search` | $3.19 |

- 按调用次数计费，每次约 $0.0032 到 $0.02；失败、空结果、参数错误和鉴权失败都不收费。
- `search` 按要的条数计费，每 10 条算一次调用，没返回数据的部分不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_pricing>
- 公司数据其他 1 个能力的单价见平台页 <https://everyinfra.com/company-data-api?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_pricing>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `enrich`（公司画像）

| 字段 | 含义 |
|---|---|
| `name` | 名称。 |
| `domain` | 公司主域名，例如 stripe.com。 |
| `description` | 简介或描述，通常比 text 短。 |
| `industry` | 行业（enrich），按原始数据原样。 |
| `company_type` | 公司类型（enrich），例如 private、public。 |
| `size` | 员工规模区间（enrich），例如 5001-10000。 |
| `founded` | 成立年份（enrich）。 |
| `linkedin_url` | 公司 LinkedIn 主页链接（enrich）。 |
| `socials` | 公司社交账号（enrich），每项有 network（如 x、facebook、crunchbase）和 url。 |
| `locations` | 公司办公地点（enrich），每项有 street_address、city、state、country、country_code、postal_code、primary（是否总部）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/company-data-api/enrich?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_fields_enrich>

#### `peers`（同行与竞争对手）

| 字段 | 含义 |
|---|---|
| `name` | 名称。 |
| `domain` | 公司主域名，例如 stripe.com。 |
| `description` | 简介或描述，通常比 text 短。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/company-data-api/peers?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_fields_peers>

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `name` | 名称。 |
| `domain` | 公司主域名，例如 stripe.com。 |
| `description` | 简介或描述，通常比 text 短。 |
| `hq_country_code` | 总部国家两位代码（search）。 |
| `hq_city` | 总部城市（search）。 |
| `hq_street_address` | 总部街道地址（search）。 |
| `employee_count` | 员工数（search）；只有区间时没有。 |
| `latest_round` | 最近一轮融资（search）：type、date、amount_usd。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `founded_year` | 成立年份（search）。 |
| `revenue_min_usd` | 年收入估计下限，美元（search）。 |
| `revenue_max_usd` | 年收入估计上限，美元（search）。 |
| `funding_total_usd` | 累计融资额，美元（search）；没有融资记录时没有。 |

完整参数和字段：<https://everyinfra.com/company-data-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_fields_search>

### 常见问题

**调用时要不要登录或提供 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $0.56 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_faq>

**能把公司数据接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_faq>。

**用公司数据数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到公司数据的哪些数据？**

公司数据有 4 个能力：公司画像、同行与竞争对手、关键词搜索、品牌检索。每个能力的参数和返回字段见平台页 <https://everyinfra.com/company-data-api?utm_source=github&utm_medium=example_repo&utm_campaign=company-data-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py enrich stripe.com --out company.json` | 2026-12-06 01:33 | 1 | $0.010403 |
| `python main.py peers canva.com --out peers.csv` | 2026-12-06 01:33 | 10 | $0.020000 |
| `python main.py search "payment infrastructure companies in Ireland" --out companies.csv` | 2026-12-06 01:33 | 10 | $0.003194 |

`enrich` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "size": "5001-10000"
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
