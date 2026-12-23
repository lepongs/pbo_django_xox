# Game XOX (Tic-Tac-Toe) - Django

Proyek aplikasi web permainan **Tic-Tac-Toe (XOX)** berbasis **Django** yang dikembangkan oleh **Kelompok 3** untuk tugas Pemrograman Berorientasi Objek (PBO).

---

## 📌 Deskripsi Proyek

Proyek ini merupakan implementasi permainan interaktif Tic-Tac-Toe (XOX) menggunakan framework **Django** (Python) di sisi backend serta **HTML** dan **CSS** di sisi frontend. Proyek ini juga mencakup pengembangan logika otomatisasi lawan bertanding menggunakan fitur CPU (AI opponent).

---

## 🛠️ Komposisi & Teknologi Utama

- **Python (74.8%)** — Backend & Framework Django (`game_xox`, `project_pbo`, `manage.py`)
- **CSS (13.0%)** — Desain & styling antarmuka permainan (`xox.css`)
- **HTML (12.2%)** — Struktur halaman antarmuka (`index.html`)
- **SQLite3** — Basis data bawaan Django (`db.sqlite3`)

---

## 📂 Struktur Proyek

```text
pbo_django_xox/
├── game_xox/          # Aplikasi Django utama (views, templates, logika game)
├── project_pbo/       # Konfigurasi utama Django (settings.py, urls.py, wsgi.py)
├── index.html         # Template antarmuka permainan XOX
├── xox.css            # Styling visual permainan
├── manage.py          # Skrip bawaan Django untuk mengelola server & migrasi
├── db.sqlite3         # Database SQLite default
└── README.md          # Dokumentasi proyek
```

---

## 🌿 Fitur & Branch Utama

- **Main Branch**: Fondasi dasar aplikasi permainan XOX berbasis Django.
- **Branch CPU (`Penambahan-logika-CPU-yang-melawan-pemain-secara-otomatis`)**: Menambahkan logika CPU/komputer yang melawan pemain secara otomatis.

---

## 🚀 Cara Menjalankan Proyek di Lokal

### 1. Clone Repositori
```bash
git clone lepongs/pbo_django_xox
cd pbo_django_xox
```

### 2. (Opsional) Checkout ke Branch CPU
Jika Anda ingin mencoba fitur permainan melawan CPU secara otomatis:
```bash
git checkout Penambahan-logika-CPU-yang-melawan-pemain-secara-otomatis
```

### 3. Instalasi Dependency
Pastikan Python dan Django sudah terinstal pada lingkungan Anda:
```bash
pip install django
```

### 4. Jalankan Migrasi Database
Jalankan migrasi untuk menyiapkan skema database lokal:
```bash
python manage.py migrate
```

### 5. Jalankan Server Pengembang
```bash
python manage.py runserver
```
*(Catatan: Jika perintah `python` tidak dikenali, gunakan `py manage.py runserver` atau `python3 manage.py runserver`)*

### 6. Buka di Browser
Akses aplikasi melalui alamat lokal `127.0.0.1:8000`.

---

## 👥 Anggota Kelompok 3 (Kontributor)

| No | Nama Kontributor | Username GitHub |
|---|---|---|
| 1 | **Muhammad Maulidhan Pahlevi** | @lepongs |
| 2 | **Tri Purnama** | @purnamasaritri71-art |
| 3 | **Rezky Aulia Azzahra** | @rzkyauliaaz |
| 4 | **Rizki Ramadani** | @lovedanibjm-ops |
| 5 | **Syifa Nur'aini** | @syifanurainiofc |

AI yang digunakan:
1. gemini
2. copilot
3. notebooklm 
---

*Dikembangkan untuk mata kuliah Pemrograman Berorientasi Objek (PBO).*
