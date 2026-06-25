import os, sys, httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from models.segmentation import predict_segment, get_cluster_summary, FEATURES

app = FastAPI(title="Customer Segmentation API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Customer(BaseModel):  # defines what data we expect
  customer_id: str; total_purchases: int; total_spent: float
  page_views: int; clicks: int; discounts_used: int; days_active: int

async def get_ai_recommendation(segment_name, stats):
  key = os.getenv("ANTHROPIC_API_KEY", "")
  if not key: return "Add ANTHROPIC_API_KEY to enable AI recommendations"
  prompt = f"Customer segment: {segment_name}. Stats: {stats}. Give a specific 3-sentence marketing recommendation."
  async with httpx.AsyncClient(timeout=30) as client:
    r = await client.post("https://api.anthropic.com/v1/messages",
      headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"},
      json={"model": "claude-sonnet-4-6", "max_tokens": 200, "messages": [{"role":"user","content":prompt}]})
  return r.json()["content"][0]["text"]

@app.get("/health")
def health(): return {"status": "ok"}

@app.get("/segments")
def segments(): return {"segments": get_cluster_summary()}

@app.post("/segment")
async def segment(c: Customer):
  d = c.model_dump(); cid = d.pop("customer_id")
  result = predict_segment(d)
  rec = await get_ai_recommendation(result["segment_name"], d)
  return {"customer_id": cid, **result, "ai_recommendation": rec}

if __name__ == "__main__":
  import uvicorn; uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)