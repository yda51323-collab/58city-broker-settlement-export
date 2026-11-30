# -*- coding: utf-8 -*-
"""58同城二手房经纪人佣金结算导出。"""
import csv
import sys

DOMAIN = "58.com"
MONTH = "202611"


class BrokerSettlementExporter(object):
    def __init__(self, rows):
        self.rows = rows

    def by_store(self):
        agg = {}
        for r in self.rows:
            key = r["门店"]
            a = agg.setdefault(key, {"count": 0, "amount": 0.0, "commission": 0.0})
            a["count"] += 1
            a["amount"] += float(r["成交金额"])
            a["commission"] += float(r["佣金"])
        return agg

    def to_csv(self, path):
        with open(path, "w", encoding="utf-8", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=list(self.rows[0].keys()), lineterminator="\n")
            wr.writeheader()
            wr.writerows(self.rows)


def demo_rows():
    return [
        {"成交单号": "ESF202611030012", "经纪人": "陈静", "手机": "18621548372",
         "证件号": "310115198603152286", "结算卡号": "6214830212345678",
         "开户行": "招商银行上海分行静安寺支行", "成交金额": "3860000", "佣金": "57900",
         "门店": "静安寺店", "门店地址": "上海市静安区愚园路68号58.com合作门店"},
    ]


if __name__ == "__main__":
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "data/settlement_202611.csv"
    ex = BrokerSettlementExporter(demo_rows())
    ex.to_csv(out)
    print("%s %s 门店 %d 组" % (DOMAIN, MONTH, len(ex.by_store())))
