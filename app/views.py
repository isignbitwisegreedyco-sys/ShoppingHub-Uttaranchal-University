from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.db.models import Q
from .models import Customer, Product, Cart, OrderPlaced
from .forms import CustomerRegistrationForm, CustomerProfileForm


def _cart_count(request):
    if request.user.is_authenticated:
        return Cart.objects.filter(user=request.user).count()
    return 0


class ProductView(View):
    def get(self, request):
        query = request.GET.get('q', '').strip()
        if query:
            results = Product.objects.filter(
                Q(title__icontains=query) | Q(brand__icontains=query) | Q(description__icontains=query)
            )
            return render(request, 'app/home.html', {
                'search_results': results,
                'query': query,
                'totalitem': _cart_count(request),
            })

        mobiles = Product.objects.filter(category='M')
        laptops = Product.objects.filter(category='L')
        shoes = Product.objects.filter(category='S')
        topwears = Product.objects.filter(category='TW')
        bottomwears = Product.objects.filter(category='BW')
        return render(request, 'app/home.html', {
            'mobiles': mobiles,
            'laptops': laptops,
            'shoes': shoes,
            'topwears': topwears,
            'bottomwears': bottomwears,
            'totalitem': _cart_count(request),
        })


class ProductDetailView(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        item_already_in_cart = False
        if request.user.is_authenticated:
            item_already_in_cart = Cart.objects.filter(Q(product=product.id) & Q(user=request.user)).exists()
        return render(request, 'app/productdetail.html', {
            'product': product,
            'item_already_in_cart': item_already_in_cart,
            'totalitem': _cart_count(request),
        })


def category_view(request, category_code, title):
    products = Product.objects.filter(category=category_code)
    return render(request, 'app/category.html', {
        'products': products,
        'category_title': title,
        'totalitem': _cart_count(request),
    })


def mobile(request):
    return category_view(request, 'M', 'Mobiles')


def laptop(request):
    return category_view(request, 'L', 'Laptops')


def shoes(request):
    return category_view(request, 'S', 'Shoes')


def top_wear(request):
    return category_view(request, 'TW', 'T-Shirts & Top Wear')


def bottom_wear(request):
    return category_view(request, 'BW', 'Jeans & Bottom Wear')


def aboutus(request):
    return render(request, 'app/aboutus.html', {'totalitem': _cart_count(request)})


class CustomerRegistrationView(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        return render(request, 'app/customerregistration.html', {'form': form})

    def post(self, request):
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Congratulations! Registered Successfully. Please log in.')
            return redirect('login')
        return render(request, 'app/customerregistration.html', {'form': form})


@method_decorator(login_required, name='dispatch')
class ProfileView(View):
    def get(self, request):
        form = CustomerProfileForm()
        return render(request, 'app/profile.html', {
            'form': form,
            'active': 'btn-primary',
            'totalitem': _cart_count(request),
        })

    def post(self, request):
        form = CustomerProfileForm(request.POST)
        if form.is_valid():
            usr = request.user
            Customer.objects.create(
                user=usr,
                name=form.cleaned_data['name'],
                locality=form.cleaned_data['locality'],
                city=form.cleaned_data['city'],
                state=form.cleaned_data['state'],
                zipcode=form.cleaned_data['zipcode'],
            )
            messages.success(request, 'Address added to your profile successfully!')
            return redirect('address')
        return render(request, 'app/profile.html', {
            'form': form,
            'active': 'btn-primary',
            'totalitem': _cart_count(request),
        })


@login_required
def address(request):
    add = Customer.objects.filter(user=request.user)
    return render(request, 'app/address.html', {
        'address': add,
        'active': 'btn-primary',
        'totalitem': _cart_count(request),
    })


@login_required
def delete_address(request, pk):
    addr = get_object_or_404(Customer, pk=pk, user=request.user)
    addr.delete()
    messages.info(request, 'Address removed.')
    return redirect('address')


@login_required
def add_to_cart(request):
    user = request.user
    product_id = request.GET.get('prod_id')
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = Cart.objects.get_or_create(user=user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('showcart')


@login_required
def show_cart(request):
    user = request.user
    cart = Cart.objects.filter(user=user)
    amount = sum(item.total_cost for item in cart)
    shipping_amount = 70.0 if amount > 0 else 0.0
    totalamount = amount + shipping_amount
    return render(request, 'app/addtocart.html', {
        'carts': cart,
        'totalamount': totalamount,
        'amount': amount,
        'shipping': shipping_amount,
        'totalitem': _cart_count(request),
    })


@login_required
def plus_cart(request, pk):
    c = get_object_or_404(Cart, pk=pk, user=request.user)
    c.quantity += 1
    c.save()
    return redirect('showcart')


@login_required
def minus_cart(request, pk):
    c = get_object_or_404(Cart, pk=pk, user=request.user)
    if c.quantity > 1:
        c.quantity -= 1
        c.save()
    else:
        c.delete()
    return redirect('showcart')


@login_required
def remove_cart(request, pk):
    c = get_object_or_404(Cart, pk=pk, user=request.user)
    c.delete()
    return redirect('showcart')


@login_required
def buy_now(request, pk):
    item = get_object_or_404(Product, pk=pk)
    add = Customer.objects.filter(user=request.user)
    shipping = 70.0
    totalamount = item.discounted_price + shipping
    return render(request, 'app/buynow.html', {
        'item': item,
        'add': add,
        'totalamount': totalamount,
        'totalitem': _cart_count(request),
    })


@login_required
def payment_dones(request, pk):
    user = request.user
    custid = request.GET.get('custid')
    if not custid:
        messages.warning(request, 'Please select or add a shipping address first.')
        return redirect('address')
    customer = get_object_or_404(Customer, id=custid, user=user)
    product = get_object_or_404(Product, pk=pk)
    OrderPlaced.objects.create(user=user, customer=customer, product=product, quantity=1)
    return redirect('orders')


@login_required
def checkout(request):
    user = request.user
    add = Customer.objects.filter(user=user)
    cart_items = Cart.objects.filter(user=user)
    if not cart_items.exists():
        return redirect('home')
    amount = sum(item.total_cost for item in cart_items)
    shipping_amount = 70.0
    totalamount = amount + shipping_amount
    return render(request, 'app/checkout.html', {
        'add': add,
        'totalamount': totalamount,
        'cart_items': cart_items,
        'totalitem': _cart_count(request),
    })


@login_required
def payment_done(request):
    user = request.user
    custid = request.GET.get('custid')
    if not custid:
        messages.warning(request, 'Please select or add a shipping address first.')
        return redirect('address')
    customer = get_object_or_404(Customer, id=custid, user=user)
    cart = Cart.objects.filter(user=user)
    for c in cart:
        OrderPlaced.objects.create(user=user, customer=customer, product=c.product, quantity=c.quantity)
        c.delete()
    return redirect('orders')


@login_required
def orders(request):
    op = OrderPlaced.objects.filter(user=request.user).order_by('-ordered_date')
    return render(request, 'app/orders.html', {
        'order_placed': op,
        'totalitem': _cart_count(request),
    })
