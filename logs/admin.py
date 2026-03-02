from django.contrib import admin
from .models import RequestLog
# Register your models here.
@admin.register(RequestLog)
class RequestLogAdmin(admin.ModelAdmin):
    list_display = ('ip_address','endpoint','status_code')
    