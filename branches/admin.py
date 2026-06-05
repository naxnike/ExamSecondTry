from django.contrib import admin
from .models import Branch, Process


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'address')
    search_fields = ('name', 'address')


@admin.register(Process)
class ProcessAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'branch')
    search_fields = ('name',)
    list_filter = ('branch',)