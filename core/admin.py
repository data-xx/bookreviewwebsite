from django.contrib import admin
from core.models import Book, Author, Review

# Register your models here.


#adding book model to the admin
class BookAdmin(admin.ModelAdmin):

    list_display = ['title', 'cover', 'category', 'author', 'summary', 'release_year' ]

admin.site.register(Book, BookAdmin)


#adding author model to the admin
class AuthorAdmin(admin.ModelAdmin):

    list_display = ['name', 'biography']

admin.site.register(Author, AuthorAdmin)


#adding review model to the admin
class ReviewAdmin(admin.ModelAdmin):

    list_display = ['book', 'user', 'review_text', 'date_created', 'date_updated']

admin.site.register(Review, ReviewAdmin)