from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Menu(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to="menu/", blank=True, null=True , default="menu/default.jpg")
    available = models.BooleanField(default=True)
    sales_count = models.IntegerField(default=0)
    is_best_seller = models.BooleanField(default=False)

    
    def __str__(self):
        return self.name
