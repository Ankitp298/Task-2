from django.contrib import admin
from django.utils.html import format_html
from .models import UploadedFile


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "file_link",
        "colored_status",
        "short_hash",
        "created_at",
    )

    list_filter = ("status", "created_at")
    search_fields = ("file_hash",)
    readonly_fields = ("created_at", "file_hash")

    ordering = ("-created_at",)

    def file_link(self, obj):
        if obj.file:
            filename = obj.file.name.split("/")[-1]
            return format_html(
                '<p >{}</p>',
                filename
            )
        return "-"
    file_link.short_description = "File"

    def short_hash(self, obj):
        return obj.file_hash[:10] + "..."
    short_hash.short_description = "Hash"

    def colored_status(self, obj):
        colors = {
            "PENDING": "#f39c12",
            "PROCESSING": "#3498db",
            "COMPLETED": "#2ecc71",
            "FAILED": "#e74c3c",
        }
        return format_html(
            '<span style="color:white; background:{}; padding:4px 10px; border-radius:12px;">{}</span>',
            colors.get(obj.status, "gray"),
            obj.status,
        )
    colored_status.short_description = "Status"