# Website Profil Mahasiswa — Versi Flask

**Tugas Individu 6 — Pengembangan Situs Web (PSBW)**
Pertemuan 11: Integrasi HTML & CSS dengan Flask
**Tugas Individu 7 — Pengembangan Situs Web (PSBW)**
Pertemuan 12: Forms di Flask (Flask-WTF, CSRF, PRG, Flash)
**Tugas Individu 8 — Pengembangan Situs Web (PSBW)**
Pertemuan 13: Autentikasi, Otorisasi & Deployment (Session, RBAC, JWT, Environment Variable, Gunicorn, Render)
Lanjutan Tugas Individu 1–2 (Bootstrap + JavaScript DOM + jQuery)

| Identitas | |
|---|---|
| Nama | **Dafi Deo Ananda Nurrokhim** |
| NBI | **1482500040** |
| Program Studi | S1 Sistem dan Teknologi Informasi |
| Fakultas | Fakultas Teknologi Elektro dan Informatika Cerdas (FTEIC) |
| Kampus | Universitas 17 Agustus 1945 Surabaya |

---

## 1. Penjelasan Singkat Project

Pada Tugas Individu 1–2, website profil mahasiswa dibuat sebagai **satu file HTML statis**
(`Profile_Data_Diri.html`) dengan CSS Bootstrap, JavaScript DOM, dan jQuery. Pada tugas ini,
website yang sama **dipindahkan ke dalam aplikasi Flask** sehingga berubah dari kumpulan
file statis menjadi **aplikasi web dinamis** yang dijalankan oleh server Python:

1. Semua HTML dipindahkan ke folder `templates/` dan dipecah menjadi beberapa template
   yang saling mewarisi (**template inheritance** dengan `base.html`).
2. CSS, JavaScript, dan gambar dipindahkan ke folder `static/` dan dipanggil dengan
   **`url_for()`**, bukan path manual.
3. Data profil dan data matakuliah sekarang disimpan dalam **list/dict Python** di `app.py`
   dan dikirim ke template melalui `render_template()`.
4. Ditambahkan **halaman dashboard admin** (sidebar + 4 stat card + tabel data) yang datanya
   langsung dihitung dari list Python menggunakan loop Jinja2.
5. Seluruh fitur interaktif dari Tugas Individu 2 (pencarian, filter, hapus dengan jQuery,
   form tambah + validasi, mode gelap) **tetap berjalan**.
6. **(Tugas Individu 7)** Ditambahkan **form dan submit data dengan Flask-WTF**: halaman
   `/kontak` untuk pengunjung (form kontak publik) dan form **tambah matakuliah** di
   dashboard admin — lengkap dengan **token CSRF**, **5 jenis validator**, **pola PRG**
   (Post/Redirect/Get), **flash message**, dan **styling Bootstrap**.
7. **(Tugas Individu 8)** Ditambahkan **autentikasi, otorisasi, dan persiapan deployment**:
   login/logout berbasis **session** dengan password ter-hash (`werkzeug`, scrypt + salt),
   **RBAC** dua peran (admin & mahasiswa) dengan decorator `login_required` dan
   `role_required`, **4 endpoint API** dengan token **JWT** (Flask-JWT-Extended), seluruh
   konfigurasi rahasia dibaca dari **environment variable** (`.env` + `.env.example`), serta
   file pendukung deploy ke cloud (**`render.yaml`**, `gunicorn` di `requirements.txt`).

Sesuai materi Pertemuan 11, integrasi dilakukan mengikuti **5 langkah pemindahan website
ke Flask**: pindahkan HTML ke `templates/` → pindahkan aset ke `static/` → buat `base.html`
→ ganti semua path menjadi `url_for` → buat route + `render_template` untuk setiap halaman.

---

## 2. Apa yang Berubah dari Tugas Individu 1–2?

| Aspek | Tugas Individu 1–2 (HTML statis) | Versi Flask (project ini) |
|---|---|---|
| File HTML | 1 file: `Profile_Data_Diri.html` | Pecahan template di `templates/` (`base.html` + halaman publik + login + dashboard admin) |
| CSS & JS | `href="style.css"` (path manual) | `url_for('static', filename='css/style.css')` |
| Gambar | path manual `img/foto.jpg` | `url_for('static', filename='img/...')` |
| Data profil | ditulis langsung (hardcode) di HTML | disimpan di dict `profil` (Python), dikirim via `render_template` |
| Link antar halaman | tidak ada (satu halaman) | `url_for('nilai')`, `url_for('ipk')`, dst. (nama endpoint, bukan nama file) |
| Navbar | satu halaman, menu aktif tidak perlu | menu aktif otomatis via `request.endpoint` + **menu sesuai peran** (Tugas 8) |
| Dashboard admin | tidak ada | ada: sidebar + stat card + tabel data list Python, **khusus peran admin** (Tugas 8) |
| Form & submit data | modal kontak + validasi jQuery (client-side saja) | halaman `/kontak` + form admin dengan **Flask-WTF** (server-side, CSRF, PRG) — Tugas 7 |
| Notifikasi hasil aksi | pesan sukses jQuery (hanya halaman nilai) | `flash()` + alert Bootstrap di semua halaman — Tugas 7 |
| Login & peran | tidak ada | **session + password hash + RBAC** (admin/mahasiswa) — Tugas 8 |
| API | tidak ada | **4 endpoint REST** dilindungi token **JWT** — Tugas 8 |
| Konfigurasi rahasia | tidak ada | **environment variable** (`.env`, `.env.example`, `config.py`) — Tugas 8 |
| Cara menjalankan | buka file HTML langsung di browser | `python app.py` lalu buka `http://127.0.0.1:5000` |

Yang **tidak berubah**: tampilan, komponen Bootstrap, dan seluruh fitur JavaScript/jQuery
dari Tugas Individu 2 (lihat Bagian 13).

---

## 3. Struktur Folder Project

Struktur mengikuti pola standar Flask pada materi (folder `static/` dan `templates/`):

```text
flask-profil-mahasiswa/
│
├── app.py                      # Data (list Python), fungsi hitung, PENGGUNA (password hash),
│                               # decorator login_required/role_required, route halaman,
│                               # API JWT, error handler 403/404
├── config.py                   # Tugas 8: kelas Config — SECRET_KEY, JWT_SECRET_KEY, cookie aman
│                               # SELURUHNYA dibaca dari environment variable
├── forms.py                    # Tugas 7: KontakForm, MatakuliahForm; Tugas 8: LoginForm
├── requirements.txt            # Flask, Flask-WTF, email-validator, Flask-JWT-Extended,
│                               # python-dotenv, gunicorn (untuk production WSGI)
├── render.yaml                 # Tugas 8: blueprint deploy ke Render (build & start command,
│                               # env var rahasia otomatis digenerate)
├── .env                        # Tugas 8: nilai rahasia LOKAL — TIDAK di-push (ada di .gitignore)
├── .env.example                # Tugas 8: contoh env var tanpa nilai asli — file ini yang di-commit
├── .gitignore                  # Mencegah .env, venv/, __pycache__/ ikut ter-commit
├── README.md                   # File penjelasan ini
│
├── static/                     # File yang TIDAK diproses Python (CSS, JS, gambar)
│   ├── css/
│   │   └── style.css           # CSS website + mode gelap + sidebar admin + halaman login & error
│   ├── js/
│   │   └── script.js           # DOM, event, validasi, jQuery (dipakai semua halaman)
│   └── img/
│       └── IMG_20260728_090150.jpg   # Foto profil (taruh di sini)
│
└── templates/                  # Semua file HTML (dirender oleh Jinja2)
    ├── base.html               # Template INDUK: <head>, navbar, flash message, footer, modal kontak, script
    ├── index.html              # Beranda  — Tugas 8: hanya untuk yang sudah login
    ├── nilai.html              # Nilai   — Tugas 8: hanya untuk yang sudah login
    ├── ipk.html                # IPK     — Tugas 8: hanya untuk yang sudah login
    ├── kontak.html             # Tugas 7 : form kontak publik (TETAP TERBUKA untuk tamu)
    ├── login.html              # Tugas 8 : form login berbasis session (LoginForm, CSRF)
    ├── errors/
    │   ├── 403.html            # Tugas 8 : Forbidden — peran tidak sesuai (role_required)
    │   └── 404.html            # Tugas 8 : halaman tidak ditemukan
    ├── partials/
    │   └── navbar.html         # Navbar (partial) — Tugas 8: menu berbeda per peran
    └── admin/
        ├── base_admin.html     # Layout dashboard: sidebar + topbar badge sesi login (Tugas 8)
        └── dashboard.html      # Stat card + tabel + form tambah (Tugas 7)
                                # + Daftar Pengguna Sistem RBAC (Tugas 8)
```

> Flask **otomatis** membuat route `/static/<path:filename>` untuk semua file di folder
> `static/`, sehingga CSS bisa diakses di `http://127.0.0.1:5000/static/css/style.css`.

---

## 4. Konsep Flask yang Dipakai (Penjelasan per Konsep)

### 4.1 Folder `static/` dan `url_for()`

File yang tidak diproses oleh Python (CSS, JavaScript, gambar, font) wajib berada di folder
`static/` dan dipanggil dengan `url_for('static', filename=...)`. Ini dipakai di `base.html`:

