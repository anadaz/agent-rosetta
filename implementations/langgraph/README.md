# Retail Concierge — LangGraph

An implementation of the [agent-rosetta reference app](../../spec/reference-app.md) using LangGraph.

> Status: Planned. This README is the skeleton every implementation shares; fill it in as the implementation lands.

## What this implementation is

The Retail Concierge multi-agent assistant built with LangGraph: an orchestrator graph routing to a Catalog & Support (RAG) node, an Orders node (tool/MCP), and a Recommendations node (memory), with tracing, guardrails, and evals. See the [shared spec](../../spec/reference-app.md) for the authoritative behavior.

## Prerequisites

- TODO (e.g. Python version, an LLM provider key, optional LangSmith for tracing).
- The shared mock Orders API running locally — see [`/shared/mock-orders-api`](../../shared/mock-orders-api/).
- A copy of `.env.example` as `.env` with credentials filled in.

## Setup

```bash
cp .env.example .env
# TODO: create a virtualenv and install dependencies (langgraph, langchain, ...)
```

## How to run

```bash
# 1. Start the shared mock API
python ../../shared/mock-orders-api/server.py

# 2. TODO: run this implementation
```

## How it maps to the shared spec

| Spec concept | This implementation |
|---|---|
| Orchestrator agent | TODO (supervisor / router node) |
| Catalog & Support agent (RAG) | TODO |
| Orders agent (tool/MCP) | TODO |
| Recommendations agent (memory) | TODO (LangGraph checkpointer / store) |
| Tracing / observability | TODO (LangSmith) |
| Guardrails | TODO |
| Evals | TODO |

## Framework-specific notes

- TODO: graph topology, checkpointer/store for memory, MCP adapter vs. native tools, LangSmith tracing, any deviations from the spec.

## Comparison matrix row

| Orchestration model | Tool/MCP support | Memory | RAG/grounding approach | Observability/tracing | Evals | Guardrails | Hosting | Lines of code | Dev-loop ergonomics notes |
|---|---|---|---|---|---|---|---|---|---|
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

Keep this row in sync with [`/docs/comparison.md`](../../docs/comparison.md) and the top-level README.
