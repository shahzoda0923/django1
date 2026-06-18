from django.shortcuts import render
from .models import Author, Genre, Book
from django.http import HttpResponse


def home(request):
    return HttpResponse("Kitob saytiga hush kelibsz!.  "
                        "<a href='/author-list'>   Yozuvchilar ro'yxati</a>,"
                        "<a href='/genere_list'>   Janrlar ro'yxati</a>,"
                        "<a href='/book_list'>  Kitoblar ro'yxati</a>")


def author_list(request):
    authors = Author.objects.all()
    authors_list = ""
    for author in authors:
        authors_list = f"<li>{author.name}</li>"
    return HttpResponse(f"<ul>{authors_list}</ul>")


def Genre_list(request):
    genre = Genre.objects.all()
    authors_list = ""
    for genre in Genre.objects.all():
        authors_list = f"<li>{genre.name}</li>"
    return HttpResponse(f"<ul>{authors_list}</ul>")

def book_list(request):
    books = Book.objects.all()
    books_list = ""
    for book in books:
        books_list = f"<li>{book.title}</li>"
    return HttpResponse(f"<ul>{books_list}</ul>")