```html
<link href="{{ url_for('static', filename='css/style.css') }}" rel="stylesheet">
<script src="{{ url_for('static', filename='js/script.js') }}"></script>
<img src="{{ url_for('static', filename='img/IMG_20260728_090150.jpg') }}" alt="Foto Profil">
```

Mengapa tidak memakai path manual seperti `href="css/style.css"` (cara Tugas Individu 1–2)?

| Path manual | `url_for` |
|---|---|
| Path relatif berubah tergantung URL halaman yang sedang dibuka | Selalu menghasilkan path absolut `/static/...` yang benar |
| Rusak jika struktur folder berubah | Mengikuti struktur folder otomatis |
| Link halaman ditulis `nilai.html` | Link halaman ditulis nama endpoint: `url_for('nilai')` |

### 4.2 Route dan `render_template()`

Route adalah alamat URL yang ditangani sebuah fungsi Python (dekorator `@app.route`).
Fungsi tersebut mengembalikan template HTML lewat `render_template()`, sekaligus
**mengirim data Python ke template** sebagai parameter kata kunci:

```python
@app.route("/admin")
def admin_dashboard():
    return render_template(
        "admin/dashboard.html",
        profil=profil,                 # dict Python  -> variabel 'profil' di template
        statistik=hitung_statistik(),  # list of dict -> variabel 'statistik'
        matakuliah=data_matakuliah,    # list of dict -> variabel 'matakuliah'
        pengguna=PENGGUNA,             # Tugas 8: dict pengguna + role untuk kartu RBAC
    )
```

### 4.3 Template Inheritance (`base.html`, `{% extends %}`, `{% block %}`)

Bagian yang berulang di semua halaman (head, navbar, footer, modal kontak, pemanggilan
script) cukup ditulis **satu kali** di `base.html`. Template anak mewarisinya dengan
`{% extends %}` dan hanya mengisi "lubang" yang disediakan `{% block %}`:

```html
<!-- base.html : menyediakan lubang -->
<title>{% block title %}Profil Mahasiswa{% endblock %} — Dafi Deo Ananda Nurrokhim</title>
...
{% block content %}{% endblock %}
```

```html
<!-- index.html : mengisi lubang -->
{% extends "base.html" %}
{% block title %}Beranda{% endblock %}
{% block content %}
  ...isi khusus halaman beranda...
{% endblock %}
```

Hasilnya: mengganti navbar/footer cukup di satu tempat, dan seluruh halaman (termasuk
halaman login dan error baru Tugas 8) otomatis ikut berubah.

### 4.4 Partial Navbar + Menu Aktif Dinamis (`request.endpoint`)

Navbar disimpan terpisah di `templates/partials/navbar.html` lalu dimasukkan ke
`base.html` dengan `{% include "partials/navbar.html" %}`. Menu yang sedang dibuka otomatis
diberi class `active` karena **`request.endpoint` berisi nama fungsi route yang sedang
diakses**. Sejak Tugas Individu 8, isi menu juga **menyesuaikan peran** yang tersimpan di
session:

```html
{% if session.get('username') %}
  {# sudah login: sapaan + menu sesuai peran #}
  <span class="nav-link salam-user">{{ session.get('nama') }}</span>
  {% if session.get('role') == 'admin' %}
    <a class="nav-link {{ 'active' if request.endpoint == 'admin_dashboard' }}"
       href="{{ url_for('admin_dashboard') }}">Dashboard Admin</a>
  {% else %}
    <a class="nav-link {{ 'active' if request.endpoint == 'index' }}"
       href="{{ url_for('index') }}">Beranda</a>
  {% endif %}
  <a class="btn btn-outline-info btn-sm" href="{{ url_for('logout') }}">Logout</a>
{% else %}
  {# tamu: hanya halaman publik + tombol Login #}
  <a class="btn btn-info btn-sm text-white" href="{{ url_for('login') }}">Login</a>
{% endif %}
```

> Ingat aturan materi Pertemuan 13: menyembunyikan menu hanyalah **kenyamanan tampilan**.
> Pengecekan hak akses yang sesungguhnya tetap dilakukan **di server** oleh decorator
> `login_required` dan `role_required` (Bagian 8.5).

### 4.5 Nested Inheritance (Dashboard Admin)

Template boleh mewarisi template yang juga mewarisi template lain. Dashboard admin
menggunakan pola dari materi:

```text
base.html  →  admin/base_admin.html  →  admin/dashboard.html
```

- `base_admin.html` mewarisi `base.html`, lalu mengisi `content` dengan **layout dua kolom
  Bootstrap grid**: sidebar kiri (`col-md-3 col-lg-2 d-none d-md-block`) dan area konten kanan
  yang berisi `{% block judul %}` (topbar) serta `{% block admin_content %}`.
- `dashboard.html` mewarisi `base_admin.html` dan hanya mengisi kedua block tersebut.
- **Tugas 8**: badge topbar kini menampilkan pengguna yang sedang login dari
  `{{ session.get('nama') }} — {{ session.get('role') }}`, dan sidebar mendapat menu Logout.

Sidebar memakai `d-none d-md-block` sehingga **otomatis tersembunyi di layar HP**
(bagian dari uji responsif).

### 4.6 Data Python ke Template (Sintaks Jinja2 yang Dipakai)

| Sintaks | Kegunaan | Contoh di project |
|---|---|---|
| `{{ variabel }}` | Menampilkan nilai | `{{ profil.nama }}`, `{{ session.get('role') }}` |
| `{% for x in list %}` | Perulangan | `{% for mk in matakuliah %}`, `{% for username, u in pengguna.items() %}` |
| `{{ loop.index }}` | Nomor urut loop | Kolom "No" pada tabel dashboard |
| `{% if %} ... {% else %} ... {% endif %}` | Percabangan | Menu per peran di navbar, badge role |
| Ekspresi kondisional inline | Nilai bergantung syarat | `{{ "Predikat Tertinggi" if mk.bobot == 4.0 else ... }}` |
| Filter `|lower` | Mengubah ke huruf kecil | `bg-nilai-{{ mk.nilai|lower }}` |
| `"{:.2f}".format()` | Format 2 angka desimal | `{{ "{:.2f}".format(mk.bobot) }}` |
| `{# komentar #}` | Komentar Jinja2 | Penjelasan di navbar, login, dashboard |
| Slicing di template | Potong string | `{{ u.password[:24] }}…` untuk menampilkan awal hash password |

### 4.7 Urutan CSS: Bootstrap Dulu, CSS Sendiri Sesudahnya

Di `<head>` `base.html`, Bootstrap CDN dipanggil **lebih dulu**, kemudian CSS milik
project sendiri. Jika urutannya terbalik, style custom akan **tertimpa Bootstrap**
(sesuai peringatan materi). Warna tema dipusatkan dengan **CSS variable** di `:root`:

```css
:root {
  --warna-utama: #0d6efd;   /* tombol, heading */
  --warna-gelap: #1a1a2e;   /* navbar, footer, sidebar */
  --warna-aksen: #00b4d8;   /* hover, angka IPK, sapaan user */
}
```

---

## 5. Rangkuman Materi Pertemuan 12 — Forms di Flask

Bagian ini merangkum isi PPT *Pertemuan 12 — Forms di Flask* (Abdullah Faqih Septiyanto, S.Kom., M.Kom):
cara menerima data dari pengguna, memvalidasinya, dan menjawabnya dengan aman.

### 5.1 Anatomi Form HTML — Jembatan Browser ke Server

Form adalah cara utama pengguna mengirim data ke server. Empat atribut kuncinya:

| Atribut | Peran | Contoh |
|---|---|---|
| `action` | URL tujuan pengiriman data | `action="{{ url_for('kontak') }}"` |
| `method` | cara pengiriman: `GET` atau `POST` | `method="POST"` |
| `name` | **kunci** data yang dibaca Flask — **wajib ada** | `<input name="nama">` |
| `type` | jenis input | `text`, `email`, `password`, `number`, … |

> Poin penting materi: **tanpa atribut `name`, nilai input tidak ikut terkirim** ke server.

### 5.2 GET vs POST

| Aspek | GET | POST |
|---|---|---|
| Lokasi data | query string di URL (`/cari?q=kopi&hal=2`) | body request (tidak tampil di URL) |
| Terlihat / bisa di-bookmark | ya | tidak |
| Ukuran data | terbatas | bisa besar + file |
| Dibaca di Flask | `request.args` | `request.form` |
| Cocok untuk | pencarian, filter, pagination | login, pendaftaran, tambah/ubah data |

> Catatan materi: POST **tidak** berarti terenkripsi — data tetap terbaca bila tidak memakai
> HTTPS. Gunakan HTTPS saat deployment (dipraktikkan pada Tugas Individu 8 — Bagian 16).

### 5.3 Objek `request`

Semua data yang dikirim browser dibaca lewat objek `request` dari Flask:

```python
from flask import request

nama = request.form["nama"]          # KeyError -> 400 jika tidak ada
nama = request.form.get("nama", "")  # aman: nilai default jika kosong
hobi = request.form.getlist("hobi")  # checkbox dengan banyak nilai
```

### 5.4 Satu Route, Dua Tugas (GET & POST)

Satu route menangani dua hal: **GET menampilkan form, POST memproses data**:

```python
@app.route("/kontak", methods=["GET", "POST"])
def kontak():
    if request.method == "POST":
        # baca request.form -> proses -> tampilkan hasil
        return render_template("terima_kasih.html", nama=nama)
    return render_template("kontak.html")
```

