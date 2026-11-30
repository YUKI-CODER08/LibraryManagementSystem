from django.urls import path
from . import views

urlpatterns = [

    # USER
    path('browse/', views.user_book_list_view, name='user_book_list'),
    path('book/<int:pk>/', views.user_book_detail_view, name='user_book_detail'),

    # ADMIN BOOK DETAIL
    path('admin/books/<int:pk>/', views.admin_book_detail_view, name='admin_book_detail'),

    # PDF READING & DOWNLOAD
    path('book/<int:pk>/read/', views.read_book_view, name='read_book'),
    path('book/<int:pk>/download/', views.download_book_view, name='download_book'),
    path(
    'book/<int:pk>/cover/',
    views.public_book_cover_view,
    name='public_book_cover'
),
    # BOOK MANAGEMENT
    path('books/', views.book_list_view, name='book_list'),
    path('books/add/', views.book_create_view, name='book_add'),
    path('books/edit/<int:pk>/', views.book_edit_view, name='book_edit'),
    path('books/delete/<int:pk>/', views.book_delete_view, name='book_delete'),

    # AUTHOR MANAGEMENT
    path('authors/', views.author_list_view, name='author_list'),
    path('authors/add/', views.author_create_view, name='author_add'),
    path('authors/edit/<int:pk>/', views.author_edit_view, name='author_edit'),
    path('authors/delete/<int:pk>/', views.author_delete_view, name='author_delete'),

    # CATEGORY MANAGEMENT
    path('categories/', views.category_list_view, name='category_list'),
    path('categories/add/', views.category_create_view, name='category_add'),
    path('categories/edit/<int:pk>/', views.category_edit_view, name='category_edit'),
    path('categories/delete/<int:pk>/', views.category_delete_view, name='category_delete'),

]