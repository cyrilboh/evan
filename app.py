from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"evan is running")

if __name__ == "__main__":
    print(f"Starting evan on port 5082")
    HTTPServer(("127.0.0.1", 5082), Handler).serve_forever()
