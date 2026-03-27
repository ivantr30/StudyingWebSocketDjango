from django.urls import path
from . import consumers

websocket_urlpatterns = [
    path('ws/stream/', consumers.WebsocketClient.as_asgi()),
]