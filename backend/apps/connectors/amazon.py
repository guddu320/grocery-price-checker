import os
from urllib.parse import quote_plus

from apps.connectors.base import ConnectorResult


class AmazonConnector:
    store_key = "amazon"

    def search_products(self, query: str, location: str = "") -> ConnectorResult:
        access_key = os.getenv("AMAZON_PAAPI_ACCESS_KEY", "")
        secret_key = os.getenv("AMAZON_PAAPI_SECRET_KEY", "")
        partner_tag = os.getenv("AMAZON_PAAPI_PARTNER_TAG", "")

        if not (access_key and secret_key and partner_tag):
            return ConnectorResult(
                store_key=self.store_key,
                status="failed",
                offers=[],
                message="Amazon PA-API credentials are missing.",
            )

        # Official API route is credential-gated. This keeps free compliance by avoiding paid proxies.
        # Until full PA-API signing integration is completed, we expose a safe status instead of fake data.
        return ConnectorResult(
            store_key=self.store_key,
            status="partial",
            offers=[],
            message=(
                "Amazon official integration is configured but needs signed PA-API request implementation. "
                f"Try direct search: https://www.amazon.in/s?k={quote_plus(query)}"
            ),
        )
