
from django.contrib import admin
from django.urls import path
from .views import *

app_name = 'main'

urlpatterns = [
    path('', index, name ='home'),
    
    path('shop/', shop, name ='shop'),

    path('cart/', cart, name ='cart'),
    path('cart/<int:pk>/del/', delete_item, name ='del_item'),
    path('cart/<int:pk>/<str:operation>/', basket_operations, name ='basket_operations'),
    path('cart/add_coupon/', add_coupon, name='add_coupon'),

    path('product/<slug:slug>/', prod_details, name ='product'),
    path('product/<slug:slug>/add/', add_product, name ='add_product'),

    path('login/', loginUser, name='login'),

    
]
