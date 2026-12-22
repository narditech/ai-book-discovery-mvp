"""Product signals from aggregate demand only. No personal profiling:
regional aggregates, never individual demographics or sensitive inference."""
from .catalog import CATALOG
from .models import ProductSignal
def signals() -> list[ProductSignal]:
    out=[]
    for b in CATALOG:
        if not b.has_audiobook and b.audiobook_demand>=50:
            out.append(ProductSignal(kind="audiobook_demand",strength=round(b.audiobook_demand/150,2),
              detail=f"'{b.title}': {b.audiobook_demand} audiobook requests, no audiobook yet -> candidate for audio production / sample shorts (with author & narrator rights respected)"))
        for region,stock in b.stock_by_region.items():
            if 0<stock<=10:
                out.append(ProductSignal(kind="low_stock_region",strength=round(1-stock/10,2),
                  detail=f"'{b.title}' print stock {stock} in {region} (aggregate) -> replenish / steer pickup to nearby stores"))
    return sorted(out,key=lambda s:-s.strength)
def next_read(book_id: str):
    """Recurring-reader loop: series/backlist continuation, not a dead end."""
    b=next(x for x in CATALOG if x.id==book_id)
    if b.series: return f"Continue the '{b.series}' series + backlist by {b.author}; offer an audio sample short (rights permitting) and a next-read email opt-in."
    return f"More by {b.author} and read-alikes in {', '.join(b.themes)}; offer next-read opt-in."
