from app.retrieval import search
from app.models import SearchIntent
from app import store
def test_grounded_ranking():
    recs=search(SearchIntent(theme="grief",tone=["light","funny"]))
    assert recs and recs[0].book_id=="bk-001"
    assert all("utm_source=claude" in r.attribution_url for r in recs)
def test_idempotent(tmp_path,monkeypatch):
    monkeypatch.setattr(store,"DB",tmp_path/"e.db")
    assert store.record("k","purchase","bk-001","claude")
    assert not store.record("k","purchase","bk-001","claude")
