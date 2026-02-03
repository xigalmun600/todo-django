from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .forms import NewTaskForm, NewCategoryForm, UserRegistrationForm


# Create your views here.
@login_required
def home(request):
    """landing page"""
    return render(request, "todo/home.html")


@login_required
def new_task(request):
    """new object"""
    form = NewTaskForm()
    return render(request, "todo/new_task.html", {"form": form})


@login_required
def new_cat(request):
    """new object"""
    if request.method == "POST":
        form = NewCategoryForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect("home")

    form = NewCategoryForm()
    return render(request, "todo/new_category.html", {"form": form})


def register(request):
    """register user"""
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserRegistrationForm()
    return render(request, "registration/register.html", {"form": form})
