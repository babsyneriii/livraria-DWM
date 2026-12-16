from django.contrib import admin
from .models import Author, Category, Book, Review


class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0


class BookAdmin(admin.ModelAdmin):
    inlines = [ReviewInline]
    list_display = ('title', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('title', 'authors__name')
    filter_horizontal = ('authors',)


admin.site.register(Author)
admin.site.register(Category)
admin.site.register(Book, BookAdmin)
