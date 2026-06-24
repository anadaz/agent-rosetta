# Comparison matrix

The annotated version of the matrix in the top-level README. Implementations are rows; capabilities are columns. Fill in each row as the implementation lands, then mirror the summary row into the implementation's own README and the top-level README so the three stay consistent.

## What each column means

- **Orchestration model** — how the orchestrator routes/decomposes (supervisor, graph, planner, handoffs, etc.).
- **Tool/MCP support** — how the Orders agent calls the API: native tool/function calling, MCP, or action groups; note which.
- **Memory** — how persistent customer memory is stored and recalled across sessions.
- **RAG/grounding approach** — retriever, index/store, chunking, and how citations are produced.
- **Observability/tracing** — the tracing backend and what shows up in a trace.
- **Evals** — native harness, custom script, or manual; which of the [eval scenarios](../spec/eval-scenarios.md) pass.
- **Guardrails** — input/output guardrail mechanism.
- **Hosting** — where it runs (local, managed cloud service, container).
- **Lines of code** — rough LOC for the implementation (exclude shared assets).
- **Dev-loop ergonomics notes** — setup friction, iteration speed, debugging, docs quality.

## Matrix

| Implementation | Orchestration model | Tool/MCP support | Memory | RAG/grounding approach | Observability/tracing | Evals | Guardrails | Hosting | Lines of code | Dev-loop ergonomics notes |
|---|---|---|---|---|---|---|---|---|---|---|
| Microsoft Agent Framework | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| Amazon Bedrock AgentCore | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |
| LangGraph | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

Planned additions (not yet started): CrewAI, OpenAI Agents, Strands.
