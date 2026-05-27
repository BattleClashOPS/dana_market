from django.db import models
from basket.models import Basket

class Coupon(models.Model):

    title = models.CharField(max_length=30)
    isActive = models.BooleanField(default=True)
    code = models.CharField(max_length=10)
    discount = models.DecimalField(decimal_places=2, max_digits=5)
    basket = models.ManyToManyField(Basket, related_name='coupon', null=True, blank=True)

    def __str__(self):
        return self.title

