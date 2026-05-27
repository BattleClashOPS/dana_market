from django.db import models
from django.utils.text import slugify


class Size(models.Model):

    name = models.CharField(max_length=40)
    price =  models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    _for = models.ForeignKey('ProductSizeManager', on_delete=models.CASCADE, related_name='sizes')

    def __str__(self):
        return self.name

class ProductSizeManager(models.Model):

    product = models.OneToOneField('Product', on_delete=models.CASCADE, related_name='s_manager')

    def __str__(self):
        return f'Size for {self.product.name}'
    
    def all_sizes(self):
        return self.sizes.all()



class Category(models.Model):

    name = models.CharField(max_length = 100)
    image = models.ImageField(upload_to='categories')

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name



class Product(models.Model):    

    PROD_TYPES = (
        ('by_qty','by qty'),
        ('by_kg','by kg'),
    )

    slug =  models.SlugField(unique=True, max_length=250, blank=True)


    category = models.ForeignKey(Category, related_name='prods', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=7, decimal_places=2)
    discount = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    image = models.ImageField(upload_to='products')
    limit = models.PositiveIntegerField(default=100)

    type = models.CharField(max_length=20, choices=PROD_TYPES, default='by_kg')


    def discount_percent(self):
        if self.discount:
            return round( ((self.price - self.discount) / self.price) * 100 )
        return None
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            
            total = Product.objects.all(name = self.name).count()

            if total > 0:
                self.slug = slugify(self.name) + f'-{total + 1}'
            else:
                self.slug = slugify(self.name)
        
        super().save(*args, **kwargs)

    def actual_price(self):
        if self.discount:
            return self.discount
        return self.price


    def related_prods(self):

        return Product.objects.filter(category = self.category).exclude(name = self.name)[:4]

    def get_rating(self):
        total = []
        for i in self.ratings.all():
            total += i.rating
        return sum(total) / len(total)
