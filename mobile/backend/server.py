#!/usr/bin/env python3
"""Kaskad Mobile Exact Math Service mobile-local backend. Python 3.10+, stdlib only; no network dependency."""
from __future__ import annotations
import json, os, platform, threading
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from runtime_v1 import read_json_request, send_json, error_payload, create_loopback_server

PRODUCT = "Kaskad Mobile Exact Math Service"
VERSION = "0.1.0"
ROOT = Path(os.environ.get("IVAN_VHS_MOBILE_WORKSPACE", str(Path.home() / "IvanVHS"))).resolve()
MAX_BODY = 65536
from fractions import Fraction
def execute(req):
    if req["operation"]!="math.rational": raise ValueError("unsupported operation")
    a,b=req.get("numerator"),req.get("denominator")
    if type(a) is not int or type(b) is not int or abs(a)>10**12 or abs(b)>10**12 or b==0: raise ValueError("bounded integer numerator and nonzero denominator required")
    q=Fraction(a,b)
    return {"input":{"numerator":a,"denominator":b},"canonical":{"numerator":q.numerator,"denominator":q.denominator},"decimal":float(q),"exact":True,"proof_status":"arithmetic result only; no theorem claim"}

class Handler(BaseHTTPRequestHandler):
    server_version = PRODUCT.replace(" ", "-") + "/" + VERSION
    def reply(self, code, data):
        return send_json(self, code, data)

    def do_GET(self):
        if self.path == "/health":
            return self.reply(200, {"ok": True, "product": PRODUCT, "version": VERSION})
        if self.path == "/v1/capabilities":
            return self.reply(200, {"product": PRODUCT, "version": VERSION, "operations": ["math.rational"], "workspace": str(ROOT)})
        return self.reply(404, {"error": "not_found"})
    def do_POST(self):
        if self.path != "/v1/execute": return self.reply(404, {"error":"not_found"})
        try:
            req = read_json_request(self, MAX_BODY)
            result = execute(req)
            return self.reply(200, {"ok": True, "result": result})
        except Exception as e:
            status, payload = error_payload(e)
            return self.reply(status, payload)

    def log_message(self, fmt, *args): pass

def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    host = os.environ.get("IVAN_VHS_BIND", "127.0.0.1")
    port = int(os.environ.get("IVAN_VHS_PORT", "8765"))
    try:
        server = create_loopback_server(Handler, host, port)
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from error

    print(f"{PRODUCT} mobile backend listening at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
