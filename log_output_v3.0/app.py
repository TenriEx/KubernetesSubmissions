import os
import uuid
import time
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


random_string = str(uuid.uuid4())


def get_status():
    timestamp = datetime.now(timezone.utc).isoformat(
        timespec="milliseconds"
    ).replace("+00:00", "Z")

    return f"{timestamp}: {random_string}"


def log_output():
    while True:
        print(get_status(), flush=True)
        time.sleep(5)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            body = get_status().encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        else:
            self.send_error(404)


if __name__ == "__main__":
    port = int(os.getenv("PORT", "3000"))

    threading.Thread(target=log_output, daemon=True).start()

    with ThreadingHTTPServer(("0.0.0.0", port), Handler) as server:
        server.serve_forever()
