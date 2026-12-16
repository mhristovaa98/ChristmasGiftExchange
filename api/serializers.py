from rest_framework import serializers

from inventory.models import InventoryItem
from wishlists.models import WishlistItem, Wishlist


class WishlistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = WishlistItem
        fields = '__all__'
        read_only_fields = (
            'wishlist',
        )


class WishlistSerializer(serializers.ModelSerializer):
    items = WishlistItemSerializer(many=True, read_only=True)
    username = serializers.CharField(
        source='user.username',
        read_only=True,
    )

    class Meta:
        model = Wishlist
        fields = (
            'id',
            'created_at',
            'username',
            'items',
        )

class InventoryItemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = InventoryItem
        fields = [
            'title',
            'description',
            'image',
            'quantity',
        ]