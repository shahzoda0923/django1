from django.contrib import admin
from django.urls import path, include
from .views import author_list, home,Genre_list,book_list
urlpatterns = [
    path('', home),
    path('author-list/', author_list),
    path('genere_list/', Genre_list),
    path('book_list/', book_list),
]