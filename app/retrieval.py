"""Hybrid retrieval + business-rule arbitration + reranking.

Embeddings are simulated with TF-IDF/cosine over catalog metadata so the demo
runs with zero heavy dependencies; in production this slot is a vector index.
Business rules (territory/rights, format, stock) arbitrate before ranking:
humans set policy, the system executes, evals audit.
"""
import math, re
from collections import Counter
from .catalog import CATALOG
from .models import Book, Recommendation, SearchIntent

def _tokens(b: Book): return re.findall(r"[a-z]+"," ".join(b.themes+b.tone+[b.title]).lower())
def _tfidf(query: str):
    docs={b.id:Counter(_tokens(b)) for b in CATALOG}; n=len(docs)
    df=Counter(t for d in docs.values() for t in d)
    idf={t:math.log((n+1)/(c+1))+1 for t,c in df.items()}
    q=Counter(re.findall(r"[a-z]+",query.lower()))
    qv={t:c*idf.get(t,1.0) for t,c in q.items()}; qn=math.sqrt(sum(v*v for v in qv.values())) or 1
    out={}
    for bid,d in docs.items():
        dv={t:c*idf.get(t,1.0) for t,c in d.items()}; dn=math.sqrt(sum(v*v for v in dv.values())) or 1
        out[bid]=sum(qv.get(t,0)*dv.get(t,0) for t in qv)/(qn*dn)
    return out

def search(intent: SearchIntent, source: str="claude") -> list[Recommendation]:
    sims=_tfidf(intent.theme+" "+" ".join(intent.tone)); recs=[]
    for b in CATALOG:
        if intent.territory not in b.territory: continue          # rights rule
        if intent.format and intent.format not in b.formats: continue
        if sum(b.stock_by_region.values())==0 and "ebook" not in b.formats: continue
        trend=max(b.ebook_trend_15d,0); demand=min(b.audiobook_demand/150,1)
        score=round(0.65*sims[b.id]+0.20*trend+0.15*demand,4)     # reranking
        reasons=[f"semantic match {sims[b.id]:.2f}",f"ebook trend 15d {b.ebook_trend_15d:+.0%}"]
        if not b.has_audiobook and b.audiobook_demand>50:
            reasons.append(f"audiobook demand signal: {b.audiobook_demand} requests, no audiobook yet")
        low=[r for r,s in b.stock_by_region.items() if 0<s<=10]
        if low: reasons.append("print stock low in: "+", ".join(low)+" (aggregate region only)")
        recs.append(Recommendation(book_id=b.id,title=b.title,score=score,reasons=reasons,
            attribution_url=f"https://publisher.example/books/{b.id}?utm_source={source}&utm_campaign=ai_discovery"))
    return sorted(recs,key=lambda r:-r.score)