### 5.5 Pola Post/Redirect/Get (PRG)

Jika halaman hasil POST di-refresh, browser mengirim ulang data (pesanan bisa tercatat dua
kali). Pola PRG memecah alurnya:

```text
POST /kontak  →  form disubmit  →  proses data  →  redirect() 302  →  GET /kontak (aman di-refresh)
```

```python
if request.method == "POST":
    simpan_pesan(request.form)
    flash("Pesan berhasil dikirim!", "success")
    return redirect(url_for("kontak"))   # PRG
```

### 5.6 Flash Message

Pesan disimpan sementara di session dan **tampil sekali** di request berikutnya. Memerlukan
`SECRET_KEY` — sejak Tugas Individu 8 kunci tersebut dibaca dari **environment variable**
lewat `config.py` (Bagian 8.2), bukan ditulis langsung di kode:

```python
flash("Data berhasil disimpan", "success")
flash("Email sudah terdaftar", "danger")
```

Menampilkan semua pesan flash (kategori -> warna alert Bootstrap):

```html
{% with pesan = get_flashed_messages(with_categories=true) %}
  {% for kategori, isi in pesan %}
    <div class="alert alert-{{ kategori }}">{{ isi }}</div>
  {% endfor %}
{% endwith %}
```

### 5.7 Validasi Client-side vs Server-side

Aturan materi: **validasi client-side untuk kenyamanan, validasi server-side untuk keamanan —
gunakan keduanya**.

- **Client-side** (HTML5 / JavaScript): atribut `required`, `minlength`, `type="email"`,
  `pattern` — umpan balik cepat, tetapi **mudah dilewati** lewat DevTools, Postman, atau curl.
- **Server-side** (Flask): **wajib ada**, satu-satunya yang tidak bisa dilewati — menjaga
  keamanan dan integritas data, mencegah data rusak, SQL injection, dan XSS.

Teknik validasi manual: `strip()` (hapus spasi), `isdigit()` (cek angka), `re.match()` (pola teks).
Pola error dict: `errors` kosong → data valid; `errors` terisi → tampilkan ulang form + pesan.

### 5.8 Menampilkan Error & Mempertahankan Input

Saat validasi gagal: pesan tampil **di bawah field** (class Bootstrap `is-invalid` +
`invalid-feedback`) dan nilai yang sudah diketik diisi kembali agar pengguna tidak mengulang
dari awal:

```html
<input name="nama"
       class="form-control {{ 'is-invalid' if errors.nama }}"
       value="{{ request.form.get('nama', '') }}">
{% if errors.nama %}
  <div class="invalid-feedback">{{ errors.nama }}</div>
{% endif %}
```

### 5.9 Flask-WTF: Form Class, Validator, dan Proteksi CSRF

Flask-WTF mengintegrasikan library WTForms dengan Flask: form didefinisikan sebagai
**class Python**, validator siap pakai, proteksi CSRF otomatis, dan route menjadi lebih
ringkas. Instalasi (paket `email-validator` dibutuhkan agar validator `Email()` berfungsi):

```bash
pip install flask-wtf email-validator
pip freeze > requirements.txt
```

Form disimpan di file terpisah (`forms.py`) agar `app.py` tetap rapi. Tugas Individu 8
menambahkan `LoginForm` ke file yang sama:

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[
        DataRequired(message="Username wajib diisi"),
        Length(min=3, max=20, message="Username harus 3-20 karakter"),
    ])
    password = PasswordField("Password", validators=[
        DataRequired(message="Password wajib diisi"),
    ])
    submit = SubmitField("Masuk")
```

Di route, `validate_on_submit()` bernilai `True` **hanya jika request adalah POST dan semua
validator lolos, termasuk pengecekan token CSRF**. Di template: `form.hidden_tag()` menyisipkan
token CSRF, field dirender dengan class Bootstrap, dan pesan error di-loop dari `form.field.errors`.

### 5.10 CSRF: Cross-Site Request Forgery

CSRF adalah serangan yang **memanfaatkan sesi login korban** untuk mengirim request tanpa
sepengetahuannya. Solusinya **token acak di setiap form**:

- Flask-WTF menyisipkan token melalui `form.hidden_tag()` atau `{{ form.csrf_token }}`.
- Server memeriksa token saat POST — situs lain tidak mengetahui token tersebut sehingga
  request palsu **ditolak (400 Bad Request)**.
- Untuk form HTML biasa tanpa FlaskForm, aktifkan `CSRFProtect(app)` dan tambahkan
  `<input type="hidden" name="csrf_token" value="{{ csrf_token() }}">`.
- **Tugas 8**: API berbasis token Bearer (`/api/login`) diberi `@csrf.exempt` karena tidak
  memakai cookie session — token dikirim eksplisit di header, sehingga serangan CSRF tidak
  relevan di sana (materi: CSRF menyalahgunakan *cookie* yang terkirim otomatis).

### 5.11 Upload File dengan Form

Form upload wajib memiliki `enctype="multipart/form-data"`. Keamanannya: batasi ekstensi yang
diizinkan, bersihkan nama file dengan `secure_filename()`, dan batasi ukuran dengan
`MAX_CONTENT_LENGTH` (materi Pertemuan 12; belum dipakai pada project ini).

---

## 6. Implementasi Tugas Individu 7 pada Project Ini

### 6.1 Dua Form Sesuai Soal (Requirement 1)

| Form | Lokasi | Untuk siapa | Field |
|---|---|---|---|
| **KontakForm** | halaman `/kontak` (menu navbar "Kontak") | **publik** — pengunjung mengirim pesan | nama, email, pesan |
| **MatakuliahForm** | dashboard `/admin` (kartu "Tambah Matakuliah") | **admin** — menambah data | kode, nama, sks, nilai (select) |

### 6.2 Validator (Requirement 2 — 5 jenis berbeda, melebihi minimal 4)

Jenis validator yang dipakai: **DataRequired, Length, Email, Regexp, NumberRange**
(plus `DataRequired` + `Length` pada `LoginForm` Tugas 8):

| Field | Validator | Aturan |
|---|---|---|
| Kontak: nama | `DataRequired` + `Length(3, 50)` | wajib, 3–50 karakter |
| Kontak: email | `DataRequired` + `Email` | wajib, format email valid |
| Kontak: pesan | `DataRequired` + `Length(10, 500)` | wajib, 10–500 karakter |
| Admin: kode | `DataRequired` + `Length(5, 8)` + `Regexp` | wajib, 5–8 karakter, pola huruf+angka (contoh `SIF107`) |
| Admin: nama | `DataRequired` + `Length(3, 60)` | wajib, 3–60 karakter |
| Admin: sks | `DataRequired` + `NumberRange(1, 6)` | wajib, angka 1–6 |
| Admin: nilai | `DataRequired` (SelectField) | pilihan A/AB/B/BC/C/D/E |

### 6.3 CSRF Aktif di Semua Form (Requirement 3)

Proteksinya **dua lapis**: (1) setiap FlaskForm menyisipkan token lewat `form.hidden_tag()`;
(2) `CSRFProtect(app)` menolak **semua** request POST tanpa token valid dengan **400 Bad
Request** — dibuktikan uji otomatis (Bagian 6.8 dan 8.10). Sejak Tugas 8, `SECRET_KEY` tidak
lagi memakai fallback nilai dev: kunci dibaca dari environment variable lewat `config.py`.

### 6.4 Error di Bawah Field + Input Tetap Terisi (Requirement 4)

Template menambahkan class `is-invalid` pada field yang bermasalah dan menampilkan pesan di
`<div class="invalid-feedback">` tepat di bawahnya. WTForms otomatis mengisi ulang nilai yang
dikirim, sehingga **input yang benar tetap terisi** — bukti: screenshot `kontak-error.png`
(nama "B" dan pesan "pendek" tetap tampil di field ketika validasi gagal).

> Jebakan yang ditemui: `{{ }}` **tidak boleh disarangkan di dalam string argumen Jinja**.
> Menulis `class="form-control{{ ' is-invalid' if ... }}"` membuat teks Jinja dirender apa
> adanya. Solusinya konkatenasi: `class="form-control" + (" is-invalid" if form.nama.errors else "")`.

### 6.5 Pola PRG + Flash Message (Requirement 5)

Kedua route memakai pola yang sama:

```text
POST (valid)  →  flash("... berhasil ...")  →  redirect() 302  →  GET  →  alert hijau tampil sekali
POST (gagal)  →  form tampil ulang + error di bawah field + input tetap terisi (tanpa redirect)
```

Blok flash dirender di `base.html` sehingga muncul di semua halaman; kategori flash menentukan
warna alert (`success` hijau, `danger` merah, dst.). Untuk form admin, matakuliah baru
ditambahkan ke list `data_matakuliah` dengan bobot dari mapping `BOBOT_NILAI`, sehingga
**stat card dan tabel terhitung ulang otomatis** (contoh uji: 7 → 8 matakuliah, 20 → 23 SKS,
IP 3.55 → 3.54).

### 6.6 Bootstrap Form Styling (Requirement 6)

Semua input memakai `form-control`, select memakai `form-select`, label `form-label`, error
`is-invalid` + `invalid-feedback`, tombol `btn-primary` / `btn-success`, dibungkus `card` —
tampilan form konsisten dengan tema website dan tetap responsif di layar HP.

### 6.7 Perbandingan Form Tugas 2 (jQuery) vs Form Tugas 7 (Flask-WTF)

| Aspek | Form Tugas 2 (halaman `/nilai`) | Form Tugas 7 (`/kontak` & `/admin`) |
|---|---|---|
| Validasi | JavaScript client-side | Flask-WTF **server-side** |
| Keamanan | tanpa token (dapat dilewati) | **token CSRF + validator server** |
| Penyimpanan data | array JavaScript (hilang saat refresh) | list Python di `app.py` (milik server) |
| Setelah submit | tetap di halaman (`preventDefault`) | **redirect PRG + flash** |
| Pesan error | class ditambahkan JavaScript | ditentukan validator, dirender Jinja2 |

### 6.8 Hasil Uji Otomatis (34 cek, lolos semua)

Uji menggunakan Flask test client membuktikan: GET semua halaman berstatus 200; POST tanpa
token CSRF → **400**; POST isian salah → form tampil ulang dengan error di bawah field dan
input tetap terisi; POST valid → **302 redirect** lalu flash tampil **sekali**; matakuliah
baru (SIF107) masuk tabel dan stat card terhitung ulang; panjang/kode/SKS di luar batas
ditolak pesan validator yang sesuai.

---

## 7. Rangkuman Materi Pertemuan 13 — Autentikasi, Otorisasi & Deployment

Bagian ini merangkum isi PPT *Pertemuan 13 — Autentikasi, Otorisasi & Deployment*
(Abdullah Faqih Septiyanto, S.Kom., M.Kom): siapa penggunanya, apa yang boleh ia lakukan,
dan bagaimana aplikasi berpindah dari `localhost` ke internet dengan aman.

### 7.1 Autentikasi vs Otorisasi

Dua istilah yang sering tertukar, padahal berbeda urutan dan berbeda jawabannya:

| Aspek | Autentikasi (Authentication) | Otorisasi (Authorization) |
|---|---|---|
| Pertanyaan | *"Apakah Anda benar Andi?"* | *"Apakah Andi boleh membuka dashboard admin?"* |
| Tugas | Memastikan **siapa** pengguna tersebut | Menentukan **apa yang boleh** dilakukan |
| Contoh | login username & password, token, OTP | peran admin / staf / pelanggan |
| Gagal | **401 Unauthorized** | **403 Forbidden** |
| Urutan | **Selalu dilakukan terlebih dahulu** | Setelah autentikasi lolos |

Analogi materi: **kartu identitas di pintu masuk gedung = autentikasi**, sedangkan **hak akses
kartu ke ruang server = otorisasi**. Login dengan username/password adalah autentikasi;
keputusan bahwa hanya admin yang boleh membuka `/admin` adalah otorisasi.

### 7.2 Menyimpan Password dengan Aman (Hashing)

Aturan pertama materi: **password tidak boleh disimpan dalam bentuk asli (plaintext)**.
Solusinya **hashing** — mengubah password menjadi string acak **satu arah** (tidak dapat
dikembalikan), dan setiap hash diberi **salt acak** sehingga dua password yang sama pun
menghasilkan hash berbeda. Werkzeug (bawaan Flask) menyediakan fungsinya:

```python
from werkzeug.security import generate_password_hash, check_password_hash

