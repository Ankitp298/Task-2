from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# Register your models here.


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    ordering = ["-date_joined"]
    list_display = [
        "email",
        "role",
        "is_verified",
        "is_staff",
        "is_active",
        "date_joined",
    ]
    list_filter = [
        "role",
        "is_verified",
        "is_staff",
        "is_active",
        "date_joined",
    ]
    search_fields = ["email"]
    readonly_fields = ["date_joined", "last_login"]

    fieldsets = (
        ("Login Credentials", {
            "fields": ("email", "password")
        }),
        ("Permissions", {
            "fields": (
                "role",
                "is_active",
                "is_staff",
                "is_superuser",
                "is_verified",
                "groups",
                "user_permissions",
            )
        }),
        ("Important Dates", {
            "fields": ("last_login", "date_joined")
        }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "password1", "password2", "role"),
        }),
    )