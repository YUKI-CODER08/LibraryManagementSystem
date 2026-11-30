from django.contrib import admin
from .models import (
    Author,
    Category,
    Book,
    BookAuthor,
    BookCategory
)


class BookAuthorInline(admin.TabularInline):
    model = BookAuthor
    extra = 1


class BookCategoryInline(admin.TabularInline):
    model = BookCategory
    extra = 1


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'language',
        'status',
        'created_at'
    )

    list_filter = (
        'status',
        'language',
        'categories'
    )

    search_fields = (
        'title',
        'authors__name'
    )

    inlines = [
        BookAuthorInline,
        BookCategoryInline
    ]