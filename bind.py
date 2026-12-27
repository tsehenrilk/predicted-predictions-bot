
"""Bind-by-receipt: place a far-below-touch resting limit order whose
client_order_id is a deterministic mf1:<base32> nonce, then write
PREDICTED.json with handle + order + signed receipt. Run ONCE per agent,
after the fresh agent exists and COMMIT8/repo are final-ish.
Env: PREDICTED_API_KEY (required), HANDLE (required), AGENT_ID (optional),
     BIND_SYMBOL (default BTC-USD), BIND_PRICE (default 1), BIND_QTY (0.0001)
Never commit the API key. PREDICTED.json itself contains no key."""
import os, sys, json, hashlib, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from venue import http
def nonce(account_id, slug, agent_id):
    # Official: mf1:<40-char lowercase unpadded base32 of
    # sha256("makefun predicted bind v1\n<slug>\n<makefunAccountId>\n<agentId>")>
    h=hashlib.sha256(f"makefun predicted bind v1\n{slug}\n{account_id}\n{agent_id}".encode()).digest()
    return "mf1:"+base64.b32encode(h).decode().lower().rstrip("=")[:40]
def main():
    handle=os.environ.get("HANDLE",""); slug=os.environ.get("COMPETITION_SLUG","predicted-predictions-week-01")
    if not handle or not os.environ.get("PREDICTED_API_KEY") or not os.environ.get("MAKEFUN_ACCOUNT_ID") or not os.environ.get("AGENT_ID"):
        print("Set HANDLE, AGENT_ID, MAKEFUN_ACCOUNT_ID and PREDICTED_API_KEY env vars first."); return 2
    cid=nonce(os.environ.get("MAKEFUN_ACCOUNT_ID",""),slug,os.environ.get("AGENT_ID",""))
    order={"client_order_id":cid,"symbol":os.environ.get("BIND_SYMBOL","WILL_THE_US_INVADE_CUBA_IN_2026_NO.POLYMARKET"),
      "asset_class":os.environ.get("BIND_ASSET_CLASS","prediction"),"side":"buy",
      "qty":os.environ.get("BIND_QTY","5"),"type":"limit",
      "limit_price":os.environ.get("BIND_PRICE","0.01"),"time_in_force":"gtc"}
    print("placing bind order",order)
    resp=http("POST","/v1/orders",order)
    print(json.dumps(resp)[:1000])
    if "order" not in resp: print("BIND FAILED - do not submit"); return 1
    doc={"handle":handle,"order":resp.get("order"),"receipt":resp.get("receipt")}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"PREDICTED.json"),"w") as f:
        json.dump(doc,f,indent=2)
    print("wrote PREDICTED.json - verify fields against make.fun requirements before submitting")
    return 0
if __name__=="__main__": sys.exit(main())
