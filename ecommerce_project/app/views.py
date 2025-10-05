from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from .models import Product, CATEGORY_CHOICES, Customer, Cart
from .forms import CustomerRegistrationForm, CustomerProfileForm

# Home page
def home(request):
    return render(request, 'app/home.html')

def About(request):
    return render(request, 'app/About.html')

def Contact(request):
    return render(request, 'app/Contact.html')

# Category view
class CategoryView(View):
    def get(self, request, val):
        all_products = Product.objects.filter(category=val)
        products = all_products
        product_id = request.GET.get('product')
        current_product_id = product_id if product_id else None
        if product_id:
            products = products.filter(id=product_id)
        category_name = dict(CATEGORY_CHOICES).get(val, val)
        categories = CATEGORY_CHOICES
        return render(request, 'app/category.html', locals())

class CategoryTitle(View):
    def get(self, request, val):
        category_dict = {v.lower().replace(' ', '-'): k for k, v in CATEGORY_CHOICES}
        category_code = category_dict.get(val.lower(), val)
        all_products = Product.objects.filter(category=category_code)
        products = all_products
        product_id = request.GET.get('product')
        current_product_id = product_id if product_id else None
        if product_id:
            products = products.filter(id=product_id)
        category_name = dict(CATEGORY_CHOICES).get(category_code, val.replace('-', ' ').title())
        categories = CATEGORY_CHOICES
        return render(request, 'app/category.html', locals())

# Product detail
class ProductDetail(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        return render(request, "app/productdetail.html", {'product': product})

# Customer registration
class CustomerRegistrationView(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        return render(request, 'app/customerregistration.html', {'form': form})

    def post(self, request):
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'User Registered Successfully.')
            return redirect('login')
        messages.warning(request, 'Invalid Input Data')
        return render(request, 'app/customerregistration.html', {'form': form})

# Profile
class ProfileView(View):
    def get(self, request):
        form = CustomerProfileForm()
        return render(request, 'app/profile.html', {'form': form})

    def post(self, request):
        form = CustomerProfileForm(request.POST)
        if form.is_valid():
            Customer.objects.update_or_create(
                user=request.user,
                defaults=form.cleaned_data
            )
            messages.success(request, 'Profile Saved Successfully.')
            return redirect('profile')
        messages.error(request, "Please correct the errors below.")
        return render(request, 'app/profile.html', {'form': form})

# Address
def address(request):
    add = Customer.objects.filter(user=request.user)
    return render(request, 'app/address.html', {'addresses': add})

class UpdateAddress(View):
    def get(self, request, pk):
        customer = get_object_or_404(Customer, pk=pk, user=request.user)
        form = CustomerProfileForm(instance=customer)
        return render(request, 'app/updateAddress.html', {'form': form})

    def post(self, request, pk):
        customer = get_object_or_404(Customer, pk=pk, user=request.user)
        form = CustomerProfileForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Address updated successfully.")
            return redirect("address")
        messages.error(request, "Please correct the errors below.")
        return render(request, 'app/updateAddress.html', {'form': form})

# Add to cart
def add_to_cart(request):
    product_id = request.GET.get('prod_id')
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('showcart')

# Remove from cart
def remove_from_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    cart_item.delete()
    return redirect('showcart')

# Show cart
def show_cart(request):
    cart_items = Cart.objects.filter(user=request.user)
    return render(request, 'app/addtocart.html', {'cart_items': cart_items})
