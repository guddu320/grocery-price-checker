from decimal import Decimal
import logging

from django.core.cache import cache

from apps.catalog.models import Product, Offer, SearchSession
from apps.connectors.amazon import AmazonConnector
from apps.connectors.blinkit import BlinkitConnector
from apps.connectors.zepto import ZeptoConnector
from apps.connectors.instamart import InstamartConnector
from .matching import normalize_title, parse_unit, confidence


logger = logging.getLogger(__name__)
CONNECTORS = [AmazonConnector(), BlinkitConnector(), ZeptoConnector(), InstamartConnector()]


def _upsert_product(title: str) -> Product:
    normalized = normalize_title(title)
    unit_value, unit_type = parse_unit(title)
    product, _ = Product.objects.get_or_create(
        normalized_key=normalized,
        defaults={
            "canonical_name": title,
            "brand": "",
            "unit_value": unit_value,
            "unit_type": unit_type,
        },
    )
    return product


def run_search(query: str, location: str = "") -> SearchSession:
    query_key = normalize_title(query).replace(" ", "_")
    location_key = location.lower().strip().replace(" ", "_")
    cache_key = f"search:{query_key}:{location_key}"
    cached_session_id = cache.get(cache_key)
    if cached_session_id:
        cached = SearchSession.objects.filter(pk=cached_session_id).first()
        if cached:
            return cached

    session = SearchSession.objects.create(query=query, location=location, status="running", source_statuses={})
    anchor = normalize_title(query)
    source_statuses: dict[str, dict] = {}

    for connector in CONNECTORS:
        result = connector.search_products(query, location)
        source_statuses[connector.store_key] = {
            "status": result.status,
            "message": result.message,
            "count": len(result.offers),
        }

        for item in result.offers:
            product = _upsert_product(item.title)
            Offer.objects.create(
                search_session=session,
                product=product,
                store=connector.store_key,
                title=item.title,
                source_product_id=item.source_product_id,
                price=Decimal(str(item.price)),
                currency=item.currency,
                in_stock=item.in_stock,
                delivery_eta_minutes=item.delivery_eta_minutes,
                product_url=item.product_url,
                image_url=item.image_url,
                confidence=confidence(anchor, normalize_title(item.title)),
                raw_payload=item.raw_payload,
            )

    logger.info("search.complete", extra={"query": query, "location": location, "sources": source_statuses})
    has_failures = any(v["status"] in {"failed", "partial"} for v in source_statuses.values())
    session.status = "partial" if has_failures else "completed"
    session.source_statuses = source_statuses
    session.save(update_fields=["status", "source_statuses", "updated_at"])
    cache.set(cache_key, str(session.id), timeout=120)
    return session
