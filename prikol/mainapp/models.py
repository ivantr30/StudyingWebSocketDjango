from django.db import models

# Create your models here.
class Track(models.Model):
    title = models.CharField(max_length=50)
    audio_file = models.FileField()
    duration = models.FloatField()
    def __str__(self):
        return shorten_title(self.title)

class Playlist(models.Model):
    title = models.CharField(max_length=50)
    tracks = models.ManyToManyField(Track, blank=True, null=True)
    def __str__(self):
        return shorten_title(self.title)
    
def shorten_title(title: str):
    title_length = len(title)
    dort_count = title_length - 20
    if dort_count > 0:
        return title[:20 + ("." * dort_count)]
    else:
        return title