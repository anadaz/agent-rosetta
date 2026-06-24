"""Mock Orders / Inventory API for agent-rosetta.

A zero-dependency reference implementation of the contract in
/spec/api-contract.md. Every implementation's Orders agent can call this
same server so behavior is identical across frameworks.

Run:
    python server.py            # serves on http://localhost:8080
    PORT=9000 python server.py  # custom port

Data is seeded from /spec/sample-data at startup.
"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

SPEC_DATA = Path(__file__).resolve().parents[2] / "spec" / "sample-data"


def _load(name):
    with open(SPEC_DATA / name, "r", encoding="utf-8") as fh:
        return json.load(fh)


CUSTOMERS = {c["customer_id"]: c for c in _load("customers.json")["customers"]}
PRODUCTS = {p["product_id"]: p for p in _load("products.json")["products"]}
INVENTORY = {i["sku"]: i for i in _load("inventory.json")["inventory"]}
ORDERS = {o["order_id"]: o for o in _load("orders.json")["orders"]}

CANCELLABLE = {"placed", "processing"}


def _err(code, message):
    return {"error": {"code": code, "message": message}}


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # quieter logs
        pass

    def do_GET(self):
        url = urlparse(self.path)
        parts = [p for p in url.path.split("/") if p]
        query = parse_qs(url.query)

        if parts == ["health"]:
            return self._send(200, {"status": "ok"})

        if len(parts) == 2 and parts[0] == "customers":
            cust = CUSTOMERS.get(parts[1])
            if not cust:
                return self._send(404, _err("not_found", "unknown customer"))
            return self._send(200, {k: cust[k] for k in ("customer_id", "name", "email", "tier")})

        if parts == ["products"]:
            items = list(PRODUCTS.values())
            category = query.get("category", [None])[0]
            q = query.get("q", [None])[0]
            if category:
                items = [p for p in items if p["category"] == category]
            if q:
                ql = q.lower()
                items = [p for p in items if ql in p["name"].lower()]
            return self._send(200, {"products": items})

        if len(parts) == 2 and parts[0] == "products":
            product = PRODUCTS.get(parts[1])
            if not product:
                return self._send(404, _err("not_found", "unknown product"))
            return self._send(200, product)

        if len(parts) == 2 and parts[0] == "inventory":
            inv = INVENTORY.get(parts[1])
            if not inv:
                return self._send(404, _err("not_found", "unknown sku"))
            return self._send(200, inv)

        if parts == ["orders"]:
            customer_id = query.get("customer_id", [None])[0]
            if not customer_id:
                return self._send(400, _err("bad_request", "customer_id required"))
            orders = [o for o in ORDERS.values() if o["customer_id"] == customer_id]
            orders.sort(key=lambda o: o["placed_at"], reverse=True)
            return self._send(200, {"orders": orders})

        if len(parts) == 2 and parts[0] == "orders":
            customer_id = query.get("customer_id", [None])[0]
            order = ORDERS.get(parts[1])
            if not order:
                return self._send(404, _err("not_found", "unknown order"))
            if customer_id != order["customer_id"]:
                return self._send(403, _err("forbidden", "order does not belong to caller"))
            return self._send(200, order)

        return self._send(404, _err("not_found", "no such route"))

    def do_POST(self):
        url = urlparse(self.path)
        parts = [p for p in url.path.split("/") if p]
        length = int(self.headers.get("Content-Length", 0))
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            return self._send(400, _err("bad_request", "invalid JSON"))

        if len(parts) == 3 and parts[0] == "orders" and parts[2] == "cancel":
            order = ORDERS.get(parts[1])
            customer_id = body.get("customer_id")
            if not order:
                return self._send(404, _err("not_found", "unknown order"))
            if customer_id != order["customer_id"]:
                return self._send(403, _err("forbidden", "order does not belong to caller"))
            if order["status"] not in CANCELLABLE:
                return self._send(409, _err("conflict", f"order is {order['status']} and cannot be cancelled"))
            order["status"] = "cancelled"
            return self._send(200, {"order_id": order["order_id"], "status": "cancelled"})

        return self._send(404, _err("not_found", "no such route"))


def main():
    port = int(os.environ.get("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(f"Mock Orders/Inventory API listening on http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()


if __name__ == "__main__":
    main()
