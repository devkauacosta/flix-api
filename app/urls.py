from django.contrib import admin
from django.urls import path
from genres.views import GenreCreateListView, GenreRetrieveUpdateDestroyView
from actors.views import ActorListCreateView, ActorRetrieveUpdateDestroyView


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
]
