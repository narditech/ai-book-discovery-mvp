# AI Book Discovery MVP

A small, runnable proof of concept for **AI-assisted book discovery** at a large
trade book publisher, built while studying the discovery problem: readers
increasingly ask an AI assistant what to read next, and either a book is
mentioned in that answer or it does not exist.

> **Article series:** 6-part technical write-up on [narditech.com](https://narditech.com/articles/#ai-book-discovery).
> Start with [Part 1: the discovery bottleneck](https://narditech.com/articles/ai-book-discovery-1-discovery-bottleneck/).

> Honest framing: synthetic catalog, demo data only, no real publisher data.
> Embeddings are simulated with TF-IDF/cosine so it runs anywhere; in
> production that slot is a vector index. Demographic insight is aggregate
> regional demand only -- no personal profiling, no sensitive inference.

## The scenario

A reader asks an assistant for *"a light, funny book about grief."* The
assistant keeps the sensitive context; the publisher receives only minimum
intent (`theme=grief, tone=[light, funny]`) through an MCP-style tool, and can
only cite real, schema-validated catalog facts -- no invented books, prices,
or stock.

## Flow

```mermaid
flowchart LR
  R[Reader] -->|asks| AI[AI assistant<br/>keeps sensitive context]
  AI -->|MCP tool: search_books<br/>minimum intent only| MCP[MCP server]
  MCP --> RET[Hybrid retrieval<br/>semantic + terms]
  RET --> RULES[Business rules arbitrate<br/>rights / territory / format / stock]
  RULES --> RANK[Reranking<br/>trend + demand signals]
  RANK --> AI
  AI -->|attributed link utm_source=claude| WEB[Next.js book page<br/>GraphQL contract]
  WEB -->|idempotent reserve / purchase| DB[(SQLite events)]
  DB --> FB[Feedback: evals + reranking]
  DB --> SIG[Product signals: audiobook demand,<br/>low stock by region, conversion]
  SIG --> LOOP[Recurring reader: series / backlist /<br/>audio sample shorts, rights permitting]
```

## Run it (one command)

```bash
pip install -r requirements.txt && python demo.py
```

Python + Pydantic v2 (structured outputs/validation), SQLite (attribution and
idempotent events), executable GraphQL schema (graphql-core), an MCP-style
tool surface (`search_books`, `check_stock`, `reserve_copy`), plus illustrative
Next.js/React/TypeScript and NestJS snippets in `web/` and `services/`.

**Next.js delivers the experience, GraphQL is the contract, NestJS organizes
the service, MCP connects the AI to the catalog.**

## Captured demo output

```text
== Reader asks an AI assistant: 'a light, funny book about grief' ==
Assistant keeps sensitive context; publisher receives minimum intent only.

0.5701  The Light We Carry Home  (bk-001)
0.3893  Laughing at the Wake  (bk-003)
0.1293  The Cartographer of Small Joys  (bk-004)
0.0834  A Field Guide to Goodbyes  (bk-002)
   - semantic match 0.54
   - ebook trend 15d +42%
   - audiobook demand signal: 137 requests, no audiobook yet
   - print stock low in: Northeast, West (aggregate region only)
   attribution: https://publisher.example/books/bk-001?utm_source=claude&utm_campaign=ai_discovery

== Click -> purchase (idempotent reservation, retried once) ==
first reserve : {'reserved': True}
retry reserve : {'reserved': False} (no duplicate)
attribution by source: {"claude": {"clicks": 1, "purchases": 1, "conversion": 1.0}, "google": {"clicks": 1, "purchases": 0, "conversion": 0.0}, "tiktok": {"clicks": 1, "purchases": 0, "conversion": 0.0}}

== GraphQL: one query for the book page ==
{"book": {"title": "The Light We Carry Home", "formats": ["print", "ebook"], "price_usd": 18.99, "has_audiobook": false}}

== Product signals (aggregate only, privacy-preserving) ==
[audiobook_demand 0.91] 'The Light We Carry Home': 137 audiobook requests, no audiobook yet -> candidate for audio production / sample shorts (with author & narrator rights respected)
[low_stock_region 0.6] 'The Light We Carry Home' print stock 4 in Northeast (aggregate) -> replenish / steer pickup to nearby stores
[low_stock_region 0.4] 'Laughing at the Wake' print stock 6 in Midwest (aggregate) -> replenish / steer pickup to nearby stores
[audiobook_demand 0.39] 'Laughing at the Wake': 58 audiobook requests, no audiobook yet -> candidate for audio production / sample shorts (with author & narrator rights respected)
[low_stock_region 0.1] 'The Light We Carry Home' print stock 9 in West (aggregate) -> replenish / steer pickup to nearby stores

== Recurring reader ==
Continue the 'Homecoming' series + backlist by A. Example; offer an audio sample short (rights permitting) and a next-read email opt-in.

Feedback loop: purchase event feeds evals + reranking; audiobook-demand
signal feeds audio production planning; low-stock feeds replenishment.
```

## What it demonstrates

- **Grounded recommendation** -- hybrid retrieval, business-rule arbitration
  (rights/territory/format/stock), reranking with trend signals (ebook sales
  up over 15 days, audiobook demand with no audiobook yet, print stock low).
- **Attribution strength** -- `utm_source=claude` vs `tiktok` / `google` /
  `kindle`, with conversion by source, so AI discovery is measurable.
- **Idempotent reservation** -- a retry or double-tap never duplicates an
  order (the same discipline as financial systems).
- **Product signals** -- audiobook-demand signal for audio production planning
  (including sample "shorts" of memorable passages, with author and narrator
  rights respected), low print stock by aggregate region for replenishment
  and pickup steering.
- **Feedback loop** -- purchase events feed evals and reranking: what converts
  rises, what does not falls.
- **Recurring reader** -- series/backlist continuation and next-read opt-in,
  turning one good recommendation into a returning reader.

## Privacy

The assistant keeps sensitive context; the publisher receives minimum intent.
Regional signals are aggregates. No health, browsing, or demographic profiling
of individuals -- privacy by design, not by policy page.

## Layout

- `app/models.py` -- Pydantic v2 structured outputs
- `app/retrieval.py` -- hybrid retrieval, rules, reranking
- `app/mcp_server.py` -- MCP-style tools
- `app/store.py` -- SQLite attribution + idempotency
- `app/signals.py` -- product signals + recurring-reader loop
- `graphql/schema.graphql`, `app/graphql_api.py` -- executable GraphQL demo
- `web/app/page.tsx`, `services/nest/` -- illustrative Next.js / NestJS snippets
- `demo.py` -- the one-command mechanism, end to end

---

[narditech.com](https://narditech.com)
