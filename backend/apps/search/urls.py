from django.urls import path
from .views import health, search_products, search_session

urlpatterns = [
    path('health/', health),
    path('search/', search_products),
    path('search/<uuid:session_id>/', search_session),
]
