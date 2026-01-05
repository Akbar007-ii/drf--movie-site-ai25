from django.contrib import admin

from django.contrib import admin
from .models import (UserProfile,Movie,MovieMoments,Country,MovieLanguage,Director,Actor,Genre
                     ,Review,Favorite,FavoriteItem)



class MovieLanguageInline(admin.TabularInline):
    model = MovieLanguage
    extra = 1

class MovieMomentsInline(admin.TabularInline):
    model = MovieMoments
    extra = 1


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    inlines = [MovieMomentsInline, MovieLanguageInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(Country)
admin.site.register(Genre)
admin.site.register(Director)
admin.site.register(Actor)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)

