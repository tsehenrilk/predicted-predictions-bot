"""Conservative prediction-market paper bot, predicted-predictions-week-01.
MPPM(gamma=10): tiny stakes, only near-certain contracts (implied prob
0.90-0.97, the favourite-longshot edge is small but steady), diversified
across events, hard cap per contract, no chasing longshots. The venue
serves no quotes, so candidate symbols+prices come from CANDIDATES env
(JSON list) refreshed by the operator/agent from Polymarket public data;
dry-run prints the plan. >=10 fills via small tranches across contracts."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from venue import http, tag, copy_predicted, KEY, COMMIT8
STAKE=250.0        # paper USD per contract (0.25% of equity)
MAX_TOTAL=2500.0   # 2.5% of equity at risk, worst case bounded
DEADLINE=1798933620  # 2027-01-02T23:47Z
def candidates():
    raw=os.environ.get("CANDIDATES","")
    if raw: return json.loads(raw)
    return [{"symbol":"EXAMPLE-CONTRACT","price":0.93}]  # placeholder for dry-run
def plan():
    out=[]; total=0.0
    for c in candidates():
        p=float(c["price"])
        if not (0.90<=p<=0.97): print("skip",c,"outside 0.90-0.97 band"); continue
        if total+STAKE>MAX_TOTAL: break
        out.append({"symbol":c["symbol"],"side":"buy","notional":str(int(STAKE)),
                    "limit_price":f"{min(0.98,p+0.01):.2f}"}); total+=STAKE
    return out
def main():
    copy_predicted()
    live="--live" in sys.argv
    orders=plan()
    if not live:
        print("DRY-RUN plan:",orders); print("tags would be",[tag(i+1) for i in range(len(orders))]); return 0
    if not KEY or COMMIT8=="00000000":
        print("Set PREDICTED_API_KEY and COMMIT8"); return 2
    if time.time()>DEADLINE-7200: print("near deadline: no new orders"); return 0
    n=int(os.environ.get("ORDER_SEQ_START","1"))
    for o in orders:
        body={"client_order_id":tag(n),"symbol":o["symbol"],"asset_class":"prediction",
              "side":o["side"],"notional":o["notional"],"type":"limit",
              "limit_price":o["limit_price"],"time_in_force":"gtc"}
        print("order",body); print(json.dumps(http("POST","/v1/orders",body))[:500]); n+=1
    return 0
if __name__=="__main__": sys.exit(main())
