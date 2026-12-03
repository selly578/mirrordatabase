from django.contrib import admin
from .models import AccountOfficer

# Register your models here.

@admin.register(AccountOfficer)
class AccountOfficerAdmin(admin.ModelAdmin):
    list_display = ("id","nama","manager")