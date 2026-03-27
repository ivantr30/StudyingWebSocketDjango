from django.urls import path
from . import views

urlpatterns = [
    path('', views.player,name='player'),
    path('host', views.host,name='host'),
]