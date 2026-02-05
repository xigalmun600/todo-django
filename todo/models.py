from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    """Custom user"""

    dark_theme = models.BooleanField(default=False)

    def __str__(self):
        return self.username


class Category(models.Model):
    """Category class"""

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    user = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, related_name="categories"
    )

    def __str__(self):
        return self.title


class Task(models.Model):
    """Task class"""

    class Priority(models.IntegerChoices):
        LOW = 1, "Low"
        MEDIUM = 2, "Medium"
        HIGH = 3, "High"

    class Status(models.TextChoices):
        TODO = "todo", "To do"
        IN_PROGRESS = "progress", "In progress"
        DONE = "done", "Done"

    # Status
    priority = models.IntegerField(choices=Priority.choices, default=Priority.MEDIUM)
    status = models.CharField(max_length=8, choices=Status.choices, default=Status.TODO)

    # Fields
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    due_date = models.DateTimeField(null=True, blank=True)
    all_day = models.BooleanField(default=False)

    # Keys
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="tasks")
    categories = models.ManyToManyField(Category, blank=True)

    def __str__(self):
        return self.title


class Subtask(models.Model):
    """Subtask class"""

    title = models.CharField(max_length=200)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="subtasks")
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Attachment(models.Model):
    """Attachment class"""

    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="attachments")
    file = models.FileField(upload_to="attachments/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
