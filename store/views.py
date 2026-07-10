from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import AddToCartForm, CheckoutForm, RegisterForm
from .models import Category, Order, OrderItem, Product


def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(is_active=True)

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    query = request.GET.get("q")
    if query:
        products = products.filter(name__icontains=query)

    return render(
        request,
        "store/product_list.html",
        {
            "category": category,
            "categories": categories,
            "products": products,
            "query": query or "",
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    cart_product_form = AddToCartForm()
    return render(
        request,
        "store/product_detail.html",
        {"product": product, "cart_product_form": cart_product_form},
    )


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = AddToCartForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(product=product, quantity=cd["quantity"], override_quantity=cd["override_quantity"])
        messages.success(request, f"Added {product.name} to your cart.")
    return redirect(request.META.get("HTTP_REFERER", "store:product_list"))


@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f"Removed {product.name} from your cart.")
    return redirect("store:cart_detail")


def cart_detail(request):
    cart = Cart(request)
    return render(request, "store/cart_detail.html", {"cart": cart})


@login_required
def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect("store:product_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)
                order.user = request.user
                order.save()
                for item in cart:
                    product = item["product"]
                    if product.stock < item["quantity"]:
                        messages.error(request, f"Not enough stock for {product.name}.")
                        order.delete()
                        return redirect("store:cart_detail")
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        price=item["price"],
                        quantity=item["quantity"],
                    )
                    product.stock -= item["quantity"]
                    product.save()
                cart.clear()
            return redirect("store:order_complete", order_id=order.id)
    else:
        form = CheckoutForm()

    return render(request, "store/checkout.html", {"cart": cart, "form": form})


@login_required
def order_complete(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "store/order_complete.html", {"order": order})


@login_required
def order_history(request):
    orders = request.user.orders.all()
    return render(request, "store/order_history.html", {"orders": orders})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome! Your account has been created.")
            return redirect("store:product_list")
    else:
        form = RegisterForm()
    return render(request, "store/register.html", {"form": form})


class StoreLoginView(LoginView):
    template_name = "store/login.html"


class StoreLogoutView(LogoutView):
    next_page = "store:product_list"