h = generate_password_hash("rahasia123")
# scrypt:32768:8:1$Qm3v...$9f2c1e...   (format: algoritma:parameter$salt$hash)
check_password_hash(h, "rahasia123")  # True
check_password_hash(h, "salah")       # False
```

> Jangan gunakan MD5/SHA1 biasa untuk password — keduanya cepat dan sudah tidak aman.
> Werkzeug memakai scrypt/pbkdf2 yang dirancang lambat untuk menghambat brute force.
> Alternatif siap pakai di Flask: extension **Flask-Login** (`login_user()`, `current_user`,
> `@login_required`); pada tugas ini decorator dibuat sendiri agar konsepnya terlihat.

### 7.3 Session di Flask

Setelah login berhasil, server perlu **mengingat** pengguna pada request berikutnya.
Flask memakai `session` — data disimpan dalam **cookie yang ditandatangani dengan
`SECRET_KEY`**: pengguna bisa **membaca** isi cookie, tetapi **tidak bisa mengubahnya**
karena tanda tangan tidak cocok.

```python
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]  # dari environment, bukan hardcode

session["username"] = "andi"   # simpan
session["role"]     = "admin"
user = session.get("username") # baca
session.clear()                # hapus saat logout
```

> Aturan materi: jangan simpan data sensitif (password) di session, dan **hapus session
> saat logout**. Pada project ini `session.clear()` juga dipanggil **sebelum** menulis
> session baru saat login (mencegah *session fixation*).

### 7.4 Alur Login Berbasis Session

```text
Form login (POST username & password)
  → Cari user di data yang tersimpan
  → Cek hash dengan check_password_hash()
  → Simpan session['username'] & session['role']
  → Redirect ke dashboard
```

Aturan penting materi: jika username tidak ditemukan **atau** password salah, tampilkan
**pesan yang sama** — *"Username atau password salah"* — dan jangan beri tahu mana yang
salah, agar tidak membocorkan username yang terdaftar.

### 7.5 Decorator `login_required`

Agar tidak menulis pengecekan login di setiap route, buat **decorator** sendiri:

```python
from functools import wraps

def login_required(f):
    @wraps(f)                    # menjaga nama fungsi asli — penting untuk url_for()
    def wrapper(*args, **kwargs):
        if "username" not in session:
            flash("Silakan login dahulu", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper

@app.route("/profil")
@login_required                  # diletakkan DI BAWAH @app.route
def profil():
    return render_template("profil.html")
```

### 7.6 Otorisasi Berbasis Peran (RBAC)

**Role-Based Access Control (RBAC)**: hak akses ditentukan oleh **peran** pengguna
(admin: kelola produk & lihat semua pesanan; staf: kelola pesanan; pelanggan: belanja &
lihat pesanan sendiri). Decorator `role_required` menerima daftar peran yang diizinkan:

```python
from flask import abort

def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if session.get("role") not in roles:
                abort(403)          # Forbidden — user login, tetapi perannya tidak sesuai
            return f(*args, **kwargs)
        return wrapper
    return decorator

@app.route("/admin")
@login_required                  # autentikasi dulu...
@role_required("admin")          # ...baru otorisasi
def admin_dashboard():
    return render_template("admin/dashboard.html")
```

Prinsip yang dipegang materi: **cek peran di server, bukan hanya menyembunyikan menu**,
dan terapkan **least privilege** (setiap peran hanya mendapat akses minimum yang ia butuhkan).

### 7.7 Menu Sesuai Peran di Template

Menu yang tidak boleh diakses disembunyikan agar tidak menggoda pengguna:

```html
<ul class="navbar-nav ms-auto">
  {% if session.username %}
    <li>Halo, {{ session.username }}</li>
    {% if session.role == "admin" %}
      <li><a href="{{ url_for('admin_dashboard') }}">Dashboard Admin</a></li>
    {% endif %}
    <li><a href="{{ url_for('logout') }}">Logout</a></li>
  {% else %}
    <li><a href="{{ url_for('login') }}">Login</a></li>
  {% endif %}
</ul>
```

Tampilan per peran menurut materi: **admin → Dashboard, Logout; pelanggan → Logout;
tamu → Login**. Pada project ini peran *pelanggan* diadaptasi menjadi *mahasiswa* karena
studi kasusnya profil mahasiswa (admin melihat Dashboard Admin + Logout, mahasiswa melihat
Beranda/Nilai/IPK + Logout, tamu melihat Kontak + Login).

### 7.8 Session vs Token — dan Struktur JWT

Session berbasis cookie cocok untuk **website browser**, tetapi tidak praktis untuk
**API dan aplikasi mobile** (cookie harus diteruskan antar client). Untuk itu ada
autentikasi berbasis **token**, standarnya **JWT (JSON Web Token)**:

| Aspek | Session (cookie) | Token (JWT) |
|---|---|---|
| Penyimpanan | cookie browser, ditandatangani `SECRET_KEY` | disimpan client, dikirim di header |
| Cocok untuk | website multi-halaman | API, aplikasi mobile, mikro-service |
| State | server menyimpan status login | **stateless** — semua informasi ada di token |
| Pengiriman | otomatis oleh browser | manual: `Authorization: Bearer <token>` |
| Revoke | mudah (hapus session) | menunggu token kedaluwarsa (exp) |

JWT terdiri atas **tiga bagian** yang dipisahkan titik dan di-encode **Base64URL**:

```text
eyJhbGciOiJIUzI1NiJ9 . eyJzdWIiOiJhbmRpIn0 . Kx9dQ2...vR8
   HEADER                    PAYLOAD                SIGNATURE
```

| Bagian | Isi | Kegunaan |
|---|---|---|
| HEADER | `{"alg": "HS256", "typ": "JWT"}` | algoritma tanda tangan |
| PAYLOAD | `{"sub": "andi", "role": "admin", "exp": 1767225600}` | data (claims) — **bisa dibaca siapa saja** (hanya di-encode, tidak dienkripsi!) |
| SIGNATURE | `HMACSHA256(header + "." + payload, SECRET_KEY)` | menjamin token **tidak diubah** |

> Karena payload dapat didecode siapa saja: **jangan simpan data sensitif di payload**.
> Keamanan JWT ada di SIGNATURE — server menolak token yang payload-nya diubah karena
> tanda tangan tidak cocok dengan `JWT_SECRET_KEY`.

### 7.9 Implementasi JWT dengan Flask-JWT-Extended

```bash
pip install flask-jwt-extended
```

```python
app.config["JWT_SECRET_KEY"] = os.environ["JWT_SECRET_KEY"]      # kunci panjang & acak
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)      # masa berlaku singkat
jwt = JWTManager(app)

