import uuid
from django.db import models


class Store(models.TextChoices):
    AMAZON = "amazon", "Amazon"
    BLINKIT = "blinkit", "Blinkit"
    ZEPTO = "zepto", "Zepto"
    INSTAMART = "instamart", "Instamart"


class SearchSession(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    query = models.CharField(max_length=255)
    location = models.CharField(max_length=128, blank=True)
    status = models.CharField(max_length=32, default="pending")
    source_statuses = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Product(models.Model):
    canonical_name = models.CharField(max_length=255)
    brand = models.CharField(max_length=128, blank=True)
    unit_value = models.FloatField(null=True, blank=True)
    unit_type = models.CharField(max_length=32, blank=True)
    normalized_key = models.CharField(max_length=255, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.canonical_name


class Offer(models.Model):
    search_session = models.ForeignKey(SearchSession, on_delete=models.CASCADE, related_name="offers")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="offers")
    store = models.CharField(max_length=32, choices=Store.choices)
    title = models.CharField(max_length=255)
    source_product_id = models.CharField(max_length=255, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=8, default="INR")
    in_stock = models.BooleanField(default=True)
    delivery_eta_minutes = models.IntegerField(null=True, blank=True)
    product_url = models.URLField(blank=True)
    image_url = models.URLField(blank=True)
    confidence = models.FloatField(default=0.0)
    raw_payload = models.JSONField(default=dict)
    fetched_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["store", "price"]),
            models.Index(fields=["search_session", "store"]),
        ]
