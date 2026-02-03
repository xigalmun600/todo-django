from django.urls import path
from .views import home, new_task, new_cat, register

urlpatterns = [
    path("", home, name="home"),
    path("new/", new_task, name="new_task"),
    path("new/category", new_cat, name="new_cat"),
    path("register/", register, name="register"),
]
