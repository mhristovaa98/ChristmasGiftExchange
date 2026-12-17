from celery import shared_task
from django.db import transaction
from django.utils import timezone

from gifts.models import Gift, GiftStatusChoices
from gifts.services import cancel_reserved_gift


@shared_task
def cancel_expired_reserved_gifts():
    current_year = timezone.localdate().year
    gifts = Gift.objects.filter(status=GiftStatusChoices.RESERVED, christmas_year__lt=current_year)

    for gift in gifts:
        with transaction.atomic():
            gift = Gift.objects.select_for_update().get(pk=gift.pk)

            if gift.status == GiftStatusChoices.RESERVED:
                cancel_reserved_gift(gift)
