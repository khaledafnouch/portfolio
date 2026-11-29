from django.shortcuts import redirect, render
from .models import Inquiry, Service, TemplateItem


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