@app.post("/api/login")
def api_login():
    data = request.get_json()
    user = USERS.get(data.get("username"))
    if not user or not check_password_hash(user["password"], data.get("password", "")):
        return {"msg": "Login gagal"}, 401
    token = create_access_token(identity=data["username"],
                                additional_claims={"role": user["role"]})
    return {"access_token": token}

@app.get("/api/profil")
@jwt_required()
def api_profil():
    return {"username": get_jwt_identity()}
```

Alur client: kirim username+password ke `/api/login` → server memverifikasi dan membuat
access token → client **menyimpan token** dan mengirimnya di header setiap request →
route yang dilindungi memakai `@jwt_required()`. Uji dengan curl, Postman, atau Thunder
Client: **tanpa token → 401; token salah/kedaluwarsa → 401/422; token valid → 200**.

### 7.10 Praktik Keamanan Autentikasi (Checklist Materi)

| Kategori | Praktik |
|---|---|
| Password | selalu di-hash (scrypt/pbkdf2); batasi panjang minimal; **jangan pernah log password** |
| SECRET_KEY | panjang & acak via `secrets.token_hex(32)`; simpan di environment variable; **jangan di-push ke GitHub** |
| Cookie | `SESSION_COOKIE_HTTPONLY=True`; `SESSION_COOKIE_SECURE=True` (HTTPS); `SESSION_COOKIE_SAMESITE="Lax"` |
| Token | masa berlaku singkat (`exp`); kirim hanya lewat HTTPS; jangan simpan data sensitif di payload |
| Brute force | batasi percobaan login (Flask-Limiter); gunakan pesan error yang umum |
| Otorisasi | cek peran **di server**, bukan hanya menyembunyikan menu; prinsip least privilege |

### 7.11 Deployment: Development vs Production

| Aspek | Development (localhost) | Production (server/cloud) |
|---|---|---|
| Cara menjalankan | `flask run --debug` / `app.run(debug=True)` (server Werkzeug dev) | **WSGI server**: Gunicorn (Linux) / Waitress (Windows) |
| Debugger | interaktif, tampil saat error | **mati** — jangan pernah aktif di production |
| SECRET_KEY | boleh sederhana | panjang, acak, rahasia |
| Database | SQLite lokal | database server (PostgreSQL) |
| Akses | hanya developer | publik — HTTPS, logging, monitoring |

Keandalan production: server WSGI menangani banyak request bersamaan dan otomatis restart
worker yang crash.

### 7.12 Environment Variable & File `.env`

**Rahasia tidak ditulis di kode dan jangan di-push.** Buat kunci acak dengan
`python -c "import secrets; print(secrets.token_hex(32))"`, simpan di `.env` (lokal),
baca lewat **python-dotenv**, dan sediakan `.env.example` (tanpa nilai rahasia) sebagai contoh:

```python
# config.py
import os
from dotenv import load_dotenv

load_dotenv()   # baca file .env

class Config:
    SECRET_KEY     = os.environ.get("SECRET_KEY")
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY")
```

```python
from flask import Flask
from config import Config

app = Flask(__name__)
app.config.from_object(Config)   # muat konfigurasi
```

> Isi `.env` contoh materi: `SECRET_KEY`, `JWT_SECRET_KEY`, `DATABASE_URL`, `FLASK_DEBUG`.
> File `.env` **wajib masuk `.gitignore`**; yang di-commit hanya `.env.example`.

### 7.13 Production Server (WSGI)

Format menjalankan Gunicorn adalah `file:objek_app` — di project ini `app:app`
(file `app.py`, objek `app`). Jumlah worker yang umum direkomendasikan:
**(2 × jumlah CPU core) + 1**; di belakangnya biasanya dipasang reverse proxy seperti Nginx.

```bash
pip install gunicorn
gunicorn app:app                    # format: file:objek_app
gunicorn -w 4 -b 0.0.0.0:8000 app:app   # 4 worker, port 8000
```

Waitress menjadi alternatif di Windows karena Gunicorn tidak berjalan di sana:
`pip install waitress` lalu `waitress-serve --port=8000 app:app`.

### 7.14 Checklist Sebelum Deploy

| Kelompok | Isi |
|---|---|
| Dependensi | `requirements.txt` terbaru **termasuk gunicorn** (`pip freeze > requirements.txt`) |
| Konfigurasi | debug mode mati; semua rahasia di environment variable; `.env` masuk `.gitignore` |
| Kode | tidak ada `app.run(debug=True)` yang dipakai di production; semua path memakai `url_for` |
| Repository | push ke GitHub; cek **tidak ada file rahasia** yang ter-commit |

### 7.15 Deploy ke Cloud Platform (Contoh: Render)

Render menyediakan paket gratis untuk web service (dengan batasan — cek kebijakan
terbaru). Alternatif: PythonAnywhere, Railway, Fly.io. Lima langkahnya:

1. **Push ke GitHub** — project lengkap beserta `requirements.txt`.
2. **Buat New Web Service** — login render.com, hubungkan repository GitHub.
3. **Isi build & start command** — Build: `pip install -r requirements.txt`;
   Start: `gunicorn app:app`.
4. **Tambahkan environment variable** — `SECRET_KEY`, `JWT_SECRET_KEY`, `DATABASE_URL`.
5. **Deploy & akses URL** — `https://nama-app.onrender.com` (HTTPS otomatis).

### 7.16 Troubleshooting Deployment

> Selalu cek menu **Logs** pada dashboard cloud platform — pesan error sebenarnya
> hampir selalu tertulis di sana. Kesalahan umum: lupa menambahkan gunicorn di
> `requirements.txt`, environment variable belum diisi, atau start command salah format.

---

## 8. Implementasi Tugas Individu 8 pada Project Ini

### 8.1 Pemetaan Requirement → Implementasi

| No | Requirement soal | Implementasi di project | Bukti |
|---|---|---|---|
| 1 | Login & logout berbasis session, password ter-hash | `LoginForm` + `PENGGUNA` (hash scrypt `werkzeug`), `session.clear()` + simpan `username/nama/role`, route `/login` & `/logout` | `app.py`, `forms.py`, `login.html` |
| 2 | Minimal 2 peran + decorator `login_required` dan `role_required` | Peran **admin** & **mahasiswa**; decorator sendiri di `app.py`; `/`, `/nilai`, `/ipk` → `login_required`; `/admin` → `login_required` + `role_required("admin")` | `app.py` |
| 3 | Minimal 1 endpoint API dilindungi token JWT | 3 endpoint terlindungi: `/api/profil`, `/api/nilai`, `/api/admin/statistik` (dengan otorisasi claim role) + `/api/login` pembuat token | `app.py`, Bagian 15 |
| 4 | Konfigurasi rahasia dari environment variable (`.env` tidak di-push, ada `.env.example`) | `config.py` membaca `SECRET_KEY`, `JWT_SECRET_KEY`, `SESSION_COOKIE_SECURE`; `.env` di `.gitignore`; `.env.example` di-commit; `render.yaml` `generateValue` | `config.py`, `.env.example`, `.gitignore` |
| 5 | Deploy ke PythonAnywhere/Render, akses publik HTTPS | `render.yaml` (build `pip install -r requirements.txt`, start `gunicorn app:app`, env var otomatis), gunicorn terpasang & teruji, langkah deploy di Bagian 16 | `render.yaml`, `requirements.txt` |

### 8.2 Konfigurasi dari Environment Variable (`config.py`)

Seluruh rahasia kini dimuat dari satu kelas konfigurasi — tidak ada lagi kunci yang
ditulis langsung di kode:

```python
# config.py — dipakai app.py lewat app.config.from_object(Config)
class Config:
    SECRET_KEY     = os.environ.get("SECRET_KEY")       # cookie session + flash + CSRF
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY")   # tanda tangan token JWT
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)       # token kedaluwarsa 1 jam
    SESSION_COOKIE_HTTPONLY = True                      # JS tidak bisa membaca cookie
    SESSION_COOKIE_SAMESITE = "Lax"                     # anti CSRF lintas situs
    SESSION_COOKIE_SECURE  = os.environ.get("SESSION_COOKIE_SECURE", "0") == "1"
                                                        # 1 hanya saat production HTTPS
```

| Environment variable | Isi | Di mana diisi |
|---|---|---|
| `SECRET_KEY` | hex 32 byte acak | `.env` (lokal) / dashboard Render |
| `JWT_SECRET_KEY` | hex 32 byte acak, **berbeda** dari SECRET_KEY | `.env` / dashboard Render |
| `FLASK_DEBUG` | `1` hanya saat lokal; kosong di production | `.env` |
| `SESSION_COOKIE_SECURE` | `1` di production HTTPS, `0` saat lokal | `.env` / `render.yaml` |

Aplikasi menolak bekerja tanpa kunci (session tidak tersedia) — memaksa pengguna
menyiapkan `.env` dahulu, persis disiplin yang diajarkan materi.

### 8.3 Data Pengguna & Hashing Password

Data user disimpan sementara di dictionary (materi: dipindahkan ke database pada
pertemuan 14). Yang tersimpan **hanya hash** — password asli tidak pernah ada di data:

