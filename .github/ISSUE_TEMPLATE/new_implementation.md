---
name: New implementation
about: Propose or track a new framework implementation of the reference app
title: "[impl] <framework name>"
labels: implementation
---

## Framework

Which framework / cloud, and a link to its docs.

## Plan

How you intend to realize each part of the spec:

- Orchestrator:
- Catalog & Support (RAG):
- Orders agent (tool/MCP):
- Recommendations (memory):
- Tracing / observability:
- Guardrails:
- Evals:

## Definition of done checklist

- [ ] Folder `implementations/<name>/` with README, `src/`, `.env.example`
- [ ] All four agents implemented and routing correctly
- [ ] RAG grounded in `/shared/knowledge-base` with citations
- [ ] Orders agent uses the shared API contract (MCP where supported)
- [ ] Memory persists across sessions
- [ ] Tracing, guardrails, evals wired up
- [ ] Eval scenarios run and recorded
- [ ] Comparison matrix row filled in (README, `/docs/comparison.md`, top-level README)

## Notes / open questions
