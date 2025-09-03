import uuid

from django.db import models

class Product(models.Model):
    id = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True, editable=False)
    name = models.CharField(max_length=100)
    shop = models.CharField(max_length=30)
    price = models.IntegerField()
    sku = models.CharField(max_length=10)
    description = models.TextField()
    location = models.CharField(max_length=30)
    discount = models.IntegerField()
    stock = models.IntegerField()
    is_available = models.BooleanField(default=True)
    picture = models.URLField(max_length=255)