```python
PENGGUNA = {
    "admin": {
        "nama": "Administrator FTEIC",
        "password": generate_password_hash("admin123"),   # scrypt + salt acak
        "role": "admin",
    },
    "dafi": {
        "nama": "Dafi Deo Ananda Nurrokhim",
        "password": generate_password_hash("dafi1234"),
        "role": "mahasiswa",
    },
}
```

Peran *pelanggan* pada contoh materi diadaptasi menjadi *mahasiswa* karena studi kasus
project adalah profil mahasiswa. Dashboard admin menampilkan **Daftar Pengguna Sistem**
dengan badge peran dan **awal hash** (`{{ u.password[:24] }}…`) sebagai bukti visual
bahwa password tidak disimpan sebagai teks asli.

### 8.4 Form Login & Logout

`LoginForm` (Flask-WTF, CSRF otomatis) diproses route `/login` mengikuti alur materi:

```python
@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():                       # POST + validator + CSRF lolos
        pengguna = PENGGUNA.get(form.username.data)
        if pengguna and check_password_hash(pengguna["password"], form.password.data):
            session.clear()                             # anti session fixation
            session["username"], session["nama"] = form.username.data, pengguna["nama"]
            session["role"] = pengguna["role"]
            flash("Login berhasil. Selamat datang, {}!".format(pengguna["nama"]), "success")
            return redirect(url_for("admin_dashboard" if pengguna["role"] == "admin" else "index"))
        flash("Username atau password salah.", "danger")   # pesan generik
    return render_template("login.html", form=form)

@app.route("/logout")
def logout():
    session.clear()                                     # materi: hapus session saat logout
    flash("Anda telah keluar dari sistem.", "info")
    return redirect(url_for("login"))
```

Redirect setelah login **menyesuaikan peran**: admin masuk ke dashboard, mahasiswa ke
beranda. Pesan gagal selalu sama untuk username tidak dikenal maupun password salah.

### 8.5 Decorator `login_required` & `role_required`

Dua decorator ditulis sendiri di `app.py` sesuai pola materi (dengan `@wraps`):

```python
def login_required(f):                       # AUTENTIKASI: 401-an -> redirect ke /login
    @wraps(f)
    def pembungkus(*args, **kwargs):
        if "username" not in session:
            flash("Silakan login terlebih dahulu untuk membuka halaman ini.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return pembungkus

def role_required(*roles):                   # OTORISASI: abort(403) Forbidden
    def decorator(f):
        @wraps(f)
        def pembungkus(*args, **kwargs):
            if session.get("role") not in roles:
                abort(403)
            return f(*args, **kwargs)
        return pembungkus
    return decorator
```

Halaman dan tingkat proteksinya:

| Route | Proteksi | Tamu (belum login) | Mahasiswa | Admin |
|---|---|---|---|---|
| `/login`, `/logout` | publik | dapat | dapat | dapat |
| `/kontak` | publik (form Tugas 7) | dapat | dapat | dapat |
| `/` , `/nilai`, `/ipk` | `@login_required` | **302 → /login** | dapat | dapat |
| `/admin` | `@login_required` + `@role_required("admin")` | **302 → /login** | **403 Forbidden** | dapat |

### 8.6 Menu Navbar Sesuai Peran

Navbar dirender berbeda berdasarkan `session.get('username')` dan `session.get('role')`
(percabangan Jinja2, pola Bagian 7.7). Kenyamanan saja — server tetap memeriksa.

| Peran | Menu yang tampil |
|---|---|
| Tamu | Kontak, **Login**, Mode Gelap |
| Mahasiswa | sapaan nama, Beranda, Nilai Matakuliah, IPK, Kontak, **Logout** |
| Admin | sapaan nama, **Dashboard Admin**, Kontak, **Logout** |

### 8.7 Dashboard Admin Khusus Admin + Daftar Pengguna

Badge topbar dashboard kini menarik identitas dari session (`{{ session.get('nama') }} —
{{ session.get('role') }}`), sidebar mendapat kelompok menu **Sesi (Pertemuan 13) → Logout**,
dan halaman menambah kartu **Daftar Pengguna Sistem (RBAC)**: username, nama, badge peran,
dan awal hash password — bukti visual RBAC + hashing sekaligus halaman tujuan
demonstrasi otorisasi.

### 8.8 Halaman Error 403 & 404

`abort(403)` dari `role_required` dan URL tak dikenal ditangani **error handler** dengan
template berstyle Bootstrap (bukan halaman debug hitam Flask):

```python
@app.errorhandler(403)
def larang_403(e):
    return render_template("errors/403.html", profil=profil), 403

@app.errorhandler(404)
def tidak_ada_404(e):
    return render_template("errors/404.html", profil=profil), 404
```

Halaman 403 menampilkan peran pengguna yang sedang login dan penjelasan bahwa otorisasi
diperiksa di server; halaman 404 menyesuaikan tombolnya (ke beranda bila sudah login,
ke login bila belum).

### 8.9 API dengan Token JWT (Flask-JWT-Extended)

Empat endpoint API baru — detail pengujian di Bagian 15:

| Endpoint | Method | Proteksi | Kegunaan |
|---|---|---|---|
| `/api/login` | POST | publik (`@csrf.exempt` — API Bearer tidak memakai cookie) | verifikasi JSON username+password → `access_token` + claim `role` |
| `/api/profil` | GET | `@jwt_required()` | data profil mahasiswa |
| `/api/nilai` | GET | `@jwt_required()` | data matakuliah + total SKS |
| `/api/admin/statistik` | GET | `@jwt_required()` **+ claim role admin** | statistik dashboard; token mahasiswa ditolak **403** |

Role disisipkan ke token lewat `create_access_token(identity=..., additional_claims={"role": ...})`
lalu diperiksa dengan `get_jwt().get("role")` — persis konsep payload JWT pada Bagian 7.8.

### 8.10 Hasil Uji Otomatis (55 cek, lolos semua) + Uji Gunicorn

Uji Flask test client (skrip `test_flask_routes8.py`) mencakup 6 kelompok: hashing,
proteksi halaman tamu, login/logout session, RBAC admin, API JWT, dan CSRF — **55 dari
55 pengecekan lolos**. Selain itu aplikasi diuji berjalan di **Gunicorn**
(`gunicorn -w 2 app:app`): `/login` → 200, `/` → 302 (proteksi tetap bekerja),
`/api/login` → 200 — bukti siap production (Bagian 16).

---

## 9. Penjelasan `app.py`

### 9.1 Data (list Python — sementara, diganti database di pertemuan 14)

| Variabel | Tipe | Isi |
|---|---|---|
| `profil` | `dict` | nama, NBI, prodi, fakultas, kampus, IPK, predikat |
| `data_matakuliah` | `list of dict` | 7 matakuliah: `kode`, `nama`, `sks`, `nilai`, `bobot` |
| `data_semester` | `list of dict` | rekap 3 semester: `sks`, `ip` (semester 3 `None` karena sedang berjalan), `ipk` |
| `BOBOT_NILAI` | `dict` | mapping nilai huruf → bobot (A=4.00 … E=0.00) — dipakai form tambah matakuliah |
| `PENGGUNA` | `dict` | **Tugas 8**: 2 pengguna (`username` → nama, password **hash scrypt**, `role`) |

### 9.2 Fungsi Bantu & Decorator

| Nama | Penjelasan |
|---|---|
| `hitung_total_sks(daftar)` | Menjumlahkan seluruh SKS dengan perulangan `for` |
| `hitung_ip(daftar)` | IP = total (bobot × SKS) dibagi total SKS |
| `hitung_statistik()` | Menyusun 4 stat card dashboard dari list Python |
| `login_required(f)` | **Tugas 8**: autentikasi — belum login → flash + redirect `/login` |
| `role_required(*roles)` | **Tugas 8**: otorisasi RBAC — peran tidak sesuai → `abort(403)` |

### 9.3 Daftar Route (setelah Tugas 8)

| Route | Fungsi | Method | Proteksi | Keluaran |
|---|---|---|---|---|
| `/login` | `login()` | GET + POST | publik | `login.html` (LoginForm) / redirect per peran |
| `/logout` | `logout()` | GET | publik | `session.clear()` → redirect `/login` |
| `/` | `index()` | GET | `login_required` | `index.html` |
| `/nilai` | `nilai()` | GET | `login_required` | `nilai.html` |
| `/ipk` | `ipk()` | GET | `login_required` | `ipk.html` |
| `/kontak` | `kontak()` | GET + POST | publik | `kontak.html` (KontakForm) |
| `/admin` | `admin_dashboard()` | GET + POST | `login_required` + `role_required("admin")` | `admin/dashboard.html` (form + `pengguna`) |
| `/api/login` | `api_login()` | POST | publik (`@csrf.exempt`) | JSON `access_token` |
| `/api/profil` | `api_profil()` | GET | `@jwt_required()` | JSON profil |
| `/api/nilai` | `api_nilai()` | GET | `@jwt_required()` | JSON matakuliah + total SKS |
| `/api/admin/statistik` | `api_admin_statistik()` | GET | `@jwt_required()` + claim role admin | JSON statistik |

Konfigurasi dimuat dari `config.py` (`app.config.from_object(Config)`); blok
`if __name__ == "__main__"` hanya untuk development lokal — debug mode dibaca dari
`FLASK_DEBUG`, dan di production aplikasi dijalankan oleh `gunicorn app:app`.

