from django.contrib import admin

# Register your models here.
from django.contrib.auth.admin import UserAdmin
from .models import User

print("Loading users admin...")
admin.site.register(User, UserAdmin)
