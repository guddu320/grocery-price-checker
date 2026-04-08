from rest_framework import serializers
from apps.catalog.models import Offer, Product, SearchSession


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "canonical_name", "brand", "unit_value", "unit_type", "normalized_key"]


class OfferSerializer(serializers.ModelSerializer):
    product = ProductSerializer()

    class Meta:
        model = Offer
        fields = [
            "id",
            "store",
            "title",
            "source_product_id",
            "price",
            "currency",
            "in_stock",
            "delivery_eta_minutes",
            "product_url",
            "image_url",
            "confidence",
            "product",
        ]


class SearchSessionSerializer(serializers.ModelSerializer):
    offers = OfferSerializer(many=True)

    class Meta:
        model = SearchSession
        fields = ["id", "query", "location", "status", "source_statuses", "created_at", "updated_at", "offers"]
