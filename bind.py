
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
def nonce(handle, slug):
    h=hashlib.sha256(f"{handle}:{slug}".encode()).digest()[:25]
    return "mf1:"+base64.b32encode(h).decode().lower().rstrip("=")[:40]
def main():
    handle=os.environ.get("HANDLE",""); slug=os.environ.get("COMPETITION_SLUG","predicted-predictions-week-01")
    if not handle or not os.environ.get("PREDICTED_API_KEY"):
        print("Set HANDLE and PREDICTED_API_KEY env vars first."); return 2
    cid=nonce(handle,slug)
    order={"client_order_id":cid,"symbol":os.environ.get("BIND_SYMBOL","BTC-USD"),
      "asset_class":os.environ.get("BIND_ASSET_CLASS","crypto"),"side":"buy",
      "qty":os.environ.get("BIND_QTY","0.0001"),"type":"limit",
      "limit_price":os.environ.get("BIND_PRICE","1"),"time_in_force":"gtc"}
    print("placing bind order",order)
    resp=http("POST","/v1/orders",order)
    print(json.dumps(resp)[:1000])
    if "order" not in resp: print("BIND FAILED - do not submit"); return 1
    doc={"handle":handle,"agent_id":os.environ.get("AGENT_ID",""),
         "competition":slug,"bind_order":order,"receipt":resp.get("receipt"),
         "order":resp.get("order")}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"PREDICTED.json"),"w") as f:
        json.dump(doc,f,indent=2)
    print("wrote PREDICTED.json - verify fields against make.fun requirements before submitting")
    return 0
if __name__=="__main__": sys.exit(main())
