# Contributing to agent-rosetta

Thanks for helping build the Rosetta Stone of agent frameworks. The goal is comparability: every implementation builds the *same* app so differences reflect the framework, not the requirements.

## Ground rules

1. **The spec is the contract.** Build to [`/spec/reference-app.md`](spec/reference-app.md), the [API contract](spec/api-contract.md), and the [eval scenarios](spec/eval-scenarios.md). If you must deviate, document it in your implementation README.
2. **Reuse shared assets.** Use the mock API and knowledge base in [`/shared`](shared/). Do not fork the sample data or rewrite the API per implementation.
3. **Keep `/spec` and `/shared` framework-agnostic.** No framework-specific code or dependencies there.
4. **No emoji** in docs or code comments. Keep writing clear and professional.

## Adding a new implementation

1. Create `implementations/<framework-name>/` with `README.md`, `src/`, and `.env.example`.
2. Copy the README skeleton from an existing implementation (e.g. [`langgraph`](implementations/langgraph/README.md)) and adapt it. Keep the "How it maps to the shared spec" and "Comparison matrix row" sections.
3. Implement all four agents and the cross-cutting concerns. Meet the [definition of done](spec/reference-app.md#8-definition-of-done-per-implementation).
4. Run the [eval scenarios](spec/eval-scenarios.md) and record results.
5. Fill in your row in three places, keeping them identical:
   - your implementation README,
   - [`/docs/comparison.md`](docs/comparison.md),
   - the top-level [`README.md`](README.md) matrix and status table.

## Updating an existing implementation

- Keep the three matrix copies in sync.
- If you change shared data or the API contract, update [`/spec`](spec/) and [`/shared`](shared/) together and note the impact on existing implementations.

## Style

- Markdown: ATX headings, fenced code blocks, relative links between repo files.
- Secrets live only in `.env` (gitignored). Update `.env.example` when you add a variable.
- Commit messages: imperative mood, scoped where useful (e.g. `langgraph: add orders agent`).

## Issues and PRs

Use the templates in [`.github/ISSUE_TEMPLATE`](.github/ISSUE_TEMPLATE/). PRs should describe what changed, which spec sections it touches, and eval results for implementation work.
