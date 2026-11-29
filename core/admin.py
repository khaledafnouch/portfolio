from django.contrib import admin
from .models import Inquiry, Service, TemplateItem


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title_fr", "title_ar", "is_active", "order")
    list_editable = ("is_active", "order")


@admin.register(TemplateItem)
class TemplateItemAdmin(admin.ModelAdmin):
    list_display = ("title_fr", "pricing_type", "price", "tech_stack", "is_active")
    list_filter = ("pricing_type", "is_active")
    list_editable = ("is_active",)


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
