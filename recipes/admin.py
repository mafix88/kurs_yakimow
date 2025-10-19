from django.contrib import admin
from django.utils.html import format_html
from .models import Recipe

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'difficulty', 'cooking_time', 'servings', 'created_at', 'image_preview')
    list_filter = ('category', 'difficulty', 'created_at')
    search_fields = ('title', 'description', 'ingredients')
    readonly_fields = ('created_at', 'updated_at', 'image_preview')
    list_per_page = 20
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description', 'category', 'difficulty', 'image', 'image_preview')
        }),
        ('Детали рецепта', {
            'fields': ('ingredients', 'instructions', 'cooking_time', 'servings')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 100px; max-width: 100px;" />', obj.image.url)
        return "Нет изображения"
    image_preview.short_description = 'Превью'

    class Media:
        css = {
            'all': ('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css',)
        }