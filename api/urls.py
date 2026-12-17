from django.urls import path

from api.views import WishlistListAPIView, InventoryItemListAPIView, InventoryItemDetailAPIView, \
    InventoryItemCreateAPIView, InventoryItemDeleteAPIView, WishlistItemCreateAPIView, \
    WishlistItemUpdateAPIView, WishlistItemDeleteAPIView, GiftGivenAPIView, GiftRecipientAPIView, GiftCreateAPIView, \
    GiftCancelAPIView, GiftSendAPIView, GiftReceiveAPIView

app_name = 'api'
urlpatterns = [
    path('wishlists/', WishlistListAPIView.as_view(), name='wishlist'),
    path('inventory/', InventoryItemListAPIView.as_view(), name='inventory'),
    path('inventory/<int:pk>/', InventoryItemDetailAPIView.as_view(), name='inventory-detail'),
    path('inventory/create/', InventoryItemCreateAPIView.as_view(), name='inventory-create'),
    path('inventory/delete/<int:pk>/', InventoryItemDeleteAPIView.as_view(), name='inventory-delete'),
    path('wishlist-item/create/', WishlistItemCreateAPIView.as_view(), name='wishlist-item-create'),
    path('wishlist-item/update/<int:pk>/', WishlistItemUpdateAPIView.as_view(), name='wishlist-item-update'),
    path('wishlist-item/delete/<int:pk>/', WishlistItemDeleteAPIView.as_view(), name='wishlist-item-delete'),
    path('gifts/given/', GiftGivenAPIView.as_view(), name='gift-giver'),
    path('gifts/received/', GiftRecipientAPIView.as_view(), name='gift-recipient'),
    path('gifts/create/', GiftCreateAPIView.as_view(), name='gift-create'),
    path('gifts/cancel/<int:pk>/', GiftCancelAPIView.as_view(), name='gift-cancel'),
    path('gifts/send/<int:pk>/', GiftSendAPIView.as_view(), name='gift-send'),
    path('gifts/receive/<int:pk>/', GiftReceiveAPIView.as_view(), name='gift-receive'),

]