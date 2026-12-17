from django.shortcuts import render, redirect
from .cek_papan import papan_xox, reset_papan, langkah

# Create your views here.
def halaman_game(request):
    papan_xox(request)

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'restart':
            reset_papan(request)
            return redirect('index')

        if action == 'menu':
            reset_papan(request)
            request.session['mode'] = None
            return redirect('index')

        mode = request.POST.get('mode')
        if mode in ('easy', 'hard', 'players'):
            reset_papan(request)
            request.session['mode'] = mode
        else:
            indeks = request.POST.get('cell')
            if indeks is not None and indeks.isdecimal():
                langkah(request, int(indeks))

        return redirect('index')

    context = {
        'papan': request.session['papan'],
        'giliran': request.session['giliran'],
        'pemenang': request.session['pemenang'],
        'mode': request.session['mode'],
    }

    return render(request, 'game_xox/index.html', context)
