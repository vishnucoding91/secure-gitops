import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def route(path):
    if path == "/healthz":
        return 200, {"status": "ok"}
    if path == "/":
        return 200, {"message": "Hello from GitOps"}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code, body = route(self.path)
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
