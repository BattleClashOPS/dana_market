from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse as H
from products.models import Product, Category
from deal.models import Deal
from basket.models import Basket, BasketItem
from coupon.models import Coupon
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .forms import LoginUserForm as LUF
from django.contrib.auth import login, logout


def index(request):

    now = timezone.now()

    categories_query = Category.objects.all()

    deals = Deal.objects.all()


    if deals.filter(endTime__gt = now).count() > 0:
        deal = deals.filter(endTime__gt = now)[0]
    else:
        deal = None

    context = {
        'categories_part_1': categories_query[:2],
        'categories_part_2': categories_query[2:4],
        'deal': deal,
        
    }

    
    return render(request, 'main/index.html', context)


def shop(request):

    category = request.GET.get('category', 'All')

    categories_query = Category.objects.filter(prods__isnull = False).distinct()

    categories_query = Category.objects.all()

    if category != 'All':
        products_query = Product.objects.filter(category__name = category)

    else:
        products_query = Product.objects.all()


    context = {

        'products_query': products_query,

        'category': category,

        'categories_query': categories_query,
    }



    return render(request, 'main/shop.html', context)


def prod_details(request, slug):

    prod = get_object_or_404(Product, slug = slug)

    return render(request, 'main/product.html', {'prod': prod})




def add_product(request, slug):

    prod = get_object_or_404(Product, slug=slug)
    qty = request.POST.get('quantity', 1)

    if request.method == 'POST':

        basket, created = Basket.objects.get_or_create(user = request.user, status='Opened')
        basket.add_product(prod, qty)

        
      

    return redirect('main:product', slug=slug)

    


def cart(request):
    basket, created = Basket.objects.get_or_create(user  = request.user, status='Opened')
    return render(request, 'main/cart.html', {'basket': basket})



def delete_item(request, pk):

    item = get_object_or_404(BasketItem, pk=pk)
    if request.user == item.basket.user:

        item.delete()
    else:
        return H('Permission Error')
    
    return redirect('main:cart')


def basket_operations(request, pk, operation):
    
    item = get_object_or_404(BasketItem, pk=pk)
    
    if request.user == item.basket.user:
        
        item.basket_operations(operation)

    else:
        return H('Permission Error')
    
    return redirect('main:cart')

def add_coupon(request):

    coupon_code = request.POST.get('code', False)
    basket = get_object_or_404(Basket, user = request.user, status ='Opened')
    if request.method == 'POST':
    
        if coupon_code:
            coupon = get_object_or_404(Coupon, code = coupon_code, isActive = True)

    coupon.basket.add(basket)
    coupon.save()

    return redirect('main:cart')


def loginUser(request):

    if request.user.is_authenticated:
        return redirect('main:home')
    
    next_path = request.GET.get('next', None)
    if request.method == 'POST':
        
        form = LUF(request, request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            if next_path:
                return redirect(next_path)
            
            return redirect('main:home')

    else:
        form = LUF()

    return render(request, 'main/login.html', {'form': form})
