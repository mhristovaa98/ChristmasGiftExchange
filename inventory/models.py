from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import F

from accounts.models import CustomUser


# Create your models here.

class InventoryItem(models.Model):
    title = models.CharField(
        max_length=255,
    )
    description = models.TextField(
        blank=True,
    )
    image = models.ImageField(
        upload_to='inventory/',
    )
    quantity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
    )

    available_quantity =  models.PositiveIntegerField(
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )
    owner = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='inventory_items'
    )

    def __str__(self):
        return self.title

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(available_quantity__gte=0) &
                          models.Q(available_quantity__lte=F('quantity')),
                name='valid_quantities',
            ),
            models.CheckConstraint(
                condition=models.Q(quantity__gte=1),
                name='quantity_at_least_one',
            ),
        ]