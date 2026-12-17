
from django.db import transaction
from rest_framework import serializers

from gifts.models import GiftStatusChoices
from inventory.models import InventoryItem


def validate_item_owner(user, item):
    send_item = item.owner != user

    if send_item:
        raise serializers.ValidationError('You do not own this item.')

def validate_item_update_status(item):
    unallowed_status = item.gifts.filter(
        status__in=[
            GiftStatusChoices.SENT,
            GiftStatusChoices.RECEIVED,
        ]
    ).exists()
    if unallowed_status:
        raise serializers.ValidationError('This item cannot be edited.')


def validate_new_quantity(item, new_quantity):
    reserved_count = item.quantity - item.available_quantity

    if new_quantity < reserved_count:
        raise serializers.ValidationError('The quantity is too low.')


def update_inventory_item(user,item, validated_data):
    with transaction.atomic():
        item = InventoryItem.objects.select_for_update().get(pk=item.pk)

        validate_item_owner(user,item)
        validate_item_update_status(item)

        new_quantity = validated_data.get('quantity', item.quantity)
        validate_new_quantity(item, new_quantity)

        item.title = validated_data.get('title', item.title)
        item.description = validated_data.get('description', item.description)
        item.image = validated_data.get('image', item.image)

        reserved_count = item.quantity - item.available_quantity

        item.available_quantity = new_quantity - reserved_count
        item.quantity = new_quantity
        item.save()

        return item


def validate_item_deletion(item):
    unallowed_status = item.gifts.filter(
        status__in=[
            GiftStatusChoices.RESERVED,
            GiftStatusChoices.SENT,
            GiftStatusChoices.RECEIVED,
        ]
    ).exists()
    if unallowed_status:
        raise serializers.ValidationError('This item cannot be deleted')

def delete_inventory_item(user,item):
    with transaction.atomic():
        item = InventoryItem.objects.select_for_update().get(pk=item.pk)

        validate_item_owner(user,item)
        validate_item_deletion(item)

        item.delete()
