from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from .models import Task, Category, CustomUser


class NewTaskForm(ModelForm):
    class Meta:
        model = Task
        exclude = ("user",)


class NewCategoryForm(ModelForm):
    class Meta:
        model = Category
        exclude = ("user",)


class UserRegistrationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("username", "email", "is_psychopath")
