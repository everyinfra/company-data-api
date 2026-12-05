#!/usr/bin/env bash
# 公司数据 API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Company Data API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh enrich stripe.com                                    # 公司域名 / a domain
#   bash examples/curl.sh peers canva.com
#   bash examples/curl.sh search "payment infrastructure companies in Ireland"
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <enrich|peers|search> <value>"}
value=${2:?"value: a domain or a one-sentence description"}

case "$action" in
  enrich | peers) params="{\"domain\":\"$value\"}" ;;
  search)         params="{\"keyword\":\"$value\"}" ;;
  *) echo "unknown action: $action (use enrich, peers or search)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"company_data\",\"action\":\"$action\",\"params\":$params}"
echo
