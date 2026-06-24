# Retail Concierge — Amazon Bedrock AgentCore

An implementation of the [agent-rosetta reference app](../../spec/reference-app.md) using AWS Bedrock AgentCore.

> Status: Planned. This README is the skeleton every implementation shares; fill it in as the implementation lands.

## What this implementation is

The Retail Concierge multi-agent assistant built with Bedrock AgentCore: an orchestrator routing to a Catalog & Support (RAG) agent, an Orders agent (tool/MCP), and a Recommendations agent (memory), with tracing, guardrails, and evals. See the [shared spec](../../spec/reference-app.md) for the authoritative behavior.

## Prerequisites

- TODO (e.g. AWS account, Bedrock model access, AgentCore setup, IAM permissions, region).
- The shared mock Orders API running locally — see [`/shared/mock-orders-api`](../../shared/mock-orders-api/).
- A copy of `.env.example` as `.env` with credentials filled in.

## Setup

```bash
cp .env.example .env
# TODO: configure AWS credentials and provision AgentCore resources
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
| Orchestrator agent | TODO |
| Catalog & Support agent (RAG) | TODO |
| Orders agent (tool/MCP) | TODO |
| Recommendations agent (memory) | TODO |
| Tracing / observability | TODO |
| Guardrails | TODO |
| Evals | TODO |

## Framework-specific notes

- TODO: Bedrock Knowledge Bases for RAG, AgentCore Memory, Guardrails for Bedrock, MCP vs. action groups, CloudWatch/observability, any deviations from the spec.

## Comparison matrix row

| Orchestration model | Tool/MCP support | Memory | RAG/grounding approach | Observability/tracing | Evals | Guardrails | Hosting | Lines of code | Dev-loop ergonomics notes |
|---|---|---|---|---|---|---|---|---|---|
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

Keep this row in sync with [`/docs/comparison.md`](../../docs/comparison.md) and the top-level README.
