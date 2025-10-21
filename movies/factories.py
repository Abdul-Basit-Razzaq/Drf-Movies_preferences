from factory.django import DjangoModelFactory
from factory import Faker
from movies.models  import Movie
class MoviesFactory(DjangoModelFactory):
    class Meta:
        model = Movie
        title=Faker('sentence',nb_words=4)
        genre=Faker('pylist',nfb_elements=3,variable_nb_elements=True,value_types=['str'])