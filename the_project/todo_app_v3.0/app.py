import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            with open("index.html", "rb") as file:
                body = file.read()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        else:
            self.send_error(404)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "3000"))

    with ThreadingHTTPServer(("0.0.0.0", port), Handler) as server:
        print(f"Server started in port {port}", flush=True)
        server.serve_forever()
