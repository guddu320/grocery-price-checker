from urllib.parse import quote_plus

from apps.connectors.base import ConnectorResult
from apps.connectors.http import HttpClient
from apps.connectors.parsers.search_html import parse_offers_from_html


class InstamartConnector:
    store_key = "instamart"

    def __init__(self) -> None:
        self.client = HttpClient()

    def search_products(self, query: str, location: str = "") -> ConnectorResult:
        search_url = f"https://www.swiggy.com/instamart/search?custom_back=true&query={quote_plus(query)}"
        try:
            response = self.client.get(search_url)
            offers = parse_offers_from_html(response.text, "https://www.swiggy.com", self.store_key)
            status = "ok" if offers else "partial"
            message = "" if offers else "No parsed offers found from current page structure."
            return ConnectorResult(store_key=self.store_key, status=status, offers=offers, message=message)
        except Exception as exc:  # noqa: BLE001
            return ConnectorResult(store_key=self.store_key, status="failed", offers=[], message=str(exc))
