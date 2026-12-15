from django.db import models
from django.db.models import F

from accounts.models import CustomUser
from inventory.models import InventoryItem
from wishlists.models import WishlistItem


# Create your models here.
class GiftStatusChoices(models.TextChoices):
    RESERVED = 'RESERVED', 'reserved'
    SENT = 'SENT', 'sent'
    RECEIVED = 'RECEIVED', 'received'
    CANCELLED = 'CANCELLED', 'cancelled'

class Gift(models.Model):

    christmas_year = models.PositiveSmallIntegerField()

    status = models.CharField(
        max_length=10,
        choices=GiftStatusChoices.choices,
        default=GiftStatusChoices.RESERVED,
    )

    reserved_at = models.DateTimeField(
        auto_now_add=True,
    )

    sent_at = models.DateTimeField(
        blank=True,
        null=True,
    )

    received_at = models.DateTimeField(
        blank=True,
        null=True,
    )

    cancelled_at = models.DateTimeField(
        blank=True,
        null=True,
    )

    item = models.ForeignKey(
        InventoryItem,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='gifts',
    )

    item_title = models.CharField(
        max_length=255,
    )

    giver = models.ForeignKey(
        CustomUser,
        on_delete=models.PROTECT,
        related_name='gifts_given',
    )

    recipient = models.ForeignKey(
        CustomUser,
        on_delete=models.PROTECT,
        related_name='gifts_received',
    )

    wish_item = models.ForeignKey(
        WishlistItem,
        on_delete=models.PROTECT,
        related_name='gifts',
    )


    wish_item_title = models.CharField(
        max_length=100,
    )

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(giver=F('recipient')),
                name='giver_cannot_be_recipient',
            ),
            models.UniqueConstraint(
                fields=('recipient', 'christmas_year'),
                condition=models.Q(
                    status__in=[
                        GiftStatusChoices.RESERVED,
                        GiftStatusChoices.SENT,
                        GiftStatusChoices.RECEIVED,
                    ],
                ),
                name='christmas_gift_per_recipient',
            )
        ]

