"""Local calculator demo with mock accounts and in-memory sessions."""

import json
import math
import secrets
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

import calculator


USERS = {"demo": "calcula123", "ana": "calcula456"}
OPERATIONS = {
    "add": calculator.add,
    "subtract": calculator.subtract,
    "multiply": calculator.multiply,
    "divide": calculator.divide,
    "power": calculator.power,
    "sqrt": calculator.sqrt,
    "modulo": calculator.modulo,
}
WEB = Path(__file__).resolve().parent / "web"
FILES = {
    "/": ("index.html", "text/html"),
    "/static/app.js": ("app.js", "text/javascript"),
    "/static/style.css": ("style.css", "text/css"),
}


def calculate(data):
    name = data.get("operation")
    if not isinstance(name, str) or name not in OPERATIONS:
        raise ValueError
    keys = ("a",) if name == "sqrt" else ("a", "b")
    operands = [data.get(key) for key in keys]
    if any(type(x) not in (int, float) or not math.isfinite(x) for x in operands):
        raise ValueError
    result = OPERATIONS[name](*operands)
    if not math.isfinite(result):
        raise ValueError
    return result


class Handler(BaseHTTPRequestHandler):
    def respond(self, status, body, content_type, cookie=None):
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        if cookie is not None:
            self.send_header("Set-Cookie", f"session={cookie}; Path=/; HttpOnly; SameSite=Strict")
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, status, data, cookie=None):
        self.respond(status, json.dumps(data).encode(), "application/json", cookie)

    def session_id(self):
        cookies = SimpleCookie()
        try:
            cookies.load(self.headers.get("Cookie", ""))
        except CookieError:
            return None
        return cookies["session"].value if "session" in cookies else None

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/session":
            username = self.server.sessions.get(self.session_id())
            return self.send_json(200, {"username": username})
        if path in FILES:
            filename, content_type = FILES[path]
            try:
                body = (WEB / filename).read_bytes()
            except FileNotFoundError:
                return self.send_error(404)
            return self.respond(200, body, content_type)
        self.send_json(404, {"error": "Ruta desconocida"})

    def do_POST(self):
        path = urlsplit(self.path).path
        sessions = self.server.sessions
        token = self.session_id()
        if path == "/api/calculate" and token not in sessions:
            return self.send_json(401, {"error": "Iniciá sesión para calcular"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 16384:
                raise ValueError
            data = json.loads(self.rfile.read(size).decode())
            if not isinstance(data, dict):
                raise ValueError
        except (ValueError, RecursionError):
            return self.send_json(400, {"error": "Solicitud inválida"})

        if path == "/api/login":
            username = data.get("username")
            if not isinstance(username, str) or not isinstance(data.get("password"), str):
                return self.send_json(400, {"error": "Ingresá usuario y contraseña"})
            if USERS.get(username) != data["password"]:
                return self.send_json(401, {"error": "Usuario o contraseña incorrectos"})
            sessions.pop(token, None)
            token = secrets.token_urlsafe(32)
            sessions[token] = username
            return self.send_json(200, {"username": username}, token)
        if path == "/api/logout":
            sessions.pop(token, None)
            return self.send_json(200, {}, "; Max-Age=0")
        if path == "/api/calculate":
            try:
                result = calculate(data)
            except ZeroDivisionError:
                return self.send_json(400, {"error": "No se puede dividir por cero"})
            except (ValueError, OverflowError):
                return self.send_json(400, {"error": "Operación o valores inválidos"})
            return self.send_json(200, {"result": result})
        self.send_json(404, {"error": "Ruta desconocida"})


def create_server(port=8000):
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    server.sessions = {}
    return server


if __name__ == "__main__":
    with create_server() as server:
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
