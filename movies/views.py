from urllib import response

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Movie
from .serializers import MovieSerializer

class MovieAPIView(APIView):
    """
    API endpoint to list all movies or create a new movie
    """

    def get(self, request):
        movies = Movie.objects.all()
        serializer = MovieSerializer(movies, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def delete(self, request,pk=None):
        try:
            movie = Movie.objects.get(pk=pk)
            movie.delete()
            return Response({"message:",f'Movie with ID {pk} deleted successfully.'},status=status.HTTP_204_NO_CONTENT)
        except Movie.DoesNotExist:
            return  Response("message:"f'Movie with ID {pk} not found')
    def get(self, request, pk=None):
        try:
            movie = Movie.objects.get(pk=pk)
            movie_serializer = MovieSerializer(movie)
            return Response(movie_serializer.data, status=status.HTTP_200_OK)
        except Movie.DoesNotExist:
            return Response(
                {"message": f"Movie with ID {pk} not found."},
                status=status.HTTP_404_NOT_FOUND
            )

    def put(self, request, pk=None):
        try:
            movie = Movie.objects.get(pk=pk)
        except Movie.DoesNotExist:
            return Response({"error": "Movie not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = MovieSerializer(movie, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
