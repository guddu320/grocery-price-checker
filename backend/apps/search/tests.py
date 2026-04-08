from unittest.mock import patch

from django.test import TestCase
from django.core.cache import cache
from rest_framework.test import APIClient

from apps.connectors.base import ConnectorOffer, ConnectorResult


class SearchApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        cache.clear()

    def test_health_endpoint(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_search_returns_links_and_source_statuses(self):
        class FakeConnector:
            store_key = "blinkit"

            def search_products(self, query: str, location: str = ""):
                return ConnectorResult(
                    store_key=self.store_key,
                    status="ok",
                    message="",
                    offers=[
                        ConnectorOffer(
                            source_product_id="abc",
                            title="Milk 1 kg",
                            price=99.0,
                            currency="INR",
                            in_stock=True,
                            delivery_eta_minutes=12,
                            product_url="https://blinkit.com/prn/abc",
                            image_url="https://img.test/abc.jpg",
                            raw_payload={},
                        )
                    ],
                )

        with patch("apps.search.service.CONNECTORS", new=[FakeConnector()]):
            response = self.client.get("/api/search/?query=milk&location=bangalore")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertIn("source_statuses", payload)
        self.assertEqual(payload["source_statuses"]["blinkit"]["status"], "ok")
        self.assertEqual(payload["offers"][0]["product_url"], "https://blinkit.com/prn/abc")

    def test_partial_source_failure_does_not_fail_whole_response(self):
        class GoodConnector:
            store_key = "blinkit"

            def search_products(self, query: str, location: str = ""):
                return ConnectorResult(
                    store_key=self.store_key,
                    status="ok",
                    offers=[
                        ConnectorOffer(
                            source_product_id="x",
                            title="Peanut Butter 500 g",
                            price=220.0,
                            currency="INR",
                            in_stock=True,
                            delivery_eta_minutes=10,
                            product_url="https://blinkit.com/prn/x",
                            image_url="",
                            raw_payload={},
                        )
                    ],
                )

        class FailedConnector:
            store_key = "amazon"

            def search_products(self, query: str, location: str = ""):
                return ConnectorResult(store_key=self.store_key, status="failed", message="no credentials", offers=[])

        with patch("apps.search.service.CONNECTORS", new=[GoodConnector(), FailedConnector()]):
            response = self.client.get("/api/search/?query=peanut%20butter&location=110059")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["status"], "partial")
        self.assertEqual(len(payload["offers"]), 1)
        self.assertEqual(payload["source_statuses"]["amazon"]["status"], "failed")
