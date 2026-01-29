from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="indexpage"),
    path("register/", views.register, name="registerpage"),
    path("home/", views.home, name="homepage"),
    path("logout/", views.logout_view, name="logout"),

]
