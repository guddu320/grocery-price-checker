from dataclasses import dataclass
from typing import Protocol


class ConnectorError(Exception):
    pass


@dataclass
class ConnectorOffer:
    source_product_id: str
    title: str
    price: float
    currency: str
    in_stock: bool
    delivery_eta_minutes: int | None
    product_url: str
    image_url: str
    raw_payload: dict


@dataclass
class ConnectorResult:
    store_key: str
    status: str
    offers: list[ConnectorOffer]
    message: str = ""


class Connector(Protocol):
    store_key: str

    def search_products(self, query: str, location: str = "") -> ConnectorResult:
        ...
