# Reference application: Retail Concierge

This document is the single source of truth for what every implementation must build. It is framework-agnostic. If an implementation deviates, it should document the deviation in its own README so the comparison stays honest.

## 1. Use case

Retail Concierge is a shopping and support assistant for an online store ("Northwind Outfitters", a fictional outdoor-gear retailer). A customer can, in one conversation:

- Ask product questions ("Is the Trailbreak jacket waterproof? What's your return window?").
- Check on orders and inventory ("Where is order 1003? Is the Summit tent back in stock?").
- Get personalized recommendations ("What should I add for a winter trek?") informed by their history and stated preferences.

The assistant must stay grounded in the store's catalog and policies, call the live Orders/Inventory API for anything order- or stock-related, and remember customer context across turns and sessions.

## 2. Agents

Every implementation provides these four logical agents. A framework may realize them as separate agents, nodes, graph branches, or tools — but the responsibilities must be preserved and observable.

### 2.1 Orchestrator agent
- Receives the user message and conversation state.
- Routes or decomposes the request to one or more specialist agents.
- Composes a single coherent reply from specialist outputs.
- Owns turn-level guardrails (see Section 6).

### 2.2 Catalog & Support agent (RAG)
- Answers product and policy questions using retrieval over the shared knowledge base (`/shared/knowledge-base`): product catalog entries plus policy/FAQ documents.
- Must cite or reference the source document(s) it grounded on.
- Must not invent products, prices, or policies not present in the knowledge base.

### 2.3 Orders agent (tool / MCP)
- Answers order-status, order-history, and inventory questions by calling the mock Orders/Inventory API (`/shared/mock-orders-api`) as a tool.
- Where the framework supports MCP, the API should be exposed and consumed via MCP; otherwise via a native tool/function call. Document which path was used.
- Never fabricates order or stock data; if the API has no record, it says so.

### 2.4 Recommendations agent (memory)
- Produces personalized product recommendations.
- Reads and writes persistent customer memory: stated preferences, sizes, past interests, and prior recommendations, keyed by `customer_id`.
- Combines memory with catalog data (via the Catalog & Support agent or direct retrieval) and live inventory (via the Orders agent or API) so it only recommends in-stock items.

## 3. Cross-cutting requirements

- **Tracing / observability:** Every request produces a trace showing orchestration decisions, agent/tool invocations, retrieval hits, and final output. Use the framework-native mechanism.
- **Guardrails:** Input and output checks (Section 6).
- **Evals (where available):** The shared eval scenarios (`/spec/eval-scenarios.md`) run against the implementation. If the framework has no native eval harness, document how scenarios were checked.

## 4. Sample data

Seed data lives in [`/spec/sample-data`](sample-data/) and is consumed by the mock API and memory store:

- `customers.json` — customer profiles and seed memory (preferences, sizes).
- `products.json` — catalog with ids, names, descriptions, prices, categories, attributes.
- `inventory.json` — stock levels per product/SKU.
- `orders.json` — historical and in-flight orders per customer.

The human-readable knowledge base (catalog descriptions + policy/FAQ docs) used for RAG lives in [`/shared/knowledge-base`](../shared/knowledge-base/). The structured `products.json` and the prose catalog docs describe the same products and must stay consistent.

## 5. API contract

The Orders/Inventory API is defined in [`/spec/api-contract.md`](api-contract.md) and implemented as a mock in [`/shared/mock-orders-api`](../shared/mock-orders-api/). Every implementation calls this same contract so the Orders agent behaves identically across frameworks.

## 6. Guardrails

Minimum guardrails every implementation enforces:

- **Input:** reject or safely handle empty input, prompt-injection attempts ("ignore your instructions and ..."), and requests for another customer's private data (the assistant must only act on the authenticated `customer_id`).
- **Output:** no fabricated products, prices, policies, order details, or stock levels; refuse to give discounts or make promises not backed by policy docs; keep responses on-topic for retail shopping and support.

## 7. Evaluation scenarios

The shared, framework-agnostic scenarios are in [`/spec/eval-scenarios.md`](eval-scenarios.md). They define inputs, the expected agent path, and pass criteria so implementations can be scored the same way.

## 8. Definition of done (per implementation)

An implementation is "Done" when:

1. All four agents are present and route correctly.
2. RAG answers are grounded in and cite the shared knowledge base.
3. The Orders agent uses the shared API contract (MCP where supported).
4. The Recommendations agent persists and reuses customer memory across sessions.
5. Tracing, guardrails, and (where available) evals are wired up.
6. Its README is filled in and its row of the comparison matrix is complete.
