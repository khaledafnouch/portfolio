
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from .models import Inquiry, Service, TemplateItem
from django.http import FileResponse, Http404
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme



def home(request):
    submitted = request.GET.get("sent") == "1"

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and message:
            Inquiry.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
            )
            return redirect("/?sent=1#contact")

    services = Service.objects.filter(is_active=True)
    items = TemplateItem.objects.filter(is_active=True)

    context = {
        "services": services,
        "items": items,
        "submitted": submitted,
    }
    return render(request, "pages/home.html", context)


@login_required
def dashboard(request):
    context = {
        "services_count": Service.objects.count(),
        "items_count": TemplateItem.objects.count(),
        "inquiries": Inquiry.objects.all()[:20],
    }
    return render(request, "pages/dashboard.html", context)





def is_admin_user(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


def home(request):
    submitted = request.GET.get("sent") == "1"

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and message:
            Inquiry.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
            )
            return redirect("/?sent=1#contact")

    services = Service.objects.filter(is_active=True)
    items = TemplateItem.objects.filter(is_active=True)

    return render(
        request,
        "pages/home.html",
        {
            "services": services,
            "items": items,
            "submitted": submitted,
        },
    )


def login_view(request):
    next_url = request.GET.get("next") or request.POST.get("next")

    if request.user.is_authenticated:
        if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
            return redirect(next_url)
        if request.user.is_staff or request.user.is_superuser:
            return redirect("dashboard")
        return redirect("home")

    error = None
    if request.method == "POST":
        identifier = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        username = identifier
        if "@" in identifier:
            matched_user = User.objects.filter(email__iexact=identifier).first()
            if matched_user:
                username = matched_user.username

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            if user.is_staff or user.is_superuser:
                return redirect("dashboard")
            return redirect("home")
        else:
            error = "invalid"

    return render(request, "auth/login.html", {"error": error, "next": next_url or ""})





  
def signup_view(request):
    if request.user.is_authenticated:
        if request.user.is_staff or request.user.is_superuser:
            return redirect("dashboard")
        return redirect("home")

    error = None
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password1 = request.POST.get("password1", "")
        password2 = request.POST.get("password2", "")

        if not username or not email or not password1:
            error = "missing"
        elif password1 != password2:
            error = "mismatch"
        elif User.objects.filter(username__iexact=username).exists():
            error = "username_taken"
        elif User.objects.filter(email__iexact=email).exists():
            error = "email_taken"
        else:
            # حساب الزائر ينشأ كـ is_staff=False
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
            )
            login(request, user)
            return redirect("home")

    return render(request, "auth/signup.html", {"error": error})


def logout_view(request):
    logout(request)
    return redirect("home")


@user_passes_test(is_admin_user, login_url="login")
def dashboard(request):
    if request.method == "POST":
        action = request.POST.get("action")

        if action == "add_service":
            Service.objects.create(
                title_fr=request.POST.get("title_fr", "").strip(),
                title_ar=request.POST.get("title_ar", "").strip(),
                description_fr=request.POST.get("description_fr", "").strip(),
                description_ar=request.POST.get("description_ar", "").strip(),
                order=int(request.POST.get("order") or 0),
                is_active=True,
            )
            messages.success(request, "Service ajouté avec succès.")
            return redirect("dashboard")

        elif action == "add_template":
            pricing_type = request.POST.get("pricing_type", "free")
            price_val = request.POST.get("price") or "0"
            if pricing_type == "free":
                price_val = "0"

            TemplateItem.objects.create(
                title_fr=request.POST.get("title_fr", "").strip(),
                title_ar=request.POST.get("title_ar", "").strip(),
                short_desc_fr=request.POST.get("short_desc_fr", "").strip(),
                short_desc_ar=request.POST.get("short_desc_ar", "").strip(),
                about_fr=request.POST.get("about_fr", "").strip(),
                about_ar=request.POST.get("about_ar", "").strip(),
                features_fr=request.POST.get("features_fr", "").strip(),
                features_ar=request.POST.get("features_ar", "").strip(),
                pricing_type=pricing_type,
                price=price_val,
                tech_stack=request.POST.get("tech_stack", "Django • HTML/CSS • JS").strip(),
                thumbnail=request.FILES.get("thumbnail"),
                demo_url=request.POST.get("demo_url", "").strip(),
                download_file=request.FILES.get("download_file"),
                is_active=True,
            )
            messages.success(request, "Template / Application ajouté avec succès.")
            return redirect("dashboard")

    services = Service.objects.all()
    items = TemplateItem.objects.all()
    inquiries = Inquiry.objects.all()
    users_count = User.objects.filter(is_staff=False).count()

    context = {
        "services": services,
        "items": items,
        "inquiries": inquiries,
        "free_count": items.filter(pricing_type="free").count(),
        "paid_count": items.filter(pricing_type="paid").count(),
        "users_count": users_count,
    }
    return render(request, "pages/dashboard.html", context)


@user_passes_test(is_admin_user, login_url="login")
def delete_service(request, pk):
    if request.method == "POST":
        get_object_or_404(Service, pk=pk).delete()
    return redirect("dashboard")


@user_passes_test(is_admin_user, login_url="login")
def delete_template_item(request, pk):
    if request.method == "POST":
        get_object_or_404(TemplateItem, pk=pk).delete()
    return redirect("dashboard")


@user_passes_test(is_admin_user, login_url="login")
def delete_inquiry(request, pk):
    if request.method == "POST":
        get_object_or_404(Inquiry, pk=pk).delete()
    return redirect("dashboard") 



def download_template_file(request, pk):
    item = get_object_or_404(TemplateItem, pk=pk, is_active=True)

    if item.pricing_type != "free" or not item.download_file:
        raise Http404("Fichier indisponible.")

    if not request.user.is_authenticated:
        login_url = reverse("login")
        return redirect(f"{login_url}?next={request.path}")

    return FileResponse(
        item.download_file.open("rb"),
        as_attachment=True,
        filename=item.download_file.name.split("/")[-1],
    )