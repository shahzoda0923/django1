from django.contrib import admin
from django.urls import path, include
from . import views author_list

urlpatterns = [
    path('author_list/', author_list),
]

