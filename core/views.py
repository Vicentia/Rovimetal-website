from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm, RegisterForm
from django.contrib.auth import logout
from django.core.mail import send_mail
from django.conf import settings


def logout_view(request):
    logout(request)
    next_url = request.GET.get("next") or "acasa"
    return redirect(next_url)
                    
def home(request):
    return render(request, "core/index.html")


def productie(request):
    products = Product.objects.all().order_by("-created_at")

    is_admin = request.user.is_authenticated and (
        request.user.username == "sorinstroe" 
        or request.user.username == "vicentiastroe"
    )

    return render(request, "core/productie.html", {
        "products": products,
        "is_admin": is_admin
    })


def dotari(request):
    return render(request, "core/dotari.html")


def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect("acasa")
    return render(request, "core/login.html", {"form": form})


def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data["password"])
        user.save()
        login(request, user)
        return redirect("acasa")
    return render(request, "core/register.html", {"form": form})


def account_view(request):
    if not request.user.is_authenticated:
        return render(request, "core/account_guest.html")

    if request.method == "POST":
        request.user.first_name = request.POST.get("name", request.user.first_name)
        request.user.last_name = request.POST.get("last_name", request.user.last_name)
        request.user.email = request.POST.get("email", request.user.email)
        request.user.save()
        return redirect("account")

    return render(request, "core/account_user.html")


def is_admin_user(user):
    return user.is_authenticated and (user.username == "sorinstroe" or user.username == "vicentiastroe")   

def contact(request):
    context = {}
    if request.method == "POST":
        nume = request.POST.get("nume", "").strip()
        email = request.POST.get("email", "").strip()
        mesaj = request.POST.get("mesaj", "").strip()

        text_email = (
            "Mesaj nou de pe formularul de contact Rovimetal\n\n"
            f"Nume: {nume or '(necompletat)'}\n"
            f"E-mail: {email or '(necompletat)'}\n\n"
            "Mesaj:\n"
            f"{mesaj or '(necompletat)'}"
        )

        send_mail(
            subject=f"Mesaj de contact de la {nume}",
            message=text_email,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=["vicentia.stroe@gmail.com"],
            fail_silently=False,
        )

        context["sent"] = True 

    return render(request, "core/contact.html", context)



@login_required
@user_passes_test(is_admin_user)
def add_product(request):
    form = ProductForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("productie")
    return render(request, "core/add_product.html", {"form": form})

@login_required
@user_passes_test(is_admin_user)
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, request.FILES or None, instance=product)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("productie")
    return render(request, "core/edit_product.html", {"form": form, "product": product})


@login_required
@user_passes_test(is_admin_user)
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("productie")
    return render(request, "core/delete_product.html", {"product": product})
