from django.contrib import admin
from .models import ServiceCategory, PortfolioItem

@admin.register(ServiceCategory)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(PortfolioItem)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'completion_date')
    list_filter = ('category',)
    search_fields = ('title', 'description')