from django.urls import path
from . import views

urlpatterns = [

    path('', views.homepage, name = "homepage"),
    path('books/', views.books, name = "books"),
    path('sign_in/', views.sign_in, name= "sign_in"),
    path('register/', views.register, name= "register"),
    path('add_book/', views.add_book, name = "add_book"),
    path('add_author/', views.add_author, name = "add_author"),
    path('my_review/', views.my_review, name = "my_review"),
    path('delete_review/<id>/', views.delete_review, name= "delete_review"),
    path('book_details/<id>/<title>/', views.book_details, name="book_details"),
    path('edit_review/<id>/', views.edit_review, name="edit_review"),
    path('sign_out/', views.sign_out, name="sign_out")

]