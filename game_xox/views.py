from django.shortcuts import render, redirect
from .cek_papan import papan_xox, reset_papan, langkah

# Create your views here.
def halaman_game(request):
    papan_xox(request)

    if request.method == 'POST':
        if request.POST.get('action') == 'restart':
            reset_papan(request)
            return redirect('index')

        indeks = request.POST.get('cell')
        if indeks is not None and indeks != '':
            langkah(request, int(indeks))

        return redirect('index')

    context = {
        'papan': request.session['papan'],
        'giliran': request.session['giliran'],
        'pemenang': request.session['pemenang'],
    }

    return render(request, 'game_xox/index.html', context)
