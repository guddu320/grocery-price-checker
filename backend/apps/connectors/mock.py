from .base import ConnectorOffer


def mock_offers(store_key: str, query: str) -> list[ConnectorOffer]:
    base = query.strip().title() or 'Product'
    return [
        ConnectorOffer(
            source_product_id=f'{store_key}-1',
            title=f'{base} 1 kg',
            price=99.0 if store_key == 'blinkit' else 102.0 if store_key == 'zepto' else 105.0 if store_key == 'instamart' else 110.0,
            currency='INR',
            in_stock=True,
            delivery_eta_minutes=10 if store_key != 'amazon' else None,
            product_url='https://example.com/product-1',
            image_url='https://via.placeholder.com/120',
            raw_payload={'mocked': True},
        ),
        ConnectorOffer(
            source_product_id=f'{store_key}-2',
            title=f'{base} 500 g',
            price=59.0 if store_key == 'blinkit' else 61.0 if store_key == 'zepto' else 63.0 if store_key == 'instamart' else 68.0,
            currency='INR',
            in_stock=True,
            delivery_eta_minutes=15 if store_key != 'amazon' else None,
            product_url='https://example.com/product-2',
            image_url='https://via.placeholder.com/120',
            raw_payload={'mocked': True},
        ),
    ]
