from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .forms import NewTaskForm, NewCategoryForm, UserRegistrationForm
from .models import Task


# Create your views here.
@login_required
def home(request):
    """landing page"""
    tasks = Task.objects.filter(user=request.user)
    return render(request, "todo/home.html", {"tasks": tasks})


@login_required
def new_task(request):
    """new object"""
    form = NewTaskForm()

    if request.method == "POST":
        form = NewTaskForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect("home")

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


@login_required
def edit(request, pk):
    """edit task"""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        form = NewTaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = NewTaskForm(instance=task)
    return render(request, "todo/edit_task.html", {"form": form, "task": task})


@login_required
def details(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, "todo/details.html", {"task": task})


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
