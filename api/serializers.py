from datetime import datetime
from rest_framework import serializers

from gifts.models import Gift, GiftStatusChoices
from gifts.services import reserve_gift
from inventory.models import InventoryItem
from inventory.services import update_inventory_item
from wishlists.models import WishlistItem, Wishlist
from wishlists.services import update_wish_item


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

class InventoryItemUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = InventoryItem
        fields = [
            'title',
            'description',
            'image',
            'quantity',
        ]

    def update(self, instance, validated_data):
        user = self.context['request'].user

        return update_inventory_item(user, instance, validated_data)

class WishlistItemUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = WishlistItem
        fields = [
            'product_name',
            'description',
        ]

    def update(self, instance, validated_data):
        user = self.context['request'].user

        return update_wish_item(user, instance, validated_data)

class GiftGiverSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gift
        fields = [
            'id',
            'item_title',
            'recipient',
            'wish_item_title',
            'status',
            'sent_at',
            'received_at',
            'cancelled_at',
            'reserved_at'
        ]

class GiftRecipientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gift
        fields = [
            'id',
            'item_title',
            'wish_item_title',
            'status',
            'sent_at',
            'received_at'
        ]

class GiftCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gift
        fields = [
            'item',
            'recipient',
            'wish_item'
        ]


    def create(self, validated_data):
        user = self.context['request'].user
        christmas_year = datetime.today().year
        item = validated_data.get('item')
        recipient = validated_data.get('recipient')
        wish_item = validated_data.get('wish_item')

        return reserve_gift(user, item, recipient, wish_item, christmas_year)

class GiftCancelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gift
        fields = [
            'id',
        ]

        def update(self, instance, validated_data):
            ...