---

## 10. Penjelasan Tiap Template

| File | Isi & Peran |
|---|---|
| `templates/base.html` | Kerangka induk: `<head>` (Bootstrap → Icons → CSS sendiri via `url_for`), `{% include %}` navbar, blok flash message, `{% block content %}`, footer, modal kontak, urutan script Bootstrap → jQuery → `script.js` |
| `templates/partials/navbar.html` | **Tugas 8**: navbar per peran — tamu (Kontak + Login), mahasiswa (sapaan + Beranda/Nilai/IPK + Kontak + Logout), admin (sapaan + Dashboard Admin + Kontak + Logout); menu aktif tetap dari `request.endpoint` |
| `templates/login.html` | **Tugas 8**: kartu login di tengah halaman — `form.hidden_tag()` (CSRF), input-group ikon, error di bawah field, footer keterangan hashing + CSRF |
| `templates/errors/403.html` | **Tugas 8**: halaman Forbidden — kode 403 besar, peran pengguna saat itu, penjelasan otorisasi server-side, tombol kembali |
| `templates/errors/404.html` | **Tugas 8**: halaman tidak ditemukan — tombol menyesuaikan status login |
| `templates/index.html` | Beranda: hero (foto, nama, NBI, badge prodi & fakultas) + 3 kartu info animasi `.reveal` — sejak Tugas 8 hanya untuk yang sudah login |
| `templates/nilai.html` | Tabel interaktif dirender `script.js` (pencarian, filter, hapus jQuery, form tambah) |
| `templates/ipk.html` | Kartu IPK + rekap semester (dirender `script.js`) |
| `templates/kontak.html` | **Tugas 7**: form kontak publik dengan error per field |
| `templates/admin/base_admin.html` | Layout dashboard dua kolom; **Tugas 8**: badge topbar dari session (`{{ session.get('nama') }} — {{ session.get('role') }}`) + menu Logout di sidebar |
| `templates/admin/dashboard.html` | 4 stat card + tabel matakuliah + form tambah (Tugas 7) + **kartu Daftar Pengguna Sistem RBAC** dengan badge peran dan awal hash password (Tugas 8) |

---

## 11. Penjelasan Folder `static/`

### `static/css/style.css`

- CSS variable tema (`:root`), navbar, hero + foto profil, ikon kartu gradien,
  `tabel-custom`, `badge-nilai`, `kartu-ipk`, animasi `.reveal` / `.reveal.aktif`.
- **Mode gelap**: seluruh varian `body.dark-mode ...`.
- **Dashboard admin**: `.sidebar`, `.sidebar a.active`, `.sidebar .sidebar-judul`, `.card.stat-hover`.
- **Tugas 8**: `.halaman-login` (kartu di tengah), `.kartu-login`, `.salam-user`
  (sapaan navbar beraksen cyan, bukan tautan), `.halaman-error` + `.kode-error`
  (kode 403/404 besar transparan), `.ikon-merah` / `.ikon-abu`, dan varian mode gelapnya.

### `static/js/script.js`

Satu file JS dipakai semua halaman Flask; fitur dipasang hanya jika elemennya ada
(fungsi `ada(id)`): pencarian/filter realtime, hapus baris jQuery `fadeOut` +
event delegation, form tambah dengan validasi, pesan sukses jQuery chaining,
mode gelap `localStorage`, modal kontak, animasi reveal `IntersectionObserver`.
Semua fitur Tugas 2 tetap berjalan tanpa perubahan pada Tugas 8.

### `static/img/`

Foto profil `IMG_20260728_090150.jpg` (sesuai pemanggilan `url_for` di `index.html`).

---

## 12. Alur Kerja Aplikasi (request terproteksi)

```text
BROWSER                        FLASK (app.py)                     JINJA2
  |  GET /admin (tanpa login)                                      |
  |----------------------------------------------------------->    |
  |             login_required: "username" tidak ada di session     |
  |             flash warning + redirect 302 ke /login              |
  |<-----------------------------------------------------------|    |
  |  GET /login -> LoginForm + CSRF token                           |
  |  POST /login (username, password, csrf_token)                   |
  |             validate_on_submit() + check_password_hash()        |
  |             session.clear(); session['role']='admin'            |
  |             redirect 302 -> /admin                              |
  |  GET /admin (cookie session terkirim otomatis)                  |
  |             login_required LOLOS -> role_required("admin") LOLOS|
  |             render dashboard + daftar pengguna                  |
  |<-----------------------------------------------------------|
```

Untuk **API** alurnya berbeda: `POST /api/login` (JSON) → server balas `access_token` →
client mengirim header `Authorization: Bearer <token>` → `@jwt_required()` memverifikasi
tanda tangan + kedaluwarsa → otorisasi claim role diperiksa `get_jwt()`.

---

## 13. Fitur Interaktif Tugas Individu 2 yang Tetap Berjalan

| No | Fitur | Konsep | Lokasi |
|---|---|---|---|
| 1 | Pencarian matakuliah realtime | event `input` + `filter` | `script.js` (`/nilai`) |
| 2 | Filter nilai huruf | event `change` + `filterNilai` | `script.js` |
| 3 | Hapus baris konfirmasi + fadeOut | jQuery delegation, `closest("tr")` | `script.js` |
| 4 | Form tambah + validasi client-side | `preventDefault()`, `is-invalid` | `script.js` |
| 5 | Pesan sukses animasi | jQuery chaining | `script.js` |
| 6 | Mode gelap | `classList.toggle` + `localStorage` | `script.js` + `style.css` |
| 7 | Modal kontak | Bootstrap modal + validasi manual | `base.html` + `script.js` |
| 8 | Animasi reveal | `IntersectionObserver` | `script.js` + `style.css` |

---

## 14. Akun Uji & Cara Menjalankan

### 14.1 Akun Uji (dikumpulkan ke LMS Elitag bersama link aplikasi)

| Username | Password | Peran (role) | Setelah login diarahkan ke |
|---|---|---|---|
| `admin` | `admin123` | admin | `/admin` — dashboard + kelola matakuliah |
| `dafi` | `dafi1234` | mahasiswa | `/` — beranda profil, nilai, IPK |

> Akun ini sementara tersimpan di `PENGGUNA` (`app.py`) sesuai materi Pertemuan 13;
> pada pertemuan 14 data user dipindahkan ke database (model User) dan password
> production wajib diganti.

### 14.2 Langkah Menjalankan Lokal

```bash
# 1. Masuk folder project
cd flask-profil-mahasiswa

# 2. (Disarankan) virtual environment
python -m venv venv
venv\Scripts\activate          # Windows (PowerShell)
# source venv/bin/activate     # Linux / macOS

# 3. Install dependensi (termasuk Flask-JWT-Extended, python-dotenv, gunicorn)
pip install -r requirements.txt

# 4. (WAJIB sejak Tugas 8) siapkan .env dari contoh, lalu isi kunci acak
cp .env.example .env
# buat kunci acak (jalankan dua kali untuk dua kunci berbeda):
python -c "import secrets; print(secrets.token_hex(32))"

# 5. Jalankan
python app.py
```

Buka **http://127.0.0.1:5000** — tanpa login Anda akan diarahkan ke halaman `/login`
(halaman `/kontak` tetap terbuka untuk tamu).

**Masalah yang sering terjadi:**

| Gejala | Penyebab & solusi |
|---|---|
| `The session is unavailable because no secret key was set` | `.env` belum dibuat / `SECRET_KEY` kosong — ulangi langkah 4 |
| Redirect terus ke `/login` walau sudah isi form | Token CSRF kadaluarsa — tekan F5, pastikan `form.hidden_tag()` ada |
| `401` di endpoint API | Token belum dikirim / salah format — header: `Authorization: Bearer <token>` |
| `422` di endpoint API | Token rusak/termodifikasi — login ulang via `/api/login` |
| `403 Forbidden` di `/admin` | Wajar bila login sebagai mahasiswa — gunakan akun admin |
| `.env` tidak terbaca | Pastikan file berada di folder yang sama dengan `app.py` saat `python app.py` dijalankan |
| Port 5000 dipakai | `python app.py` dengan `PORT=5001` (variabel `PORT` dibaca `app.py`) |
| `$ is not defined` / style hilang | Urutan CDN di `base.html`: Bootstrap → jQuery → `script.js`; CSS sendiri setelah Bootstrap |

---

## 15. Menguji API JWT dengan curl

Uji juga lewat curl, Postman, atau Thunder Client (materi Pertemuan 13):

```bash
# 1. Login API -> dapatkan access_token (claim role ikut di payload)
curl -X POST http://127.0.0.1:5000/api/login \
     -H "Content-Type: application/json" \
     -d '{"username":"dafi","password":"dafi1234"}'
# {"access_token":"eyJhbGciOi...","role":"mahasiswa","token_type":"Bearer"}

# 2. Akses endpoint terlindungi dengan token
curl http://127.0.0.1:5000/api/profil \
     -H "Authorization: Bearer <access_token>"
# {"profil":{...,"nama":"Dafi Deo Ananda Nurrokhim",...},"username":"dafi"}

# 3. Endpoint khusus admin dengan token MAHASISWA -> 403
curl http://127.0.0.1:5000/api/admin/statistik \
     -H "Authorization: Bearer <access_token>"
# {"pesan":"Endpoint ini khusus peran admin"}

# 4. Ulangi nomor 3 dengan token ADMIN -> 200 + data statistik
# 5. Tanpa token sama sekali -> 401
curl http://127.0.0.1:5000/api/profil
# {"msg":"Missing Authorization Header"}

# 6. Token kedaluwarsa (lewat 1 jam) -> 401, login ulang untuk token baru
```

