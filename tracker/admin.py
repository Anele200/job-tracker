from django.contrib import admin
from .models import Application, ChecklistItem


class ChecklistInline(admin.TabularInline):
    model = ChecklistItem
    extra = 1


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("company", "role", "closing_date", "status", "user")
    list_filter = ("status",)
    inlines = [ChecklistInline]