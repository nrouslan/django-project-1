from django.contrib import admin

from .models import Article


@admin.register(Article)
class PostAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "author", "status", "published_at"]
    list_filter = ["status", "author", "published_at", "created_at"]
    search_fields = ["title", "body"]
    ordering = ["status", "published_at"]
    date_hierarchy = "published_at"
    show_facets = admin.ShowFacets.ALWAYS
    prepopulated_fields = {"slug": ("title",)}
    raw_id_fields = ["author"]
