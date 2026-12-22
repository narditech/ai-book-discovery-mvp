"""One-command demo: python demo.py  (after pip install -r requirements.txt)"""
import json, pathlib
from app.mcp_server import TOOLS
from app import store
from app.signals import signals, next_read
from app.graphql_api import run as gql

pathlib.Path("app/events.db").unlink(missing_ok=True)
print("== Reader asks an AI assistant: 'a light, funny book about grief' ==")
print("Assistant keeps sensitive context; publisher receives minimum intent only.\n")
recs=TOOLS["search_books"]("grief",["light","funny"],source="claude")
for r in recs: print(f"{r['score']:.4f}  {r['title']}  ({r['book_id']})")
for reason in recs[0]["reasons"]: print("   -",reason)
print("   attribution:",recs[0]["attribution_url"])

print("\n== Click -> purchase (idempotent reservation, retried once) ==")
top=recs[0]["book_id"]
store.record("click-1","click",top,"claude"); store.record("click-2","click",top,"tiktok")
store.record("click-3","click",top,"google")
print("first reserve :",TOOLS["reserve_copy"](top,"order-123","claude"))
print("retry reserve :",TOOLS["reserve_copy"](top,"order-123","claude"),"(no duplicate)")
print("attribution by source:",json.dumps(store.conversion_by_source()))

print("\n== GraphQL: one query for the book page ==")
print(json.dumps(gql('{ book(id:"%s"){ title formats price_usd has_audiobook } }'%top)))

print("\n== Product signals (aggregate only, privacy-preserving) ==")
for s in signals(): print(f"[{s.kind} {s.strength}] {s.detail}")
print("\n== Recurring reader =="); print(next_read(top))
print("\nFeedback loop: purchase event feeds evals + reranking; audiobook-demand")
print("signal feeds audio production planning; low-stock feeds replenishment.")
