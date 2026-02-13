from __future__ import annotations

from datetime import datetime
import os
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
import codecs
import re

from .contracts import DocumentMeta


def fetch(source_id: str, source_name: str, url: str, limit: int = 10) -> list[DocumentMeta]:
    """Discover documents from a source page and return metadata list."""
    timeout = int(os.getenv("REQUEST_TIMEOUT", "20"))
    user_agent = os.getenv("USER_AGENT", "radar_normativo/0.1")
    debug = os.getenv("RADAR_DEBUG") == "1"
    headers = {"User-Agent": user_agent}

    response = requests.get(url, headers=headers, timeout=timeout)
    raw_text = response.text or ""
    if debug:
        print(
            f"[RADAR_DEBUG] fetch status_code={response.status_code} "
            f"content_type={response.headers.get('Content-Type', '')}"
        )
    response.raise_for_status()

    soup = BeautifulSoup(raw_text, "html.parser")
    anchors = soup.select("a[href]")
    links_found = len(anchors)
    fallback_used = 0

    if links_found == 0:
        fallback_used = 1
        fallback_text = raw_text
        try:
            if "\\u003c" in fallback_text or "\\\"" in fallback_text or "\\/" in fallback_text:
                fallback_text = codecs.decode(fallback_text, "unicode_escape")
        except Exception:
            fallback_text = raw_text

        fallback_text2 = (
            fallback_text
            .replace('\\/','/')
            .replace('\\"','"')
            .replace("\\'","'")
        )

        m = re.search(r"document\\.write\\((['\"])(?P<body>.*)\\1\\)", fallback_text2, re.DOTALL)
        if m:
            fallback_text2 = m.group("body")

        soup = BeautifulSoup(fallback_text2, "html.parser")
        anchors = soup.select("a[href]")
        links_found = len(anchors)

    if debug:
        print(f"[RADAR_DEBUG] fetch links_found={links_found}")
        print(f"[RADAR_DEBUG] fetch fallback_used={fallback_used}")
    fetched_at = datetime.now().astimezone().isoformat()
    metas: list[DocumentMeta] = []

    for anchor in anchors:
        title = anchor.get_text(strip=True)
        href = anchor.get("href", "").strip()
        if not title or not href:
            continue

        metas.append(
            DocumentMeta(
                source_id=source_id,
                source_name=source_name,
                title=title,
                url=urljoin(url, href),
                observed_at=fetched_at,
            )
        )
        if len(metas) >= limit:
            break

    return metas
