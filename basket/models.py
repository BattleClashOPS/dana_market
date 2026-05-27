from django.db import models
from django.contrib.auth.models import User
from products.models import Product

class Basket(models.Model):

    STATUS = (
        ('Opened', 'Opened'),
        ('Closed', 'Closed'),
    )

    user = models.ForeignKey(User, related_name='basket', on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=STATUS)

    def __str__(self):
        return 'Basket for' + self.user.username + ':' + self.status

    def item_count(self):
        return self.items.count() 

    def add_product(self, product:Product, qty: int):

        basket = [i.item for i in self.items.all()]

        if not product in basket:
            BasketItem.objects.create(basket = self, item = product, qty = qty).save()

        else:
            index = basket.index(product)
            current = self.items.all()[index]
            current.qty += int(qty)
            current.save()

        # print(self.items.all())

    def subtotal(self):
        total = 0

        for i in self.items.all():
            total += i.qty * i.item.actual_price()

        return total

    def delivery(self):

        if self.subtotal() >= 100:
            return 0
        return 20

    def discount(self):

        if self.subtotal() >=500:
            return 30
        return 0
    
    def total(self):
        
        if self.subtotal() > 100:
            total = self.subtotal() - self.discount() + self.delivery() - (self.couponDiscountPrice() if self.activeCoupon() else 0)
        else:
            total = self.subtotal() - self.discount() + self.delivery()

        return total if total > 0 else 0
    
    def activeCouponDiscount(self):

        if self.coupon.all() and self.subtotal() > 100:
            return True
        return False
    
    def activeCoupon(self):

        if self.coupon.all():
            return True
        return False
    
    def couponDiscountPrice(self):

        return self.coupon.all()[0].discount

class BasketItem(models.Model):

    basket = models.ForeignKey(Basket, on_delete=models.CASCADE, related_name='items')
    item = models.ForeignKey(Product,  on_delete=models.CASCADE, related_name='basket')
    qty = models.PositiveIntegerField()

    def __str__(self):
        return self.item.name + f' x{self.qty} - for basket' + self.basket.user.username
    
    def total_price(self):
        return self.qty * self.item.actual_price()
    
    
    def basket_operations(self, operation):

        match operation:

            case 'add':
                self.qty +=1
                self.save()
            case 'remove':

                if self.qty > 1:

                    self.qty-=1
                    self.save()
                else:
                    self.delete()