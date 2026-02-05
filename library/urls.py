from django.urls import path
from library import views

urlpatterns = [
    path('', views.home, name='home'),
    path('issue/', views.issue_book, name='issue_book'),
    path('success/', views.issue_success, name='issue_success'),
    path('my-books/', views.my_books, name='my_books'),
    path('return/<int:record_id>/', views.return_book, name='return_book'),
]