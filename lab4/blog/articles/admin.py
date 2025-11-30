# articles/admin.py
from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """
    Настройки отображения модели Article в административной панели.
    """
    list_display = ("title", "author", "short_text", "created_at")
    search_fields = ("title", "author__username")
    list_filter = ("created_at",)
