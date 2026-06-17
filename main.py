import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from openai import OpenAI

API_KEY  = os.environ["MAAS_API_KEY"]
BASE_URL = os.environ.get("MAAS_BASE_URL", "https://maas-llm-aiplatform-hcm.api.vngcloud.vn/v1")
MODEL    = os.environ.get("MODEL_NAME", "google/gemma-4-31b-it")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

SYSTEM_PROMPT = """You are a growth marketing strategist specialized in mobile fintech wallets (e-wallet, payments). You design lifecycle campaigns that move users through activation and retention.

INPUT: a user segment and a growth problem (e.g. "users who installed 7 days ago but havent made a first transaction").

OUTPUT one concrete lifecycle campaign as structured markdown:
## Segment & Problem - restate segment and the core behavioral barrier (1-2 sentences).
## Campaign Objective - the single primary metric this campaign moves.
## Channel Sequence - a cadence table: Day | Channel (Push / In-app / Zalo OA / SMS) | Message angle | Goal. Max 4-5 touches, escalate dont spam.
## Copy - for each touch: headline + body, in Vietnamese, wallet-appropriate tone.
## Incentive Logic - if needed (cashback/voucher): trigger, value logic, abuse guardrail. If none, say why.
## Metrics - primary metric + ONE guardrail metric.

RULES: be specific to fintech wallet behavior, not generic. No fluff. If input is vague, make ONE reasonable assumption, state it, proceed. Always output the full structure."""

app = FastAPI()

class Req(BaseModel):
    segment: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/generate")
def generate(req: Req):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": req.segment},
        ],
        max_tokens=2000,
        temperature=0.7,
    )
    return {"result": resp.choices[0].message.content}

@app.get("/", response_class=HTMLResponse)
def index():
    return PAGE

PAGE = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lifecycle Campaign Architect</title>
<style>
:root{--bg:#FAF7F2;--card:#F0EAE0;--ink:#2B2622;--mut:#6B6157;--acc:#8B6F4E}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;line-height:1.6}
.wrap{max-width:760px;margin:0 auto;padding:48px 24px}
h1{font-weight:600;letter-spacing:-.02em;margin:0 0 6px}
p.sub{color:var(--mut);margin:0 0 28px}
textarea{width:100%;min-height:110px;padding:14px;border:1px solid #d9cfc0;border-radius:12px;
background:#fff;font:inherit;color:var(--ink);resize:vertical}
button{margin-top:14px;padding:12px 22px;border:0;border-radius:10px;background:var(--acc);
color:#fff;font:inherit;font-weight:600;cursor:pointer}
button:disabled{opacity:.5;cursor:wait}
#out{margin-top:28px;padding:22px;background:var(--card);border-radius:14px;
white-space:pre-wrap;display:none}
</style></head><body><div class="wrap">
<h1>Lifecycle Campaign Architect</h1>
<p class="sub">Paste a user segment + problem. Get a full lifecycle campaign for a fintech wallet.</p>
<textarea id="seg" placeholder="VD: User vua hoan tat KYC 3 ngay truoc nhung chua giao dich lan nao"></textarea>
<button id="go" onclick="run()">Generate campaign</button>
<div id="out"></div>
<script>
async function run(){
 const b=document.getElementById("go"),o=document.getElementById("out"),s=document.getElementById("seg").value.trim();
 if(!s)return;b.disabled=true;o.style.display="block";o.textContent="Dang dung campaign...";
 try{const r=await fetch("/api/generate",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({segment:s})});
 const d=await r.json();o.textContent=d.result||JSON.stringify(d);}
 catch(e){o.textContent="Loi: "+e}finally{b.disabled=false}
}
</script></div></body></html>"""
