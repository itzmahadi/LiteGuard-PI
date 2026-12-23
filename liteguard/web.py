"""Local-only HTTP interface for LiteGuard-PI."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import argparse

from .analyzer import MAX_TEXT_LENGTH, analyze

_UI_FILE = Path(__file__).with_name("web_ui") / "index.html"


class LiteGuardHandler(BaseHTTPRequestHandler):
    server_version = "LiteGuard-PI"
    sys_version = ""

    def _send(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; img-src 'self' data:; base-uri 'none'; frame-ancestors 'none'")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path not in ("/", "/index.html"):
            self._send(404, b"Not found", "text/plain; charset=utf-8")
            return
        try:
            body = _UI_FILE.read_bytes()
        except OSError:
            self._send(500, b"Interface file unavailable", "text/plain; charset=utf-8")
            return
        self._send(200, body, "text/html; charset=utf-8")

    def do_POST(self) -> None:
        if self.path != "/api/analyze":
            self._send(404, b'{"error":"Not found"}', "application/json; charset=utf-8")
            return
        if self.headers.get("Content-Type", "").split(";", 1)[0].strip().lower() != "application/json":
            self._json_error(415, "Content-Type must be application/json")
            return
        try:
            length = int(self.headers.get("Content-Length", ""))
        except ValueError:
            self._json_error(400, "A valid Content-Length is required")
            return
        if length < 0 or length > MAX_TEXT_LENGTH * 4 + 1024:
            self._json_error(413, "Request body is too large")
            return
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeError, json.JSONDecodeError):
            self._json_error(400, "Request body must be valid UTF-8 JSON")
            return
        if not isinstance(payload, dict) or not isinstance(payload.get("text"), str):
            self._json_error(400, "JSON body must contain a string field named text")
            return
        if len(payload["text"]) > MAX_TEXT_LENGTH:
            self._json_error(413, f"Text exceeds the {MAX_TEXT_LENGTH}-character limit")
            return
        result = analyze(payload["text"])
        body = json.dumps(result.to_dict(), ensure_ascii=False).encode("utf-8")
        self._send(200, body, "application/json; charset=utf-8")

    def _json_error(self, status: int, message: str) -> None:
        body = json.dumps({"error": message}).encode("utf-8")
        self._send(status, body, "application/json; charset=utf-8")

    def log_message(self, format: str, *args) -> None:
        # Keep console output minimal; never log submitted prompt text.
        super().log_message(format, *args)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the local LiteGuard-PI web interface.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="Port (default: 8765)")
    args = parser.parse_args()
    if args.host not in ("127.0.0.1", "localhost", "::1"):
        parser.error("For safety, the web interface only supports loopback addresses.")
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    server = ThreadingHTTPServer((args.host, args.port), LiteGuardHandler)
    print(f"LiteGuard-PI is running locally at http://{args.host}:{server.server_port}")
    print("Press Ctrl+C to stop. Submitted text is processed locally and not stored.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\\nStopping LiteGuard-PI.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
