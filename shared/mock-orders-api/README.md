# Mock Orders / Inventory API

Zero-dependency reference implementation of the contract in [`/spec/api-contract.md`](../../spec/api-contract.md). Every implementation's Orders agent calls this same server so the Orders agent behaves identically across frameworks.

## Run

```bash
python server.py            # http://localhost:8080
PORT=9000 python server.py  # custom port
```

No dependencies beyond the Python 3.8+ standard library. Data is seeded at startup from [`/spec/sample-data`](../../spec/sample-data/).

## Quick check

```bash
curl http://localhost:8080/health
curl "http://localhost:8080/orders/1003?customer_id=C-100"
curl "http://localhost:8080/inventory/SMT-TNT-2P"
curl -X POST http://localhost:8080/orders/1005/cancel \
  -H 'Content-Type: application/json' -d '{"customer_id":"C-100"}'
```

## MCP

Where a framework supports MCP, wrap these endpoints as MCP tools rather than calling HTTP directly, and note that in the implementation README. The semantics (including the `403` privacy guardrail and `409` cancel conflict) must be preserved either way.

## Notes

- State is in-memory: cancellations reset when the server restarts.
- The `403` responses (requesting another customer's order) and `409` (cancelling a shipped order) exist to exercise the guardrail and conflict eval scenarios (S6, S8).
