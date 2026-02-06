from django.urls import path
from .views import home, new_task, edit, new_cat, register, details, update_task_date, list_categories, edit_category, delete_category

urlpatterns = [
    path("", home, name="home"),
    path("new/", new_task, name="new_task"),
    path("edit/<int:pk>/", edit, name="edit_task"),
    path("new/category", new_cat, name="new_cat"),
    path("categories/", list_categories, name="list_categories"),
    path("category/edit/<int:pk>/", edit_category, name="edit_category"),
    path("category/delete/<int:pk>/", delete_category, name="delete_category"),
    path("register/", register, name="register"),
    path("details/<int:pk>/", details, name="details"),
    path("update_task_date/", update_task_date, name="update_task_date"),
]