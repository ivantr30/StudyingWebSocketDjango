from channels.generic.websocket import AsyncWebsocketConsumer
import json
from . import models
from asgiref.sync import sync_to_async

class WebsocketClient(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = "hui"
        await self.channel_layer.group_add(self.room_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        action = data.get("action")

        if action == "createPlaylist":
            playlist_title = data.get("title")
            result = await self.createPlaylist(playlist_title)
            await self.channel_layer.group_send(
                self.room_name,
                {
                    "type" : "broadcast",
                    "event" : result,
                    "title" : playlist_title,
                },
            )
    async def broadcast(self, event):
        await self.send(text_data=json.dumps(event))

    @sync_to_async    
    def createPlaylist(self, playlist_title: str):
        if models.Playlist.objects.filter(title=playlist_title):
            return "playListAlreadyExists"
        playlist = models.Playlist(title=playlist_title)
        playlist.save()
        return "playListCreated"