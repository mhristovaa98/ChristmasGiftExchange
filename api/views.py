from rest_framework import generics, serializers
from rest_framework.permissions import IsAuthenticated

from api.inventory import InventoryItemSerializer
from inventory.models import InventoryItem
from wishlists.models import Wishlist
from api.serializers import WishlistSerializer, InventoryItemCreateSerializer


class WishlistListAPIView(generics.ListAPIView):
    queryset = Wishlist.objects.all()
    serializer_class = WishlistSerializer
    permission_classes = [IsAuthenticated]

class InventoryItemListAPIView(generics.ListAPIView):
    queryset = InventoryItem.objects.filter(available_quantity__gt=0)
    serializer_class = InventoryItemSerializer
    permission_classes = [IsAuthenticated]

class InventoryItemDetailAPIView(generics.RetrieveAPIView):
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer
    permission_classes = [IsAuthenticated]

class InventoryItemCreateAPIView(generics.CreateAPIView):
    serializer_class = InventoryItemCreateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        user = self.request.user
        serializer.save(owner=user, available_quantity=serializer.validated_data['quantity'])





