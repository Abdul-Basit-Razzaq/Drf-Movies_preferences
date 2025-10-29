# from django.contrib.admin.actions import delete_selected
# from django.urls import path
# from .views import MovieAPIView
# from .views import  MovieAPIView.delete_selected()
# app_name = "movies"
#
# urlpatterns = [
#     path('api/movies/', MovieAPIView.as_view(), name='movie-api'),
#     path('api/movies/<int:pk>/', MovieAPIView.as_view(), name='movie-delete'),
# ]
from django.urls import path
from .views import MovieAPIView

app_name = "movies"

urlpatterns = [
    path('api/movies/', MovieAPIView.as_view(), name='movie-api'),
    path('api/movies/<int:pk>/', MovieAPIView.as_view(), name='movie-details')
]
