from django.urls import path

from api.views import WishlistListAPIView, InventoryItemListAPIView, InventoryItemDetailAPIView, \
    InventoryItemCreateAPIView

app_name = 'api'
urlpatterns = [
    path('wishlists/', WishlistListAPIView.as_view(), name='wishlist'),
    path('inventory/', InventoryItemListAPIView.as_view(), name='inventory'),
    path('inventory/<int:pk>/', InventoryItemDetailAPIView.as_view(), name='inventory-detail'),
    path('inventory/create/', InventoryItemCreateAPIView.as_view(), name='inventory-create'),
]