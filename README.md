# agent-rosetta

One reference application — a "Retail Concierge" multi-agent RAG assistant — implemented across many agent frameworks and clouds, so the implementations can be compared side by side.

Like the Rosetta Stone carried one decree in three scripts, this repo carries one known application expressed in many agent "languages." Learn the app once, then read each implementation to see how the same concepts map from one framework to another.

## Architecture of the reference app

Every implementation builds the same system: an orchestrator that routes requests to three specialist agents, each backed by shared data and a shared mock API.

```
                          +---------------------------+
            user  ----->  |     Orchestrator agent    |
                          |  (routes / decomposes)    |
                          +-------------+-------------+
                                        |
            +---------------------------+---------------------------+
            |                           |                           |
            v                           v                           v
   +-----------------+        +-----------------+        +---------------------+
   | Catalog &       |        |  Orders agent   |        | Recommendations     |
   | Support agent   |        |                 |        | agent               |
   |                 |        |  tool / MCP --> |        |                     |
   | RAG over KB:    |        |  Orders &       |        | persistent memory   |
   | catalog + FAQ   |        |  Inventory API  |        | of customer context |
   +-----------------+        +-----------------+        +---------------------+
            |                           |                           |
            v                           v                           v
   +------------------------------------------------------------------------+
   |  Shared knowledge base (/shared)        Shared mock Orders API (/shared) |
   +------------------------------------------------------------------------+

   Cross-cutting (all agents): tracing / observability, guardrails, evals
```

See [/docs](docs/) for larger diagrams and [/spec/reference-app.md](spec/reference-app.md) for the full, framework-agnostic specification.

## Why this repo

Agent frameworks all solve the same problems — orchestration, tool calling, retrieval, memory, observability, guardrails, evaluation — but each names and shapes them differently. That makes it hard to tell whether a difference you read about is fundamental or just vocabulary.

agent-rosetta fixes the application and varies only the framework. You can:

- Learn one stack deeply by building the reference app in it.
- Map concepts across stacks: find the same agent in two folders and diff how each does routing, RAG, memory, or tracing.
- Make grounded choices: the comparison matrix below turns "which framework" into a concrete, like-for-like comparison.

## Comparison matrix

Implementations are rows; capabilities are columns. Rows are filled with `TODO` until each implementation lands.

| Implementation | Orchestration model | Tool/MCP support | Memory | RAG/grounding approach | Observability/tracing | Evals | Guardrails | Hosting | Lines of code | Dev-loop ergonomics notes |
|---|---|---|---|---|---|---|---|---|---|---|
| Microsoft Agent Framework | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| Amazon Bedrock AgentCore | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| LangGraph | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

The full, annotated version of this table lives in [/docs/comparison.md](docs/comparison.md).

## Status

| Implementation | Status |
|---|---|
| Microsoft Agent Framework | Planned |
| Amazon Bedrock AgentCore | Planned |
| LangGraph | Planned |
| CrewAI | Planned (room to add) |
| OpenAI Agents | Planned (room to add) |
| Strands | Planned (room to add) |

## How to run

The shared spec, sample data, knowledge base, and mock API are framework-agnostic and live in [/spec](spec/) and [/shared](shared/). Each implementation has its own setup and run instructions:

- [Microsoft Agent Framework](implementations/microsoft-agent-framework/README.md)
- [Amazon Bedrock AgentCore](implementations/amazon-bedrock-agentcore/README.md)
- [LangGraph](implementations/langgraph/README.md)

Start with [/spec/reference-app.md](spec/reference-app.md) to understand what every implementation must do, then pick a folder.

## Repository structure

```
agent-rosetta/
  spec/                         Framework-agnostic specification
    reference-app.md            Use case, agents, behavior, eval scenarios
    api-contract.md             Mock Orders/Inventory API contract
    eval-scenarios.md           Shared evaluation scenarios
    sample-data/                Customers, orders, inventory seed data
  shared/                       Reusable assets for every implementation
    mock-orders-api/            Mock Orders/Inventory API
    knowledge-base/             Seed catalog + policy/FAQ docs for RAG
  implementations/
    microsoft-agent-framework/  Microsoft Foundry / Agent Framework
    amazon-bedrock-agentcore/   AWS Bedrock AgentCore
    langgraph/                  LangGraph
  docs/                         comparison.md, architecture diagrams
  .github/                      Issue templates, CI workflow stub
  README.md  LICENSE  CONTRIBUTING.md  .gitignore
```

## License

[MIT](LICENSE)
