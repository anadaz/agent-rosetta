# Architecture

The reference app is identical across implementations; only the framework changes. This document holds the canonical diagrams.

## Component diagram

```
                            +---------------------------+
              user  ----->  |     Orchestrator agent    |
                            |  routes / decomposes /    |
                            |  composes final reply     |
                            +-------------+-------------+
                                          |
        +-----------------+---------------+---------------+-----------------+
        |                 |                               |                 |
        v                 v                               v                 |
+-----------------+  +-----------------+      +-----------------------+      |
| Catalog &       |  |  Orders agent   |      | Recommendations agent |      |
| Support agent   |  |                 |      |                       |      |
|                 |  | tool / MCP      |      | persistent memory     |      |
| RAG retriever   |  |                 |      | (per customer_id)     |      |
+--------+--------+  +--------+--------+      +-----------+-----------+      |
         |                    |                           |                 |
         v                    v                           v                 |
+-----------------+  +-----------------+      +-----------------------+      |
| Knowledge base  |  | Mock Orders /   |      | Memory store          |      |
| (/shared/kb)    |  | Inventory API   |      | (impl-specific)       |      |
| catalog + FAQ   |  | (/shared)       |      |                       |      |
+-----------------+  +-----------------+      +-----------------------+      |
                                                                            |
   Cross-cutting across all agents:  tracing/observability,  guardrails,  evals
```

## Request flow (single-intent)

```
user message
  -> orchestrator classifies intent
  -> dispatch to one specialist agent
  -> specialist retrieves (KB) / calls (API) / recalls (memory)
  -> orchestrator composes reply
  -> guardrails check output
  -> trace emitted
  -> reply to user
```

## Request flow (multi-intent, e.g. eval S11)

```
"Is the Trailbreak jacket waterproof, and where is my order 1003?"
  -> orchestrator decomposes into two sub-tasks
  -> Catalog & Support (RAG) answers the product question
  -> Orders agent answers the order question via the API
  -> orchestrator merges into one coherent reply
```

Each implementation may add a framework-specific diagram in its own folder, but it must remain functionally equivalent to the above.
