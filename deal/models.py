from django.db import models
from products.models import Product

class Deal(models.Model):

    title = models.CharField(max_length=50)
    banner = models.ImageField(upload_to='deals')
    description = models.TextField()
    prod = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='deal')
    endTime = models.DateTimeField()


    def __str__(self):
        return self.title
