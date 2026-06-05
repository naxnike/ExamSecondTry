from django.contrib import admin
from .models import Deal


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'amount', 'process', 'client', 'created_at')
    search_fields = ('title',)
    list_filter = ('process', 'client')