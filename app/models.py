"""Structured outputs validated with Pydantic v2.

The AI assistant may only cite what these models return: a title that is not
in the catalog cannot pass validation, which is how we ground recommendations
and avoid invented books, prices, or stock.
"""
from pydantic import BaseModel, Field

class Book(BaseModel):
    id: str; title: str; author: str; themes: list[str]; tone: list[str]
    formats: list[str]; price_usd: float; territory: list[str]
    stock_by_region: dict[str,int]; ebook_trend_15d: float
    audiobook_demand: int; has_audiobook: bool; series: str | None = None

class SearchIntent(BaseModel):
    """Minimum intent the publisher receives. Sensitive reader context stays
    with the AI provider; we never receive health or browsing history."""
    theme: str; tone: list[str] = Field(default_factory=list)
    format: str | None = None; territory: str = "US"

class Recommendation(BaseModel):
    book_id: str; title: str; score: float; reasons: list[str]
    attribution_url: str

class ProductSignal(BaseModel):
    kind: str; detail: str; strength: float
