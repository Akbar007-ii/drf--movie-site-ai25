from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet,DirectorListViewSet,DirectorDetailViewSet,CountryViewSet,
                    ActorDetailViewSet,ActorListViewSet,
                    MovieDetailViewSet,MovieListViewSet,
                    MovieMomentsViewSet,MovieLanguageViewSet,ReviewListViewSet,ReviewDetailViewSet,
                    FavoriteViewSet,FavoriteItemViewSet,GenreViewSet)

router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user-profile')

router.register(r'country', CountryViewSet, basename='country')
router.register(r'movie_moments', MovieMomentsViewSet, basename='movie_moments')
router.register(r'movie_language', MovieLanguageViewSet, basename='movie_language')
router.register(r'favorite', FavoriteViewSet, basename='favorite')
router.register(r'favorite_item', FavoriteItemViewSet, basename='favorite_item')
router.register(r'genre', GenreViewSet, basename='genre')


urlpatterns = [
    path( '',include(router.urls)),
    path('movie/',MovieListViewSet.as_view(),name='movie_list'),
    path('movie/<int:pk>/',MovieDetailViewSet.as_view(), name='movie_detail'),

    path('director/', DirectorListViewSet.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailViewSet.as_view(), name='director_detail'),

    path('actor/',ActorListViewSet.as_view(),name='actor_list'),
    path('actor/<int:pk>/',ActorDetailViewSet.as_view(), name='actor_detail'),

    path('review/',ReviewListViewSet.as_view(),name='review_list'),
    path('review/<int:pk>/',ReviewDetailViewSet.as_view(), name='review_detail'),
]
    