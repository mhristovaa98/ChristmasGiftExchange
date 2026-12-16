from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from accounts.models import CustomUser
from gifts.models import Gift, GiftStatusChoices
from inventory.models import InventoryItem
from wishlists.models import WishlistItem


def validate_item_owner(user, item):
    send_item = item.owner != user

    if send_item:
        raise ValidationError('You do not own this item.')

def validate_wish_owner(recipient, wish_item):
    is_wrong_owner = wish_item.wishlist.user != recipient

    if is_wrong_owner:
        raise ValidationError('This wish does not belong to the selected recipient.')

def validate_item_and_wish(item, wish_item):
    wish = " ".join(wish_item.product_name.casefold().split())
    item = " ".join(item.title.casefold().split())

    if wish != item:
        raise ValidationError('Item and wish do not match.')

def validate_item_availability(item):
    is_unavailable = item.available_quantity < 1
    if is_unavailable:
        raise ValidationError('The item is not available.')

def validate_item_deletion(item):
    has_active_gifts = item.gifts.filter(
        status__in=[
        GiftStatusChoices.RESERVED,
        GiftStatusChoices.SENT,
        GiftStatusChoices.RECEIVED, ]
    ).exists()

    if has_active_gifts:
        raise ValidationError('This item cannot be deleted.')

def delete_item(user, item):
    with transaction.atomic():
        item = InventoryItem.objects.select_for_update().get(pk=item.pk)

        validate_item_owner(user, item)
        validate_item_deletion(item)

        item.delete()

def validate_giver_recipient(giver, recipient):
    is_same_user = recipient == giver
    if is_same_user:
        raise ValidationError('You cannot send a gift to yourself.')


def validate_recipient_gift_limit(recipient, christmas_year):
    has_active_gift = Gift.objects.filter(
        recipient=recipient,
        christmas_year=christmas_year,
        status__in=[
            GiftStatusChoices.RESERVED,
            GiftStatusChoices.SENT,
            GiftStatusChoices.RECEIVED,]
    ).exists()

    if has_active_gift:
        raise ValidationError('This recipient already has an active gift for this Christmas year.')


def reserve_gift(giver, item, recipient, wish_item, christmas_year):
    validate_giver_recipient(giver, recipient)

    with transaction.atomic():
        item = InventoryItem.objects.select_for_update().get(pk=item.pk)
        wish_item = WishlistItem.objects.select_for_update().get(pk=wish_item.pk)

        validate_item_owner(giver, item)
        validate_wish_owner(recipient, wish_item)
        validate_item_and_wish(item, wish_item)

        recipient = CustomUser.objects.select_for_update().get(pk=recipient.pk)

        validate_item_availability(item)
        validate_recipient_gift_limit(recipient, christmas_year)
        item.available_quantity -= 1
        item.save(update_fields=['available_quantity'])

        gift = Gift.objects.create(
            recipient=recipient,
            christmas_year=christmas_year,
            wish_item=wish_item,
            giver=giver,
            item=item,
            item_title=item.title,
            wish_item_title=wish_item.product_name,
        )

        return gift

def validate_gift_cancellation(gift):
    if gift.status != GiftStatusChoices.RESERVED:
        raise ValidationError('Only reserved gifts can be cancelled.')

def validate_gift_cancellation_owner(user, gift):
    if user != gift.giver:
        raise ValidationError('You cannot cancel a gift that you did not reserve.')

def cancel_gift(user, gift):
    with transaction.atomic():
        gift = Gift.objects.select_for_update().get(pk=gift.pk)

        validate_gift_cancellation_owner(user, gift)
        validate_gift_cancellation(gift)

        if gift.item is not None:
            item = InventoryItem.objects.select_for_update().get(pk=gift.item.pk)

            item.available_quantity += 1
            item.save(update_fields=['available_quantity'])

        gift.status = GiftStatusChoices.CANCELLED
        gift.cancelled_at = timezone.now()

        gift.save(update_fields=['status', 'cancelled_at'])

        return gift

def validate_gift_sending_owner(user, gift):
    if user != gift.giver:
        raise ValidationError('You cannot mark a gift as sent if you are not its giver.')

def validate_gift_sending_status(gift):
    if gift.status != GiftStatusChoices.RESERVED:
        raise ValidationError('Only reserved gifts can be sent.')


def mark_gift_as_sent(user, gift):

    with transaction.atomic():
        gift = Gift.objects.select_for_update().get(pk=gift.pk)

        validate_gift_sending_owner(user, gift)
        validate_gift_sending_status(gift)

        gift.status = GiftStatusChoices.SENT
        gift.sent_at = timezone.now()

        gift.save(update_fields=['status', 'sent_at'])

        return gift

def validate_gift_receiving_owner(user, gift):
    if user != gift.recipient:
        raise ValidationError('You cannot mark a gift as receiving if you are not recipient.')

def validate_gift_receiving_status(gift):
    if gift.status != GiftStatusChoices.SENT:
        raise ValidationError('Only sent gifts can be marked as received.')

def confirm_gift_received(user, gift):
    with transaction.atomic():
        gift = Gift.objects.select_for_update().get(pk=gift.pk)

        validate_gift_receiving_owner(user, gift)
        validate_gift_receiving_status(gift)

        gift.status = GiftStatusChoices.RECEIVED
        gift.received_at = timezone.now()

        gift.save(update_fields=['status', 'received_at'])

        return gift

