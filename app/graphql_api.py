"""Executable GraphQL demo (graphql-core). One query = exactly what the
book page needs: formats, price, stock by region, recommendations."""
from graphql import build_schema, graphql_sync
from .retrieval import search
from .models import SearchIntent
from .catalog import CATALOG
SCHEMA=build_schema(open("graphql/schema.graphql").read())
def root():
    return {"recommendations": lambda *_a, theme, tone, source="claude":
      [r.model_dump() for r in search(SearchIntent(theme=theme,tone=tone),source)],
      "book": lambda *_a, id: next(b.model_dump() for b in CATALOG if b.id==id)}
def run(query: str): return graphql_sync(SCHEMA,query,root_value=root()).data
