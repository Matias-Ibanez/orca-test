import json
import threading
import unittest
from http.cookiejar import CookieJar
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPCookieProcessor, ProxyHandler, Request, build_opener

from calculator_web import create_server


WEB = Path(__file__).resolve().parent / "web"


class CalculatorWebTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server = create_server(port=0)
        cls.addClassCleanup(server.server_close)
        cls.base_url = f"http://127.0.0.1:{server.server_port}"
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        cls.addClassCleanup(thread.join)
        cls.addClassCleanup(server.shutdown)

    def setUp(self):
        self.client = build_opener(ProxyHandler({}), HTTPCookieProcessor(CookieJar()))

    def fetch(self, request):
        try:
            return self.client.open(request, timeout=5)
        except HTTPError as error:
            return error

    def api(self, endpoint, payload=None, status=200):
        request = Request(self.base_url + "/api/" + endpoint)
        if payload is not None:
            request.data = json.dumps(payload).encode()
            request.add_header("Content-Type", "application/json")
        with self.fetch(request) as response:
            body = response.read()
            self.assertEqual(response.status, status, body)
            self.assertEqual(response.headers.get_content_type(), "application/json")
            data = json.loads(body)
            if status >= 400:
                self.assertIsInstance(data["error"], str)
                self.assertTrue(data["error"].strip())
            return data

    def login(self):
        credentials = {"username": "demo", "password": "calcula123"}
        self.assertEqual(self.api("login", credentials), {"username": "demo"})
        self.assertEqual(self.api("session"), {"username": "demo"})

    def test_invalid_credentials_leave_session_anonymous(self):
        for username, password in [("demo", "wrong"), ("unknown", "calcula123")]:
            with self.subTest(username=username):
                self.api("login", {"username": username, "password": password}, 401)
                self.assertEqual(self.api("session"), {"username": None})

    def test_calculation_requires_active_session(self):
        params = {"operation": "add", "a": 1, "b": 2}
        self.assertEqual(self.api("session"), {"username": None})
        self.api("calculate", params, 401)
        self.login()
        self.assertEqual(self.api("calculate", params), {"result": 3})
        self.assertEqual(self.api("logout", {}), {})
        self.assertEqual(self.api("session"), {"username": None})
        self.api("calculate", params, 401)

    def test_operations(self):
        self.login()
        for operation, a, b, expected in [
            ("add", -2, 3.5, 1.5),
            ("subtract", 2, 7, -5),
            ("multiply", -3, 4, -12),
            ("divide", 7, 2, 3.5),
            ("power", 2, 5, 32),
            ("modulo", 17, 5, 2),
            ("sqrt", 81, None, 9),
        ]:
            with self.subTest(operation=operation):
                payload = {"operation": operation, "a": a}
                if b is not None:
                    payload["b"] = b
                self.assertEqual(self.api("calculate", payload), {"result": expected})

    def test_invalid_calculations(self):
        self.login()
        for payload in [
            {},
            {"operation": "unknown", "a": 1, "b": 2},
            {"operation": "add", "a": 1},
            {"operation": "multiply", "a": "abc", "b": 2},
            {"operation": "divide", "a": 1, "b": 0},
            {"operation": "modulo", "a": 1, "b": 0},
            {"operation": "sqrt", "a": -1},
            {"operation": "power", "a": -1, "b": 0.5},
        ]:
            with self.subTest(payload=payload):
                self.api("calculate", payload, 400)

    def test_index_and_linked_assets(self):
        with self.fetch(self.base_url + "/") as response:
            self.assertEqual(response.status, 200, response.url)
            self.assertEqual(response.headers.get_content_type(), "text/html")
            html = response.read()
            self.assertEqual(html, (WEB / "index.html").read_bytes())

        for name, types in [
            ("app.js", {"text/javascript", "application/javascript"}),
            ("style.css", {"text/css"}),
        ]:
            with self.subTest(asset=name):
                path = "/static/" + name
                self.assertIn(path.encode(), html)
                with self.fetch(self.base_url + path) as response:
                    self.assertEqual(response.status, 200, response.url)
                    self.assertIn(response.headers.get_content_type(), types)
                    content = response.read()
                    self.assertTrue(content.strip())
                    self.assertEqual(content, (WEB / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
