from django.contrib import admin

from .models import UserAccount


@admin.register(UserAccount)
class UserAccountAdmin(admin.ModelAdmin):
    list_display = ("email", "first_name", "last_name", "is_active", "is_admin")
    search_fields = ("email",)
    fields = ("email", "first_name", "last_name", "is_active")

    def has_add_permission(self, request):
        return False
