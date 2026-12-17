from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from api.inventory import InventoryItemSerializer
from gifts.models import Gift, GiftStatusChoices
from gifts.services import cancel_gift, mark_gift_as_sent, confirm_gift_received
from inventory.models import InventoryItem
from inventory.services import delete_inventory_item
from wishlists.models import Wishlist, WishlistItem
from api.serializers import WishlistSerializer, InventoryItemCreateSerializer, InventoryItemUpdateSerializer, \
    WishlistItemUpdateSerializer, GiftGiverSerializer, GiftRecipientSerializer, GiftCreateSerializer, \
    GiftCancelSerializer
from wishlists.services import delete_wish_item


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

class InventoryItemUpdateAPIView(generics.UpdateAPIView):
    serializer_class = InventoryItemUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = InventoryItem.objects.filter(owner=self.request.user)
        return queryset

class InventoryItemDeleteAPIView(generics.DestroyAPIView):
    serializer_class = InventoryItemUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = InventoryItem.objects.filter(owner=self.request.user)
        return queryset

    def perform_destroy(self, instance):
        delete_inventory_item(self.request.user, instance)

class WishlistItemCreateAPIView(generics.CreateAPIView):
    serializer_class = WishlistItemUpdateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        user = self.request.user
        wishlist, created = Wishlist.objects.get_or_create(user=user)
        serializer.save(wishlist=wishlist)

class WishlistItemUpdateAPIView(generics.UpdateAPIView):
    serializer_class = WishlistItemUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = WishlistItem.objects.filter(wishlist__user=self.request.user)
        return queryset

class WishlistItemDeleteAPIView(generics.DestroyAPIView):
    serializer_class = WishlistItemUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = WishlistItem.objects.filter(wishlist__user=self.request.user)
        return queryset

    def perform_destroy(self, instance):
        delete_wish_item(self.request.user, instance)

class GiftGivenAPIView(generics.ListAPIView):
    serializer_class = GiftGiverSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Gift.objects.filter(giver=self.request.user)
        return queryset

class GiftRecipientAPIView(generics.ListAPIView):
    serializer_class = GiftRecipientSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Gift.objects.filter(
            recipient=self.request.user,
            status__in=[
                GiftStatusChoices.SENT,
                GiftStatusChoices.RECEIVED,
            ]
        )
        return queryset

class GiftCreateAPIView(generics.CreateAPIView):
    serializer_class = GiftCreateSerializer
    permission_classes = [IsAuthenticated]

class GiftCancelAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Gift.objects.filter(giver=self.request.user)
        return queryset

    def post(self, request, *args, **kwargs):
        gift = self.get_object()
        user = self.request.user

        cancel_gift(user, gift)

        return Response(status=status.HTTP_200_OK)

class GiftSendAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Gift.objects.filter(giver=self.request.user)
        return queryset

    def post(self, request, *args, **kwargs):
        gift = self.get_object()
        user = self.request.user

        mark_gift_as_sent(user, gift)

        return Response(status=status.HTTP_200_OK)

class GiftReceiveAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Gift.objects.filter(recipient=self.request.user)
        return queryset

    def post(self, request, *args, **kwargs):
        gift = self.get_object()
        user = self.request.user

        confirm_gift_received(user, gift)

        return Response(status=status.HTTP_200_OK)