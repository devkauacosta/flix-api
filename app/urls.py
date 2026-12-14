from django.contrib import admin
from django.urls import path
from genres.views import GenreCreateListView, GenreRetrieveUpdateDestroyView
from actors.views import ActorListCreateView, ActorRetrieveUpdateDestroyView
from movies.views import MovieListCreateView, MovieRetrieveUpdateDestroView


urlpatterns = [
    path('admin/', admin.site.urls),
    
    path(
        'flix-api/genres/', 
        GenreCreateListView.as_view(), 
        name='genre-create-list'
    ),
    path(
        'flix-api/genres/<int:pk>/', 
        GenreRetrieveUpdateDestroyView.as_view(), 
        name='genre-detail-view'
    ),
    
    path(
        'flix-api/actors/', 
        ActorListCreateView.as_view(), 
        name='actor-create-list'
    ),
    path(
        'flix-api/actors/<int:pk>/', 
        ActorRetrieveUpdateDestroyView.as_view(), 
        name='actor-detail-view'
    ),

    path(
        'flix-api/movies/',
        MovieListCreateView.as_view(),
        name='movies-create-list'
    ),
    path(
        'flix-api/movies/<int:pk>/',
        MovieRetrieveUpdateDestroView.as_view(),
        name='movie-detail-view'
    ),
]
