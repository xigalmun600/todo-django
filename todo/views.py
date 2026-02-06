import json
from django.utils import timezone
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .forms import NewTaskForm, NewCategoryForm, UserRegistrationForm
from .models import Task, Category

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, "todo/home.html", {"tasks": tasks})

@login_required
@require_POST
def update_task_date(request):
    try:
        data = json.loads(request.body)
        task_id = data.get('task_id')
        new_date_str = data.get('new_date')
        
        task = get_object_or_404(Task, id=task_id, user=request.user)
        task.due_date = new_date_str
        task.save()
        
        return JsonResponse({'status': 'success'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def new_task(request):
    initial_date = timezone.localtime(timezone.now()).strftime("%Y-%m-%dT%H:%M")
    form = NewTaskForm(initial={'due_date': initial_date})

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
def list_categories(request):
    categories = Category.objects.filter(user=request.user)
    return render(request, "todo/list_categories.html", {"categories": categories})


@login_required
def edit_category(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    if request.method == "POST":
        form = NewCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect("list_categories")
    else:
        form = NewCategoryForm(instance=category)
    return render(request, "todo/edit_category.html", {"form": form, "category": category})

@login_required
def delete_category(request, pk):
    category = get_object_or_404(Category, pk=pk, user=request.user)
    if request.method == "POST":
        category.delete()
        return redirect("list_categories")
    return render(request, "todo/delete_category_confirm.html", {"category": category})


@login_required
def edit(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == "POST":
        form = NewTaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = NewTaskForm(instance=task)
        if task.due_date:
            form.initial["due_date"] = timezone.localtime(task.due_date).strftime("%Y-%m-%dT%H:%M")
        else:
            form.initial["due_date"] = timezone.localtime(timezone.now()).strftime("%Y-%m-%dT%H:%M")
    return render(request, "todo/edit_task.html", {"form": form, "task": task})

@login_required
def details(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, "todo/details.html", {"task": task})


def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserRegistrationForm()
    return render(request, "registration/register.html", {"form": form})