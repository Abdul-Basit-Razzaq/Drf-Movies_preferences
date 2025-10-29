from factory.django import DjangoModelFactory
from factory import Faker , LazyFunction
from movies.models  import Movie
import datetime
import random
class MoviesFactory(DjangoModelFactory):
    class Meta:
        model = Movie

    title = Faker('sentence', nb_words=4)
    genre = Faker('pylist', nb_elements=3, variable_nb_elements=True, value_types=['str'])
    country = Faker('country')
    # extra_data = Faker('pydict', nb_elements=2, variable_nb_elements=True)
    release_year = Faker('pyint', min_value=1888, max_value=datetime.datetime.now().year)
    extra_data = LazyFunction(
        lambda: {"key": random.choice(["value1", "value2", "value3"]), "rating": random.randint(1, 10)}
    )