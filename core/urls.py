from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("", views.home, name="acasa"),
    path("productie/", views.productie, name="productie"),
    path("dotari/", views.dotari, name="dotari"),
    path("contact/", views.contact, name="contact"),

    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("contul-tau/", views.account_view, name="account"),
    path("logout/", views.logout_view, name="logout"),

    path("productie/add/", views.add_product, name="add_product"),
    path("productie/<int:pk>/edit/", views.edit_product, name="edit_product"),
    path("productie/<int:pk>/delete/", views.delete_product, name="delete_product"),

    path(
        "resetare-parola/",
        auth_views.PasswordResetView.as_view(
            template_name="core/password_reset.html",
            email_template_name="core/password_reset_email.txt",
            subject_template_name="core/password_reset_subject.txt",
            success_url=reverse_lazy("password_reset_done"),
        ),
        name="password_reset",
    ),


    path(
        "resetare-parola/trimis/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="core/password_reset_done.html",
        ),
        name="password_reset_done",
    ),

    path(
        "resetare-parola/confirmare/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="core/password_reset_confirm.html",
            success_url=reverse_lazy("password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),

    path(
        "resetare-parola/complet/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="core/password_reset_complete.html",
        ),
        name="password_reset_complete",
    ),
]