---

## 16. Deployment ke Render (Cloud Platform)

### 16.1 Persiapan di Repository

Sudah disiapkan project ini:

- `requirements.txt` sudah memuat **gunicorn** (server WSGI production).
- `app.py` tidak memakai `app.run(debug=True)` untuk production — debug dari `FLASK_DEBUG`.
- **`render.yaml`** — blueprint: Build Command `pip install -r requirements.txt`,
  Start Command `gunicorn app:app`, dan env var `SECRET_KEY` / `JWT_SECRET_KEY`
  dengan `generateValue: true` (Render membuat kunci acak otomatis — tidak ada
  rahasia ditulis di file), plus `SESSION_COOKIE_SECURE=1` karena HTTPS.

### 16.2 Langkah Deploy

1. **Push ke GitHub** — pastikan `.env` TIDAK ikut (`.gitignore` sudah menahannya);
   yang di-commit adalah `.env.example`.
2. Login **render.com** → **New → Blueprint/Web Service** → pilih repository.
3. Render membaca `render.yaml` (build & start command terisi otomatis).
4. Pastikan env var: `SECRET_KEY`, `JWT_SECRET_KEY` (ter-generate otomatis), dan
   `SESSION_COOKIE_SECURE=1`.
5. **Deploy** → tunggu build selesai → aplikasi online di
   `https://<nama-service>.onrender.com` — **HTTPS otomatis** dari Render.

> Alternatif **PythonAnywhere**: buat Web → Manual configuration (Python 3) → isi
> Virtualenv, pada file WSGI set `app = application` mengarah ke `app.py`, dan isi
> `SECRET_KEY`/`JWT_SECRET_KEY` lewat *Environment variables* di tab Web.

### 16.3 Checklist Setelah Online

- Buka URL HTTPS → tamu diarahkan ke halaman login (proteksi jalan di production).
- Login `admin` → dashboard; login `dafi` → beranda; `dafi` membuka `/admin` → 403.
- `POST https://<url>/api/login` dengan curl → token bisa dipakai ke `/api/profil`.
- Cek menu **Logs** di dashboard bila ada error (materi: pesan error selalu di sana).

---

## 17. Uji Responsif

1. Jalankan aplikasi, tekan `F12` (DevTools) → `Ctrl + Shift + M` (device toolbar).
2. Periksa: navbar menyusut menjadi hamburger, sidebar admin tersembunyi
   (`d-none d-md-block`), kartu login & halaman error menyesuaikan lebar,
   stat card menjadi 2 kolom, tabel bisa digeser (`table-responsive`).
3. Screenshot desktop & mobile untuk dikumpulkan ke LMS Elitag.

---

## 18. Push ke GitHub & Pengumpulan

```bash
git init
git add .
git status            # pastikan .env TIDAK muncul (ditahan .gitignore)
git commit -m "Tugas Individu 6-8: Flask + Flask-WTF + autentikasi/otorisasi (session, RBAC, JWT) + deployment"
git branch -M main
git remote add origin https://github.com/DafiDeo/<nama-repo>.git
git push -u origin main
```

Dikumpulkan ke **LMS Elitag** (sesuai soal Tugas Individu 8):

1. **Link repository GitHub** (publik, tanpa `.env` — cek sekali lagi sebelum push).
2. **Link aplikasi yang sudah online** (HTTPS dari Render/PythonAnywhere).
3. **Akun uji**: admin (`admin` / `admin123`) dan mahasiswa (`dafi` / `dafi1234`).
4. **Laporan hasil pekerjaan** (pengganti video demo) + screenshot desktop & mobile.

---

## 19. Checklist Pemenuhan Soal (Tugas Individu 6, 7 & 8)

**Tugas Individu 6 (Pertemuan 11):**

| No | Requirement | Implementasi | Bukti |
|----|---------------------------|--------------|------------|
| 1 | HTML di `templates/` + template inheritance | 9 template, semua `extends "base.html"`; nested inheritance dashboard | `templates/` |
| 2 | CSS/JS/gambar di `static/` + `url_for` | Semua aset via `url_for('static', ...)` | `base.html`, `index.html` |
| 3 | Navbar menu aktif dinamis | Partial navbar + `request.endpoint` | `partials/navbar.html` |
| 4 | Dashboard admin (sidebar + stat card + tabel) | Sidebar, 4 stat card, tabel list Python | `templates/admin/` |
| 5 | Responsif | Bootstrap grid + DevTools device toolbar | Bagian 17 |

**Tugas Individu 7 (Pertemuan 12):**

| No | Requirement | Implementasi | Bukti |
|----|---------------------------|--------------|------------|
| 1 | Minimal 2 form (publik + admin) | KontakForm `/kontak` + MatakuliahForm `/admin` (+ LoginForm Tugas 8) | `forms.py` |
| 2 | Flask-WTF, minimal 4 validator | 5 jenis: DataRequired, Length, Email, Regexp, NumberRange | `forms.py` |
| 3 | CSRF aktif | hidden_tag + CSRFProtect; POST tanpa token ditolak 400 | `app.py`, uji otomatis |
| 4 | Error di bawah field, input tetap terisi | `is-invalid` + `invalid-feedback` | `kontak.html`, screenshot |
| 5 | PRG + flash | `flash()` + `redirect()` di kedua route | screenshot sukses |
| 6 | Styling Bootstrap | form-control/form-select/card/btn | kedua template form |

**Tugas Individu 8 (Pertemuan 13):**

| No | Requirement | Implementasi | Bukti |
|----|---------------------------|--------------|------------|
| 1 | Login & logout session, password ter-hash | `LoginForm`, `PENGGUNA` hash scrypt, `session.clear()`, `/login` + `/logout`, pesan gagal generik | `app.py`, `login.html`, screenshot login |
| 2 | ≥2 peran + `login_required` + `role_required` | admin & mahasiswa; 3 halaman berproteksi login, `/admin` admin-only (403 untuk mahasiswa), menu navbar per peran | `app.py`, `partials/navbar.html`, screenshot 403 |
| 3 | ≥1 endpoint API dengan JWT | `/api/profil`, `/api/nilai`, `/api/admin/statistik` (`@jwt_required`), `/api/login` pembuat token dengan claim role | `app.py`, Bagian 15 |
| 4 | Rahasia dari environment variable | `config.py` + python-dotenv; `.env` di `.gitignore`; `.env.example` di-commit; cookie flags aman | `config.py`, `.env.example` |
| 5 | Deploy cloud (Render/PythonAnywhere) HTTPS | `render.yaml` + gunicorn di requirements; gunicorn teruji lokal; langkah deploy Bagian 16 | `render.yaml` |

Sesuai instruksi penutup soal: dikerjakan **secara mandiri** — kesamaan kode antarmahasiswa
menyebabkan **nilai dibagi 2**.

---

## 20. Catatan Pembelajaran

- **Autentikasi ≠ otorisasi**: login mengenali *siapa* (401 saat gagal), otorisasi
  menentukan *boleh apa* (403 saat ditolak) — urutannya autentikasi dulu.
- **Hash, bukan plaintext**: yang tersimpan hanya hash scrypt + salt; verifikasi memakai
  `check_password_hash()`, bukan perbandingan string.
- **`session.clear()` sebelum menulis session baru** mencegah *session fixation* —
  praktik kecil yang murah namun menaikkan keamanan.
- **Pesan gagal generik** ("Username atau password salah") tidak membocorkan apakah
  username terdaftar — mempersulit enumerasi akun.
- **Menyembunyikan menu bukan keamanan**: mahasiswa yang tahu URL `/admin` tetap ditolak
  403 karena pengecekan ada di decorator server-side.
- **CSRF hanya untuk cookie**: API Bearer diberi `@csrf.exempt` karena token dikirim
  eksplisit lewat header, bukan cookie yang terkirim otomatis.
- **Payload JWT bisa dibaca siapa pun** (hanya Base64URL): simpan `role`, bukan data
  sensitif; keamanannya ada pada SIGNATURE yang dipasang `JWT_SECRET_KEY`.
- **`SESSION_COOKIE_SECURE` harus 0 di localhost** (http) dan 1 di production (HTTPS) —
  kalau tidak, cookie Secure tidak dikirim browser dan login "tidak jalan" di lokal.
- **Decorators + `@wraps`** merapikan pengecekan berulang; lupa `@wraps` merusak
  `url_for` karena nama endpoint berubah.
- **55 uji otomatis + smoke test Gunicorn** memberi keyakinan perubahan keamanan tidak
  merusak fitur lama (form Tugas 7, interaksi jQuery Tugas 2 tetap jalan).
- **Rantai validator berhenti di error pertama** (`sks=0` gagal di `DataRequired`)
  — pola yang sama berlaku di `LoginForm`.
- Data masih berupa **list Python** (pertemuan 14: database/model User); kini aplikasi
  sudah memiliki fondasi login yang database nantinya tinggal menggantikan `PENGGUNA`.

---

© 2026 — Dafi Deo Ananda Nurrokhim · NBI 1482500040 · PSBW / FTEIC / Untag Surabaya
#   f l a s k - p r o f i l - m a h a s i s w a - D e p l o y m e n t  
 