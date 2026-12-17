# Fungsi untuk mengecek apakah ada 3 simbol sejajar (menang)

def cek_menang(papan):
    # Daftar kombinasi indeks menang (3 baris, 3 kolom, 2 diagonal)
    pola_menang = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Horizontal
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Vertikal
        (0, 4, 8), (2, 4, 6)              # Diagonal
    ]

    simbol = ['X', 'O']

    # Perulangan untuk memeriksa setiap pola kemenangan
    for pola in pola_menang:
        idx1, idx2, idx3 = pola[0], pola[1], pola[2]

        # Percabangan untuk memastikan ketiga kotak berisi simbol yang sama
        if papan[idx1] == papan[idx2] == papan[idx3] and papan[idx1] in simbol:
            return True

    # Mengembalikan False jika tidak ada pola kemenangan yang terpenuhi
    return False

# Fungsi untuk menginisialisasi papan, giliran awal, dan status pemenang di session jika permainan belum dimulai
def papan_xox(request):
	if 'papan' not in request.session:
		request.session['papan'] = [""] * 9
		request.session['giliran'] = 'X'
		request.session['pemenang'] = None

# Fungsi untuk mereset papan, giliran, dan pemenang di session kembali ke kondisi awal
def reset_papan(request):
	request.session['papan'] = [""] * 9
	request.session['giliran'] = 'X'
	request.session['pemenang'] = None

# Fungsi untuk memproses langkah pemain pada indeks kotak yang diklik dan mengecek hasil permainan
def langkah(request, indeks):
	papan = request.session['papan']
	giliran = request.session['giliran']

	if "" == papan[indeks] and request.session.get('pemenang') == None:
		papan[indeks] = giliran
		request.session['papan'] = papan
	
		if cek_menang(papan) == True:
			request.session['pemenang'] = giliran

		elif "" not in papan:
			request.session['pemenang'] = 'Seri'

		else:
			if giliran == 'X':
				request.session['giliran'] = 'O'

			else:
				request.session['giliran'] = 'X'

