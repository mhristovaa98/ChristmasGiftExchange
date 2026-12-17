from django.db import transaction
from rest_framework import serializers

from gifts.models import GiftStatusChoices
from wishlists.models import WishlistItem


def validate_wish_owner(recipient, wish_item):
    is_wrong_owner = wish_item.wishlist.user != recipient

    if is_wrong_owner:
        raise serializers.ValidationError('This wish does not belong to the selected recipient.')

def validate_wish_update_status(wish_item):
    unallowed_wish_item_status = wish_item.gifts.filter(
        status__in=[
            GiftStatusChoices.RESERVED,
            GiftStatusChoices.SENT,
            GiftStatusChoices.RECEIVED,
        ]
    ).exists()
    if unallowed_wish_item_status:
        raise serializers.ValidationError('This wish cannot be edited.')


def validate_wish_deletion(wish_item):
    unallowed_wish_item_status = wish_item.gifts.filter(
        status__in=[
            GiftStatusChoices.RESERVED,
            GiftStatusChoices.SENT,
            GiftStatusChoices.RECEIVED,
            GiftStatusChoices.CANCELLED
        ]
    ).exists()
    if unallowed_wish_item_status:
        raise serializers.ValidationError('This wish cannot be deleted.')

def update_wish_item(user, wish_item, validated_data):
    with transaction.atomic():
        wish_item = WishlistItem.objects.select_for_update().get(pk=wish_item.pk)

        validate_wish_owner(user, wish_item)
        validate_wish_update_status(wish_item)

        wish_item.product_name = validated_data.get('product_name', wish_item.product_name)
        wish_item.description = validated_data.get('description', wish_item.description)

        wish_item.save()

        return wish_item

def delete_wish_item(user, wish_item):
    with transaction.atomic():
        wish_item = WishlistItem.objects.select_for_update().get(pk=wish_item.pk)

        validate_wish_owner(user, wish_item)
        validate_wish_deletion(wish_item)

        wish_item.delete()

