
from django.contrib.auth import views as auth_views
from django.urls import path
from . import views



urlpatterns = [
    # الصفحة الرئيسية
    path("", views.home, name="home"),

    # المصادقة (Login / Sign up / Logout)
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),

    # استعادة كلمة المرور (Forget Password)
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="auth/password_reset.html",
            email_template_name="auth/password_reset_email.txt",
            subject_template_name="auth/password_reset_subject.txt",
            success_url="/password-reset/done/",
        ),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="auth/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="auth/password_reset_confirm.html",
            success_url="/reset/done/",
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="auth/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),

    path("download/<int:pk>/", views.download_template_file, name="download_template_file"),


    # لوحة التحكم المتكاملة (Dashboard)
    path("dashboard/", views.dashboard, name="dashboard"),
    path("dashboard/service/delete/<int:pk>/", views.delete_service, name="delete_service"),
    path("dashboard/template/delete/<int:pk>/", views.delete_template_item, name="delete_template_item"),
    path("dashboard/inquiry/delete/<int:pk>/", views.delete_inquiry, name="delete_inquiry"),
]
