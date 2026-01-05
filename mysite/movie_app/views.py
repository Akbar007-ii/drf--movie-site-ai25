from rest_framework import viewsets,generics,permissions
from .models import (UserProfile,Director,Actor,Country,
                     Movie,MovieMoments,MovieLanguage,
                     Review,Genre,Favorite,FavoriteItem)
from .serializers import (UserProfileSerializers,DirectorListSerializers,DirectorDetailSerializers,
                          ActorListSerializers,ActorDetailSerializers,
                          MovieListSerializers,MovieDetailSerializers,MovieMomentsSerializers,MovieLanguageSerializers,
                          ReviewSerializers,GenreSerializers,CountrySerializers,
                          FavoriteSerializers,FavoriteItemSerializers)

from django_filters .rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .filter import MovieFilter,DirectorFilter,GenreFilter,ActorFilter
from .paginations import MoviePagination
from .permissions import CheckMovieStatus

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class DirectorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    filter_backends = [ SearchFilter ]

    filterset_class = DirectorFilter
    search_fields = ['director']

class DirectorListViewSet(generics.ListCreateAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ActorListViewSet(generics.ListCreateAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ActorDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    filter_backends = [SearchFilter]

    filterset_class = ActorFilter
    search_fields = ['actor']

class MovieListViewSet(generics.ListCreateAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_class = MovieFilter
    search_fields = ['movie_name']
    ordering_fields = ['movie_time', 'created_at']
    pagination_class = MoviePagination

class MovieDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly,CheckMovieStatus]



class MovieMomentsViewSet(viewsets.ModelViewSet):
    queryset = MovieMoments.objects.all()
    serializer_class = MovieMomentsSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class MovieLanguageViewSet(viewsets.ModelViewSet):
    queryset = MovieLanguage.objects.all()
    serializer_class = MovieLanguageSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewListViewSet(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticated]

class ReviewDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticated]

class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    filter_backends = [SearchFilter]

    filterset_class = GenreFilter
    search_fields = ['genre']

class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]