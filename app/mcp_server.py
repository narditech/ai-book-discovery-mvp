"""MCP-style tool surface (stub).

In production this is a Model Context Protocol server: the assistant keeps the
sensitive context and only sends minimum intent; tools return grounded,
schema-validated catalog facts the model may cite.
"""
from .models import SearchIntent
from .retrieval import search
from .catalog import CATALOG
from . import store

TOOLS={
 "search_books": lambda theme,tone,source="claude": [r.model_dump() for r in search(SearchIntent(theme=theme,tone=tone),source)],
 "check_stock": lambda book_id: next(b.stock_by_region for b in CATALOG if b.id==book_id),
 "reserve_copy": lambda book_id,key,source="claude": {"reserved": store.record(key,"purchase",book_id,source)},
}
