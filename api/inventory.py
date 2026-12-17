from rest_framework import serializers

from inventory.models import InventoryItem


class InventoryItemSerializer(serializers.ModelSerializer):
    owner_username = serializers.CharField(
        source='owner.username',
        read_only=True,
    )
    class Meta:
        model = InventoryItem
        fields = '__all__'
        read_only_fields = (
            'id',
            'title',
            'description',
            'image',
            'quantity',
            'available_quantity',
            'created_at',
            'owner',
            'owner_username',
        )

