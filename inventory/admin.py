from django.contrib import admin

# Register your models here.
from django.contrib import admin

from inventory.models import InventoryItem

admin.site.register(InventoryItem)