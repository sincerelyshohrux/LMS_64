# project/urls.py
from django.urls import path
from .views import add_book
from django.urls import path
from .views import add_book, add_book

urlpatterns = [
    path('', add_book, name='book_list'),   # 👈 MUHIM
    path('add/', add_book, name='add_book'),
]