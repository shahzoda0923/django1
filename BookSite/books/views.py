from django.shortcuts import render
from .models import Author, Genre, Book
from django.http import HttpResponse
# Create your views here.

def author_list(request):
    authors = Author.objects.all()
    author_list = ""
    for author in authors:
        author_list += f"<li>{author.name}</li>"
    return HttpResponse(f"<ul>{author_list}</ul>")