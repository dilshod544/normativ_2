from django.urls import path
from .views import PostCreateAPIView, PostDetailAPIView

urlpatterns = [
    path('posts/', PostCreateAPIView.as_view(), name='post-list-create'),
    path('posts-detail/<int:pk>/', PostDetailAPIView.as_view(), name='posts-detail'),
]