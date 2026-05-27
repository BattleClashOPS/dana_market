from django.db import models
from django.contrib.auth.models import User
from products.models import Product

class RatingProduct(models.Model):

    RATING = (
        
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 4),
        (5, 5),
    )



    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='ratings')
    rating = models.PositiveIntegerField(choices=RATING)
