"""Synthetic catalog. Demo data only -- no real publisher data."""
from .models import Book
CATALOG=[
 Book(id="bk-001",title="The Light We Carry Home",author="A. Example",themes=["grief","family","hope"],tone=["light","funny","warm"],formats=["print","ebook"],price_usd=18.99,territory=["US","CA"],stock_by_region={"Northeast":4,"Midwest":22,"South":31,"West":9},ebook_trend_15d=0.42,audiobook_demand=137,has_audiobook=False,series="Homecoming"),
 Book(id="bk-002",title="A Field Guide to Goodbyes",author="B. Sample",themes=["grief","memoir"],tone=["heavy","literary"],formats=["print","ebook","audiobook"],price_usd=27.00,territory=["US"],stock_by_region={"Northeast":40,"Midwest":35,"South":28,"West":44},ebook_trend_15d=0.05,audiobook_demand=12,has_audiobook=True),
 Book(id="bk-003",title="Laughing at the Wake",author="C. Demo",themes=["grief","humor","siblings"],tone=["funny","light"],formats=["print","ebook"],price_usd=16.50,territory=["US","GB"],stock_by_region={"Northeast":18,"Midwest":6,"South":12,"West":25},ebook_trend_15d=0.18,audiobook_demand=58,has_audiobook=False),
 Book(id="bk-004",title="The Cartographer of Small Joys",author="D. Placeholder",themes=["hope","travel"],tone=["warm","light"],formats=["print","ebook","audiobook"],price_usd=21.00,territory=["US","CA","GB"],stock_by_region={"Northeast":30,"Midwest":30,"South":30,"West":30},ebook_trend_15d=0.09,audiobook_demand=20,has_audiobook=True,series="Small Joys"),
 Book(id="bk-005",title="Wintering: Notes on Loss",author="E. Fixture",themes=["grief","nature"],tone=["quiet","heavy"],formats=["print"],price_usd=24.00,territory=["GB"],stock_by_region={"Northeast":0,"Midwest":0,"South":0,"West":0},ebook_trend_15d=-0.03,audiobook_demand=5,has_audiobook=False),
]
