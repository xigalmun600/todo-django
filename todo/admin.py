from django.contrib import admin
from .models import Category, CustomUser, Task, Subtask, Attachment

# Register your models here.
admin.site.register(Category)
admin.site.register(CustomUser)
admin.site.register(Task)
admin.site.register(Subtask)
admin.site.register(Attachment)