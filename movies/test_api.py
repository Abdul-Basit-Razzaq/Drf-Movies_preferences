import pytest
from django.urls import reverse
from rest_framework import status
import json
from movies.models import Movie # Use relative import if inside movies app
from movies.models import Movie
from movies.factories import MoviesFactory
from django.test import override_settings
@pytest.mark.django_db
def test_create_movie(client):
    url = reverse('movies:movie-api')
    data = {
        "title": "A New Hope",
        "genres": json.dumps(["Sci-Fi", "Adventure"])
    }
    response = client.post(url, data)
    assert response.status_code == status.HTTP_201_CREATED, response.json()
    assert Movie.objects.filter(title="A New Hope").count() == 1
#
# @pytest.mark.django_db
# @override_settings(REST_FRAMEWORK={'PAGE_SIZE': 10})  # Override the PAGE_SIZE setting
# def test_list_movies_with_pagination(client):
#     # Create a batch of movies
#     movies = MoviesFactory.create_batch(10)
#
#     # Define the URL for the list movies endpoint
#     url = reverse('movies:movie-api')
#
#     # Perform a GET request to the list endpoint
#     response = client.get(url)
#     assert response.status_code == status.HTTP_200_OK
#
#     # Convert the response data to JSON
#     data = response.json()
#
#     # Assert the structure of the paginated response
#     assert "count" in data
#     assert "next" in data
#     assert "previous" in data
#     assert "results" in data
#
#     # Assert that the count matches the total number of movies created
#     assert data["count"] == 10
#
#     # Assert pagination metadata
#     assert data["next"] is None
#     assert data["previous"] is None
#
#     # Assert that the number of movies in the results matches PAGE_SIZE
#     assert len(data["results"]) == 10
#
#     # Ensure the returned movies match the expected movies
#     returned_movie_ids = {movie_data["id"] for movie_data in data["results"]}
#     expected_movie_ids = {movie.id for movie in movies}
#     assert returned_movie_ids == expected_movie_ids
#
#     # Verify each movie contains the expected keys
#     for movie_data in data["results"]:
#         assert set(movie_data.keys()) == {"id", "title", "genres"}