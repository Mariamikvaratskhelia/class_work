from django.urls import path
from .views import *

urlpatterns = [
    # Products
    path('products/', ProductListCreateView.as_view()),
    path('products/<int:pk>/', ProductDetailView.as_view()),

    # Tags
    path('tags/', TagListCreateView.as_view()),
    path('tags/<int:pk>/', TagDeleteView.as_view()),

    # Categories
    path('categories/', CategoryListCreateView.as_view()),

    # Reviews
    path('reviews/', ReviewCreateView.as_view()),
    path('products/<int:product_id>/reviews/', ProductReviewListView.as_view()),
    path('reviews/<int:pk>/', ReviewDeleteView.as_view()),
]