import django_filters
from .models import Director,Actor,Genre,Movie

class MovieFilter(django_filters.FilterSet):



    movie_name = django_filters.CharFilter(
        field_name='movie_name',
        lookup_expr='icontains'
    )

    class Meta:
        model = Movie
        fields = ['movie_name']

class DirectorFilter(django_filters.FilterSet):
    director = django_filters.NumberFilter(field_name='director__id')

    class Meta:
        model = Director
        fields = ['director']

class GenreFilter(django_filters.FilterSet):
    genre = django_filters.NumberFilter(field_name='genre__id')

    class Meta:
        model = Genre
        fields = ['genre']

class ActorFilter(django_filters.FilterSet):
    actor = django_filters.NumberFilter(field_name='actor__id')

    class Meta:
        model = Actor
        fields = ['actor']