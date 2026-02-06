from django.urls import path
from .views import home, new_task, edit, new_cat, register, details

urlpatterns = [
    path("", home, name="home"),
    path("new/", new_task, name="new_task"),
    path("edit/<int:pk>/", edit, name="edit_task"),
    path("new/category", new_cat, name="new_cat"),
    path("register/", register, name="register"),
    path("details/<int:pk>/", details, name="details"),
]
