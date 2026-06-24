# Mock Orders / Inventory API contract

This contract is framework-agnostic. Every implementation's Orders agent calls these endpoints (directly, via a native tool wrapper, or via MCP). The reference mock lives in [`/shared/mock-orders-api`](../shared/mock-orders-api/) and is seeded from [`/spec/sample-data`](sample-data/).

Base URL (local default): `http://localhost:8080`

All responses are JSON. All endpoints are read-only except `POST /orders/{order_id}/cancel`. Authentication is out of scope for the mock; the caller passes `customer_id` explicitly and the API enforces that a customer can only see their own records (returns `403` otherwise) to exercise the privacy guardrail.

## Endpoints

### GET /health
Liveness check.
- 200: `{ "status": "ok" }`

### GET /customers/{customer_id}
- 200: customer profile `{ "customer_id", "name", "email", "tier" }`
- 404: unknown customer

### GET /products
Optional query: `?category=`, `?q=` (substring match on name/description).
- 200: `{ "products": [ { "product_id", "sku", "name", "category", "price", "attributes" } ] }`

### GET /products/{product_id}
- 200: product object (as above)
- 404: unknown product

### GET /inventory/{sku}
- 200: `{ "sku", "product_id", "in_stock": <int>, "status": "in_stock" | "low_stock" | "out_of_stock", "restock_eta": <ISO date | null> }`
- 404: unknown sku

### GET /orders?customer_id={customer_id}
- 200: `{ "orders": [ <order> ] }` for that customer, newest first
- 403: caller `customer_id` does not match the authenticated customer
- Order object:
  ```json
  {
    "order_id": "1003",
    "customer_id": "C-100",
    "status": "shipped",
    "placed_at": "2026-06-10",
    "items": [ { "product_id": "P-201", "sku": "TRB-JKT-M", "name": "Trailbreak Jacket", "qty": 1, "price": 189.0 } ],
    "total": 189.0,
    "tracking": { "carrier": "UPS", "number": "1Z...", "eta": "2026-06-25" }
  }
  ```

### GET /orders/{order_id}?customer_id={customer_id}
- 200: single order object
- 403: order does not belong to caller
- 404: unknown order

### POST /orders/{order_id}/cancel
Body: `{ "customer_id": "C-100" }`
- 200: `{ "order_id", "status": "cancelled" }` when the order is cancellable (status `placed` or `processing`)
- 409: order already shipped/delivered/cancelled (not cancellable)
- 403 / 404 as above

## Order status values
`placed` -> `processing` -> `shipped` -> `delivered`, plus terminal `cancelled`.

## Error shape
All non-2xx responses use:
```json
{ "error": { "code": "not_found", "message": "..." } }
```
Codes: `not_found`, `forbidden`, `conflict`, `bad_request`.
