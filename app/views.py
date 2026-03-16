from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import Watch, Cart

def login_page(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


def signup_page(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        user.save()

        messages.success(request, "Account created successfully")

        return redirect("login")

    return render(request, "signup.html")

def home(request):
    watches = Watch.objects.all()
    return render(request, 'index.html', {'watches': watches})


def product_detail(request, id):
    watch = get_object_or_404(Watch, id=id)
    return render(request, 'products.html', {'watch': watch})


def add_to_cart(request, id):
    watch = get_object_or_404(Watch, id=id)

    Cart.objects.create(
        watch=watch
    )

    return redirect('cart')


def cart(request):
    items = Cart.objects.all()
    return render(request, 'cart.html', {'items': items})


def remove_from_cart(request, id):
    item = get_object_or_404(Cart, id=id)
    item.delete()
    return redirect('cart')

def buy_now(request):

    items = Cart.objects.all()

    total = sum(items.watch.price for item in items)

    return render(request, 'buy.html',{
        'items': items,
        'total':total
    })
