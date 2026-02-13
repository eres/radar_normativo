from __future__ import annotations

from datetime import datetime
import os

import requests
from bs4 import BeautifulSoup

from .contracts import DocumentContent, DocumentMeta


def extract(meta: DocumentMeta) -> DocumentContent:
    """Download and normalize text for one document."""
    timeout = int(os.getenv("REQUEST_TIMEOUT", "20"))
    user_agent = os.getenv("USER_AGENT", "radar_normativo/0.1")
    headers = {"User-Agent": user_agent}
    response = requests.get(meta.url, headers=headers, timeout=timeout)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(" ", strip=True)
    return DocumentContent(
        meta=meta,
        text=text,
        extracted_at=datetime.now().astimezone().isoformat(),
    )
