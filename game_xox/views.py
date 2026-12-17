from django.shortcuts import render

# Create your views here.
def halaman_game(request):
    return render(request, 'game_xox/index.html')
