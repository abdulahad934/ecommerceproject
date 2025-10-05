from django.contrib import admin
from .models import Product, Customer, Cart


@admin.register(Product)
class ProductModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'selling_price', 'discounted_price', 'category', 'Product_image']
    search_fields = ['title', 'category']
    list_filter = ['category']


@admin.register(Customer)
class CustomerModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'name', 'locality', 'city', 'zipcode', 'state']
    search_fields = ['name', 'city', 'locality']
    list_filter = ['state', 'city']


@admin.register(Cart)
class CartModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'product', 'quantity']