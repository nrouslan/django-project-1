from django.contrib import admin

from .models import Article, Comment


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "author", "status", "published_at"]
    list_filter = ["status", "author", "published_at", "created_at"]
    search_fields = ["title", "body"]
    ordering = ["status", "published_at"]
    date_hierarchy = "published_at"
    show_facets = admin.ShowFacets.ALWAYS
    prepopulated_fields = {"slug": ("title",)}
    raw_id_fields = ["author"]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ["article", "name", "email", "is_active", "created_at"]
    list_filter = ["is_active", "created_at", "updated_at"]
    search_fields = ["name", "email", "body"]
