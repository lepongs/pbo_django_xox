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

#Menambahkan fungsi logika CPU
import random
def random_choice(papan):
    kosong = [i for i, isi in enumerate(papan) if isi == ""]

    if not kosong:
        return None

    # List untuk mendahulukan langkah menang untuk O(CPU), lalu cegah X(Pemain) menang.
    for simbol in ("O", "X"):
        for indeks in kosong:
            papan_coba = papan.copy()
            papan_coba[indeks] = simbol

            if cek_menang(papan_coba):
                return indeks

    return random.choice(kosong)

# Fungsi untuk menginisialisasi papan, giliran awal, dan status pemenang di session jika permainan belum dimulai
def papan_xox(request):
	if 'papan' not in request.session:
		request.session['papan'] = [""] * 9
		request.session['giliran'] = '(X)'
		request.session['pemenang'] = None

# Fungsi untuk mereset papan, giliran, dan pemenang di session kembali ke kondisi awal
def reset_papan(request):
	request.session['papan'] = [""] * 9
	request.session['giliran'] = '(X)'
	request.session['pemenang'] = None

# Fungsi untuk memproses langkah pemain pada indeks kotak yang diklik dan mengecek hasil permainan
def langkah(request, indeks):
    papan = request.session["papan"]

    if not 0 <= indeks < len(papan):
        return

    if papan[indeks] != "" or request.session.get("pemenang") is not None:
        return

    papan[indeks] = "X"

    if cek_menang(papan):
        request.session["pemenang"] = " Pemain"
    elif "" not in papan:
        request.session["pemenang"] = "Seri"
    else:
        indeks_cpu = random_choice(papan)

        if indeks_cpu is None:
            request.session["pemenang"] = "Seri"
        else:
            papan[indeks_cpu] = "O"

            if cek_menang(papan):
                request.session["pemenang"] = " Komputer"
            elif "" not in papan:
                request.session["pemenang"] = "Seri"
            else:
                request.session["giliran"] = " "

    request.session["papan"] = papan

