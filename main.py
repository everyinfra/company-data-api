"""公司数据 API 示例（Company Data API in Python）。

  python main.py enrich stripe.com --out company.json                                     # 公司画像 / enrich
  python main.py peers canva.com --out peers.csv                                          # 同行 / peers
  python main.py search "payment infrastructure companies in Ireland" --out companies.csv # 搜公司 / search
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("enrich", help="按域名读公司画像 / company profile")
    e.add_argument("domain")
    pe = sub.add_parser("peers", help="同行与竞争对手 / peers")
    pe.add_argument("domain")
    s = sub.add_parser("search", help="按描述搜公司 / search companies")
    s.add_argument("keyword")
    s.add_argument("--country", help="两位国家码，如 US / country code")
    s.add_argument("--employees-min", type=int, help="员工数下限 / min employees")
    s.add_argument("--employees-max", type=int, help="员工数上限 / max employees")
    for x in (e, pe, s):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "enrich":
        rows, charged = fetch("enrich", {"domain": a.domain})
    elif a.cmd == "peers":
        rows, charged = fetch("peers", {"domain": a.domain})
    else:
        params = {"keyword": a.keyword, **({"country": a.country} if a.country else {}), **({"employees_min": a.employees_min} if a.employees_min else {}), **({"employees_max": a.employees_max} if a.employees_max else {})}
        rows, charged = fetch("search", params)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
