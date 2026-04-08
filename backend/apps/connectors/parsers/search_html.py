import re
from urllib.parse import urljoin
from bs4 import BeautifulSoup

from apps.connectors.base import ConnectorOffer


PRICE_PATTERNS = [
    re.compile(r"(?:\u20b9|Rs\.?|INR)\s*([0-9]+(?:\.[0-9]{1,2})?)", re.IGNORECASE),
    re.compile(r'"price"\s*[:=]\s*"?([0-9]+(?:\.[0-9]{1,2})?)"?', re.IGNORECASE),
]


def _extract_price(text: str) -> float | None:
    for pattern in PRICE_PATTERNS:
        match = pattern.search(text)
        if match:
            try:
                return float(match.group(1))
            except ValueError:
                return None
    return None


def parse_offers_from_html(html: str, base_url: str, store_key: str, limit: int = 8) -> list[ConnectorOffer]:
    soup = BeautifulSoup(html, "html.parser")
    offers: list[ConnectorOffer] = []

    for anchor in soup.find_all("a", href=True):
        href = anchor.get("href", "")
        title = " ".join(anchor.get_text(" ", strip=True).split())
        if not href or not title:
            continue

        blob = f"{title} {anchor.parent.get_text(' ', strip=True) if anchor.parent else ''}"
        price = _extract_price(blob)
        if price is None:
            continue

        image = ""
        img_tag = anchor.find("img")
        if img_tag and img_tag.get("src"):
            image = img_tag["src"]

        product_url = urljoin(base_url, href)
        offers.append(
            ConnectorOffer(
                source_product_id=product_url,
                title=title[:255],
                price=price,
                currency="INR",
                in_stock=True,
                delivery_eta_minutes=None,
                product_url=product_url,
                image_url=image,
                raw_payload={"source": "html_parse"},
            )
        )
        if len(offers) >= limit:
            break

    return offers
