import json
from http.server import BaseHTTPRequestHandler, HTTPServer


def calculate_sum(a: int, b: int) -> int:
    return a + b


class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"status": "ok"})
        elif self.path == "/":
            self._send_json(
                200,
                {"service": "sample-app", "message": "Hello from GitLab CI/CD!"},
            )
        else:
            self._send_json(404, {"error": "not found"})

    def _send_json(self, code: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), AppHandler)
    print("Starting sample-app on port 8080...")
    server.serve_forever()
