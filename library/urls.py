from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('books/', views.books_list, name='books_list'),
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
    path('books/<int:book_pk>/borrow/', views.borrow_book, name='borrow_book'),
    path('books/<int:book_pk>/reserve/', views.reserve_book, name='reserve_book'),
    path('borrow/<int:record_pk>/return/', views.return_book, name='return_book'),
    path('students/', views.students_list, name='students_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('categories/', views.categories, name='categories'),
    path('categories/<int:pk>/books/', views.category_books, name='category_books'),
    path('search/', views.search, name='search'),
]
