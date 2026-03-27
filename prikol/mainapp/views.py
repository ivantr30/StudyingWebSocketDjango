from django.shortcuts import render
from . import models
from .forms import TrackForm
from mutagen.mp3 import MP3

# Create your views here.
def player(request):
    return render(request, 'player.html')
def host(request):
    playlists = models.Playlist.objects.all()
    if request.method == "POST":
        form = TrackForm(request.POST, request.FILES)
        if form.is_valid():
            track = form.save(commit=False)
            track.duration = MP3(form.cleaned_data['audio_file']).info.length
            track.save()
    else:
        form = TrackForm()
    return render(request, 'host.html', {"playlists" : playlists, "form" : form})