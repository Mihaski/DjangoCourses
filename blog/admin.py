from django.contrib import admin

# Register your models here.

from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'category', 'author')
    list_filter = ('category', 'author')
