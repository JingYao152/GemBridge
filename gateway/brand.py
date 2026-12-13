#!/usr/bin/env python3
"""Embedded GemBridge brand icon assets for /favicon.ico, /favicon.svg, and MCP serverInfo.icons."""

from __future__ import annotations

import base64
from typing import Any

FAVICON_SVG: str = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" fill="none">'
    "<defs>"
    '<linearGradient id="bg" x1="32" y1="2" x2="32" y2="62" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#272A34"/>'
    '<stop offset="100%" stop-color="#0F1117"/>'
    "</linearGradient>"
    '<linearGradient id="ar" x1="32" y1="14" x2="32" y2="47" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#22D3EE"/>'
    '<stop offset="55%" stop-color="#3B82F6"/>'
    '<stop offset="100%" stop-color="#1D4ED8"/>'
    "</linearGradient>"
    '<linearGradient id="dk" x1="32" y1="45" x2="32" y2="54" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#E2E8F0"/>'
    '<stop offset="100%" stop-color="#64748B"/>'
    "</linearGradient>"
    '<linearGradient id="gm" x1="22" y1="9" x2="42" y2="27" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#67E8F9"/>'
    '<stop offset="50%" stop-color="#38BDF8"/>'
    '<stop offset="100%" stop-color="#7C3AED"/>'
    "</linearGradient>"
    "</defs>"
    '<rect x="2" y="2" width="60" height="60" rx="15" fill="url(#bg)"/>'
    '<rect x="3.5" y="3.5" width="57" height="57" rx="13.5" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="1"/>'
    '<path d="M14 46V33a18 18 0 0 1 10.6-16.4" stroke="url(#ar)" stroke-width="4.8"/>'
    '<path d="M50 46V33a18 18 0 0 0-10.6-16.4" stroke="url(#ar)" stroke-width="4.8"/>'
    '<path d="M21.5 46V33a10.5 10.5 0 0 1 6.4-9.6" stroke="url(#ar)" stroke-width="4.4"/>'
    '<path d="M42.5 46V33a10.5 10.5 0 0 0-6.4-9.6" stroke="url(#ar)" stroke-width="4.4"/>'
    '<path d="M9 46h46v3.2c-4.2 0-7.2 1.4-7.5 3.8v1.5h-4.2v-2.2c-3.8-1.8-7.4-2.6-11.3-2.6s-7.5.8-11.3 2.6v2.2h-4.2V53c-.3-2.4-3.3-3.8-7.5-3.8V46Z" fill="url(#dk)"/>'
    '<path d="M32 7 L35.8 14.7 L43.5 18.5 L35.8 22.3 L32 30 L28.2 22.3 L20.5 18.5 L28.2 14.7 Z" fill="url(#gm)"/>'
    '<path d="M32 13 L33.8 16.7 L37.5 18.5 L33.8 20.3 L32 24 L30.2 20.3 L26.5 18.5 L30.2 16.7 Z" fill="#FFFFFF" fill-opacity="0.88"/>'
    "</svg>"
)

FAVICON_SVG_DATA_URI: str = (
    "data:image/svg+xml;base64,"
    + base64.b64encode(FAVICON_SVG.encode("utf-8")).decode("ascii")
)

_FAVICON_ICO_B64: str = (
    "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"
)

FAVICON_ICO_BYTES: bytes = base64.b64decode(_FAVICON_ICO_B64)


def build_mcp_server_icons(public_url: str = "") -> list[dict[str, Any]]:
    """Return MCP 2025-11-25 `serverInfo.icons` entries (HTTPS URLs when public_url is set, plus SVG data URI)."""
    icons: list[dict[str, Any]] = []
    base = (public_url or "").strip().rstrip("/")
    if base.startswith("https://") or base.startswith("http://"):
        icons.append({"src": f"{base}/favicon.svg", "mimeType": "image/svg+xml", "sizes": ["any"]})
        icons.append({"src": f"{base}/favicon.ico", "mimeType": "image/x-icon", "sizes": ["64x64"]})
    icons.append({"src": FAVICON_SVG_DATA_URI, "mimeType": "image/svg+xml", "sizes": ["any"]})
    return icons
