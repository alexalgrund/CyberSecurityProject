from django.contrib import admin
from django.urls import include, path
from django.contrib.auth import views as auth_views
from notes import views

admin.site.site_url = "/"
urlpatterns = [
    path("", views.index, name="home"),
    path("admin/", admin.site.urls),
    # path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("register/", views.register, name="register"),
    path("logs/", views.logs),
    # FLAW 5: Identification and Authentication Failures
    # The default login view does not limit failed login attempts.

    # FIX 5: Use a custom login view with attempt restrictions
    # path("login/", views.custom_login, name="login"),
]