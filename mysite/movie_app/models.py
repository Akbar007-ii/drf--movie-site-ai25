from django.contrib.auth.models import AbstractUser
from django.db import models
from django.templatetags.i18n import language
from phonenumber_field.modelfields import PhoneNumberField
from multiselectfield import MultiSelectField


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG',default='+996')
    profile_picture = models.ImageField(upload_to='profile_picture/')
    USER_STATUS = (
    ('pro','pro'),
    ('simple','simple')
    )
    status = models.CharField(max_length=10,choices=USER_STATUS,default='simple')


class Director(models.Model):
    director_name = models.CharField(max_length=40)
    bio = models.TextField(null=True,blank=True)
    director_image = models.ImageField(upload_to='director_image/')

    def __str__(self):
        return self.director_name


class Actor(models.Model):
    actor_name = models.CharField(max_length=40)
    bio = models.TextField(null=True,blank=True)
    actor_image = models.ImageField(upload_to='actor_image')

    def __str__(self):
        return self.actor_name


class Genre(models.Model):
    genre = models.CharField(max_length=32)

    def __str__(self):
        return self.genre

class Country(models.Model):
    country = models.CharField(max_length=32)

    def __str__(self):
        return self.country




class Movie(models.Model):
    genre = models.ManyToManyField(Genre)
    director = models.ManyToManyField(Director)
    actor = models.ManyToManyField(Actor)
    language = models.CharField(max_length=50)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    movie_image = models.ImageField(upload_to='movie_image')
    movie_name = models.CharField(max_length=40)
    description = models.TextField(null=True,blank=True)
    movie_time = models.PositiveSmallIntegerField(default=0)
    MOVIE_STATUS = (
    ('pro','pro'),
    ('simple','simple')
    )
    status = models.CharField(max_length=10,choices=MOVIE_STATUS,default='simple')
    TYPE_CHOICES = (
    ('1080','1080'),
    ('720','720'),
    ('480','480'),
    ('360','360')
    )
    type_quality= MultiSelectField(max_length=10,choices=TYPE_CHOICES)
    movie_trailer = models.FileField(upload_to='movie_trailer/')
    created_at = models.DateField()
    release_date = models.DateField(auto_now_add=True)


    def __str__(self):
        return self.movie_name

    def get_avg_rating(self):
        reviews = self.review_movie.all()
        if reviews.exists():
            return sum([i.starts for i in reviews]) / reviews.count()

        return 0

    def get_count_rating(self):
        reviews =self.review_movie.all()
        if reviews.exists():
            return  reviews.count()
        return 0
class MovieLanguage(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name='languages')
    language = models.CharField(max_length=32)
    movie_video = models.FileField(upload_to='movie_videos/')


class MovieMoments(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE, related_name='moments')
    movie_moments =models.FileField(upload_to='movie_moments/')


class Review(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name='review_movie')
    comment = models.TextField(null=True,blank=True)
    starts = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,11)])

    def __str__(self):
        return f'{self.user} :{self.movie}'




class Favorite(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    like = models.BooleanField(default=True)







