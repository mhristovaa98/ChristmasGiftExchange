from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import OneToOneField


# Create your models here.
class CustomUser(AbstractUser):
  ...


class Profile(models.Model):
    user_picture = models.ImageField(
        upload_to="profile_pics",
        null=True,
        blank=True,
    )

    bio = models.TextField(
        blank=True,
        max_length=500,
    )

    user = OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="profile",
    )