from django.db import models
from django.db.models import UniqueConstraint, F
from django.db.models.functions import Lower

from accounts.models import CustomUser


# Create your models here.

class Wishlist(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='wishlist',
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s Wishlist"

class WishlistItem(models.Model):
    product_name = models.CharField(
        max_length=100,
    )
    description = models.TextField(
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    wishlist = models.ForeignKey(
        Wishlist,
        on_delete=models.CASCADE,
        related_name='items',
    )

    class Meta:
        constraints = [
            UniqueConstraint(
                Lower('product_name'),
                F('wishlist'),
                name='unique_item',
            )
        ]
        ordering = ('-created_at',)


    def __str__(self):
        return f"{self.product_name}"
