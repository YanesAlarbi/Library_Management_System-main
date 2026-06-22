from django.urls import path
from .views import BookListView, BookDetailView, BorrowHistoryView,MyBookView, borrow_book, return_book, review_book   ,add_book, edit_book, delete_book, add_category, edit_category, delete_category ,category_list

urlpatterns = [
    path('book_list', BookListView.as_view(), name='book_list'),
    path('book/<int:pk>/', BookDetailView.as_view(), name='book_details'),
    path('borrow/<int:book_id>/', borrow_book, name='borrow_book'),
    path('book_history/', BorrowHistoryView.as_view(), name='profile'),
    path('category/<slug:category_slug>/', BookListView.as_view(), name='book_list_by_category'),
    path('return/<int:book_id>/', return_book, name='return_book'),
    path('review/<int:book_id>/', review_book, name='review_book'),
    path('my_books/', MyBookView.as_view(), name='my_books'),






      # New: Book management URLs
    path('book/add/', add_book, name='add_book'),
    path('book/edit/<int:pk>/', edit_book, name='edit_book'),
    path('book/delete/<int:pk>/', delete_book, name='delete_book'),

    # New: Category management URLs
    path('category/add/', add_category, name='add_category'),
    path('category/edit/<int:pk>/', edit_category, name='edit_category'),
    path('category/delete/<int:pk>/', delete_category, name='delete_category'),
    path('categories/', category_list, name='category_list'),
]









# from .views import (
#     BookListView, BookDetailView, BorrowHistoryView, MyBookView,
#     borrow_book, return_book, review_book,
#     add_book, edit_book, delete_book,          # New imports
#     add_category, edit_category, delete_category  # New imports
# )

# urlpatterns = [
#     # Existing URLs
#     path('book_list', BookListView.as_view(), name='book_list'),
#     path('book/<int:pk>/', BookDetailView.as_view(), name='book_details'),
#     path('borrow/<int:book_id>/', borrow_book, name='borrow_book'),
#     path('book_history/', BorrowHistoryView.as_view(), name='profile'),
#     path('category/<slug:category_slug>/', BookListView.as_view(), name='book_list_by_category'),
#     path('return/<int:book_id>/', return_book, name='return_book'),
#     path('review/<int:book_id>/', review_book, name='review_book'),
#     path('my_books/', MyBookView.as_view(), name='my_books'),

#     # New: Book management URLs
#     path('book/add/', add_book, name='add_book'),
#     path('book/edit/<int:pk>/', edit_book, name='edit_book'),
#     path('book/delete/<int:pk>/', delete_book, name='delete_book'),

#     # New: Category management URLs
#     path('category/add/', add_category, name='add_category'),
#     path('category/edit/<int:pk>/', edit_category, name='edit_category'),
#     path('category/delete/<int:pk>/', delete_category, name='delete_category'),
#     path('categories/', category_list, name='category_list'),
# ]