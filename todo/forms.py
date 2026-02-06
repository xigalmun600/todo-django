from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import Task, Category


class NewTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        exclude = ("user",)
        widgets = {
            "due_date": forms.DateTimeInput(
                format="%Y-%m-%dT%H:%M",
                attrs={"type": "datetime-local"}
            ),
        }


class NewCategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        exclude = ("user",)


class UserRegistrationForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        fields = ("username", "email")