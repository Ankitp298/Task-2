from django.contrib import admin
from .models import Notification
# Register your models here.

# admin.site.register(Notification)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "created_at",
    )

    list_filter = ("is_read", "created_at")
    search_fields = ("user__email", "message")
    readonly_fields = ("created_at",)

    ordering = ("-created_at",)
