# Shared assets

Framework-agnostic assets reused by every implementation. Do not put framework-specific code here.

- [`mock-orders-api/`](mock-orders-api/) — the mock Orders/Inventory API (contract in [`/spec/api-contract.md`](../spec/api-contract.md)).
- [`knowledge-base/`](knowledge-base/) — the seed documents the Catalog & Support agent retrieves over:
  - [`catalog/`](knowledge-base/catalog/) — one prose doc per product.
  - [`policies/`](knowledge-base/policies/) — returns, shipping, and FAQ docs.

The prose catalog docs and the structured [`/spec/sample-data/products.json`](../spec/sample-data/products.json) describe the same products and must stay consistent. When you add a product, update both.
