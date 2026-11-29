from django.db import models


class Service(models.Model):
    title_fr = models.CharField(max_length=150)
    title_ar = models.CharField(max_length=150)
    description_fr = models.TextField()
    description_ar = models.TextField()
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title_fr


class TemplateItem(models.Model):
    PRICING_CHOICES = [
        ("free", "Gratuit"),
        ("paid", "Payant"),
    ]

    title_fr = models.CharField(max_length=150)
    title_ar = models.CharField(max_length=150)

    short_desc_fr = models.CharField(max_length=250, default="")
    short_desc_ar = models.CharField(max_length=250, default="")

    # تفاصيل À propos / حول المشروع الكاملة
    about_fr = models.TextField(blank=True)
    about_ar = models.TextField(blank=True)

    # المزايا الرئيسية (مفصولة بسطر جديد في لوحة الإدارة)
    features_fr = models.TextField(blank=True, help_text="ميزة في كل سطر")
    features_ar = models.TextField(blank=True, help_text="ميزة في كل سطر")

    pricing_type = models.CharField(max_length=10, choices=PRICING_CHOICES, default="free")
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    tech_stack = models.CharField(max_length=120, default="Django • HTML/CSS • JS")

    thumbnail = models.ImageField(upload_to="templates_thumbs/", blank=True, null=True)
    demo_url = models.URLField(blank=True, help_text="رابط معاينة أو تجربة مباشرة")
    download_file = models.FileField(
        upload_to="free_templates/",
        blank=True,
        null=True,
        help_text="ملف مضغوط ZIP للقوالب أو التطبيقات المجانية",
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title_fr} ({self.get_pricing_type_display()})"



class Inquiry(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject or 'Message'}"