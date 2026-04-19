import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            health_check_header = self.headers.get("X-Health-Check", "")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("X-Health-Check-Received", health_check_header)
            self.end_headers()
            self.wfile.write(json.dumps({"status": "healthy", "service": "service1"}).encode())
        elif self.path.startswith("/users"):
            users = [
                {"id": 1, "name": "John Doe", "email": "john@example.com"},
                {"id": 2, "name": "Jane Smith", "email": "jane@example.com"}
            ]
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(users).encode())
        else:
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"service": "service1", "path": self.path}).encode())

    def log_message(self, format, *args):
        print(f"[Service1] {args[0]}")

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("Service1 running on port 8080")
    server.serve_forever()
