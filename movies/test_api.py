import pytest
from django.urls import reverse
from rest_framework import status
import json
from movies.models import Movie # Use relative import if inside movies app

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
