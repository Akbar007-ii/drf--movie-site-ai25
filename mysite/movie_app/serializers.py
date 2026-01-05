from rest_framework import serializers
from .models import (UserProfile,Director,Actor,Country,
                     Movie,MovieMoments,MovieLanguage,
                     Review,Genre,Favorite,FavoriteItem)

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','username']

class DirectorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id','director_name']

class DirectorDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = '__all__'

class ActorListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id','actor_name']

class ActorDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'

class ReviewSimpleSerializers(serializers.ModelSerializer):
    user = UserProfileSerializers()
    class Meta:
        model = Review
        fields = ['id','user','comment','starts']

class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id','movie','user','comment','starts']

class CountrySerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class GenreSerializers(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class MovieLanguageSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id','language','movie_video']

class MovieMomentsSerializers(serializers.ModelSerializer):
    class Meta:
        model = MovieMoments
        fields = ['id','movie_moments']

class MovieListSerializers(serializers.ModelSerializer):
    country = CountrySerializers()
    genre = GenreSerializers(many=True)
    avg_rating = serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['id','movie_image','movie_name','avg_rating','country','created_at','genre']

    def get_avg_rating(self,obj):
        return obj.get_avg_rating()

class MovieDetailSerializers(serializers.ModelSerializer):
    country = CountrySerializers()
    genre = GenreSerializers(many=True)
    actor = ActorListSerializers(many=True)
    director = DirectorListSerializers(many=True)
    languages = MovieLanguageSerializers(many=True, read_only=True)
    moments = MovieMomentsSerializers(many=True, read_only=True)
    review_movie = ReviewSimpleSerializers(read_only=True, many=True)
    avg_rating = serializers.SerializerMethodField()
    count_rating = serializers.SerializerMethodField()


    class Meta:
        model = Movie
        fields = ['id','movie_image','movie_trailer','movie_name','avg_rating','count_rating',
                  'status','country','genre','director','actor','description',
                  'movie_time','type_quality',
                  'release_date','languages','moments','review_movie']




    def get_avg_rating(self,obj):
        return obj.get_avg_rating()

    def get_count_rating(self,obj):
        return obj.get_count_rating()










class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'