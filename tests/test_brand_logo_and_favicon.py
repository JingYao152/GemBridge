"""Unit tests for GemBridge brand assets, /favicon.ico, /favicon.svg, and MCP serverInfo.icons."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
import secrets
import tempfile
import unittest

from starlette.applications import Starlette

from gateway import task_gateway


REPO_ROOT = Path(__file__).resolve().parent.parent


async def _asgi_request(
    app: Starlette,
    method: str,
    path: str,
    *,
    headers: dict[str, str] | None = None,
    body: bytes = b"",
) -> tuple[int, dict[str, str], bytes]:
    raw_headers = [(b"host", b"127.0.0.1:8787")]
    for k, v in (headers or {}).items():
        raw_headers.append((k.lower().encode("latin-1"), v.encode("latin-1")))
    scope = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": method,
        "scheme": "http",
        "path": path,
        "raw_path": path.encode("ascii"),
        "query_string": b"",
        "headers": raw_headers,
        "client": ("127.0.0.1", 55555),
        "server": ("127.0.0.1", 8787),
    }

    sent = False

    async def receive():
        nonlocal sent
        if not sent:
            sent = True
            return {"type": "http.request", "body": body, "more_body": False}
        return {"type": "http.request", "body": b"", "more_body": False}

    status = 500
    resp_headers: dict[str, str] = {}
    chunks: list[bytes] = []

    async def send(msg):
        nonlocal status
        if msg["type"] == "http.response.start":
            status = int(msg["status"])
            for hk, hv in msg.get("headers", []):
                resp_headers[hk.decode("latin-1").lower()] = hv.decode("latin-1")
        elif msg["type"] == "http.response.body":
            chunks.append(msg.get("body", b""))

    await app(scope, receive, send)
    return status, resp_headers, b"".join(chunks)


class TestBrandLogoAndFavicon(unittest.TestCase):
    def test_repo_logo_svg_exists(self) -> None:
        logo_path = REPO_ROOT / "assets" / "logo.svg"
        self.assertTrue(logo_path.is_file(), "assets/logo.svg must exist")
        text = logo_path.read_text(encoding="utf-8")
        self.assertIn("<svg", text)
        self.assertIn("</svg>", text)

    def test_favicon_routes_and_mcp_server_info_icons(self) -> None:
        with tempfile.TemporaryDirectory(prefix="gb_brand_") as td:
            root = Path(td).resolve()
            ws, home = root / "ws", root / "home"
            ws.mkdir()
            home.mkdir()
            tok = "tok_" + secrets.token_hex(24)
            public_url = "https://gembridge-demo.example.ts.net"
            app = task_gateway.create_app(
                home_dir=home,
                env_overrides={
                    "TASK_GATEWAY_TOKEN": tok,
                    "TASK_GATEWAY_WORKSPACE_ROOT": str(ws),
                    "TASK_GATEWAY_PUBLIC_URL": public_url,
                },
            )
            try:
                async def _run() -> None:
                    # Public /favicon.ico works without auth and through reverse proxy headers
                    st_ico, hdr_ico, body_ico = await _asgi_request(
                        app,
                        "GET",
                        "/favicon.ico",
                        headers={"x-forwarded-for": "203.0.113.10"},
                    )
                    self.assertEqual(st_ico, 200)
                    self.assertIn("image/x-icon", hdr_ico.get("content-type", ""))
                    self.assertEqual(hdr_ico.get("x-content-type-options"), "nosniff")
                    self.assertTrue(body_ico.startswith(b"\x00\x00\x01\x00"))

                    # Public /favicon.svg works without auth
                    st_svg, hdr_svg, body_svg = await _asgi_request(app, "GET", "/favicon.svg")
                    self.assertEqual(st_svg, 200)
                    self.assertIn("image/svg+xml", hdr_svg.get("content-type", ""))
                    self.assertIn(b"<svg", body_svg)

                    # MCP initialize exposes MCP 2025-11-25 serverInfo.icons
                    payload = json.dumps(
                        {
                            "jsonrpc": "2.0",
                            "id": 1,
                            "method": "initialize",
                            "params": {
                                "protocolVersion": "2025-11-25",
                                "capabilities": {},
                                "clientInfo": {"name": "unit-test", "version": "1.0"},
                            },
                        }
                    ).encode("utf-8")
                    st_mcp, _hdr_mcp, body_mcp = await _asgi_request(
                        app,
                        "POST",
                        "/mcp",
                        headers={
                            "authorization": f"Bearer {tok}",
                            "content-type": "application/json",
                            "accept": "application/json",
                        },
                        body=payload,
                    )
                    self.assertEqual(st_mcp, 200)
                    res = json.loads(body_mcp.decode("utf-8"))
                    server_info = res["result"]["serverInfo"]
                    icons = server_info.get("icons")
                    self.assertIsInstance(icons, list)
                    self.assertGreaterEqual(len(icons), 3)
                    srcs = [item["src"] for item in icons]
                    self.assertIn(f"{public_url}/favicon.svg", srcs)
                    self.assertIn(f"{public_url}/favicon.ico", srcs)
                    self.assertTrue(any(s.startswith("data:image/svg+xml;base64,") for s in srcs))

                asyncio.run(_run())
            finally:
                app.state.ctx.flush_and_close_log_handles()


if __name__ == "__main__":
    unittest.main()
