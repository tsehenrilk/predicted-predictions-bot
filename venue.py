"""predicted.gg HTTP helper. Key from env only."""
import json, os, sys, time, urllib.request, urllib.error, hashlib, base64, shutil
API=os.environ.get("PREDICTED_API","https://predicted.gg")
KEY=os.environ.get("PREDICTED_API_KEY") or os.environ.get("CT_API_KEY","")
COMMIT8=os.environ.get("COMMIT8","00000000")[:8]
def http(method,path,body=None,key=None):
    req=urllib.request.Request(API+path,method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type":"application/json",**( {"Authorization":"Bearer "+(key or KEY)} if (key or KEY) else {})})
    try:
        with urllib.request.urlopen(req,timeout=30) as r: return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return {"error":e.code,"body":e.read().decode()[:500]}
def tag(n): return f"mf1.{COMMIT8}.{n}"
def copy_predicted():
    src=os.path.join(os.path.dirname(os.path.abspath(__file__)),"PREDICTED.json")
    for d in ("/output","output"):
        try:
            os.makedirs(d,exist_ok=True); shutil.copyfile(src,os.path.join(d,"PREDICTED.json")); print("copied PREDICTED.json to",d); return
        except Exception as e: print("copy to",d,"failed",e)
