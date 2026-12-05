import os
from datetime import timedelta
from functools import wraps

from flask import (
    Flask, abort, flash, jsonify, redirect, render_template,
    request, session, url_for,
)
from flask_jwt_extended import (
    JWTManager, create_access_token, get_jwt, get_jwt_identity, jwt_required,
)
from flask_wtf import CSRFProtect
from werkzeug.security import check_password_hash, generate_password_hash

from config import Config
from forms import KontakForm, LoginForm, MatakuliahForm

app = Flask(__name__)

app.config.from_object(Config)
csrf = CSRFProtect(app)
jwt = JWTManager(app)


# DATA (list Python — sementara, diganti database di pertemuan 14)

profil = {
    "nama": "Dafi Deo Ananda Nurrokhim",
    "nbi": "1482500040",
    "prodi": "S1 Sistem dan Teknologi Informasi",
    "fakultas": "Fakultas Teknologi Elektro dan Informatika Cerdas (FTEIC)",
    "kampus": "Universitas 17 Agustus 1945 Surabaya",
    "ipk": 3.42,
    "predikat": "Sangat Memuaskan",
}

data_matakuliah = [
    {"kode": "14823372", "nama": "STATISTIKA DAN PROBABILITAS",              "sks": 2, "nilai": "AB", "bobot": 3.50},
    {"kode": "SIF102",   "nama": "PEMROGRAMAN BERORIENTASI OBJEK",           "sks": 4, "nilai": "A",  "bobot": 4.00},
    {"kode": "SIF103",   "nama": "INTERAKSI MANUSIA KOMPUTER",               "sks": 3, "nilai": "AB", "bobot": 3.50},
    {"kode": "SIF104",   "nama": "ALGORITMA DAN STRUKTUR DATA",             "sks": 3, "nilai": "AB", "bobot": 3.50},
    {"kode": "SIF105",   "nama": "TEKNOLOGI INFORMASI DAN APLIKASI BISNIS BERKEMBANG", "sks": 3, "nilai": "AB", "bobot": 3.50},
    {"kode": "SIF106",   "nama": "SISTEM BASIS DATA",                        "sks": 2, "nilai": "B",  "bobot": 3.00},
    {"kode": "SIF106",   "nama": "ARSITEKTUR DAN ORGANISASI KOMPUTER",       "sks": 3, "nilai": "AB", "bobot": 3.50},
]

data_semester = [
    {"semester": "Semester 1", "sks": 18, "ip": 3.31, "ipk": 3.31},
    {"semester": "Semester 2", "sks": 20, "ip": 3.53, "ipk": 3.42},
    {"semester": "Semester 3", "sks": 23, "ip": None,  "ipk": 3.42},  # sedang berjalan
]

# bobot setiap nilai huruf (untuk form tambah matakuliah, Tugas 7)
BOBOT_NILAI = {
    "A": 4.00, "AB": 3.50, "B": 3.00, "BC": 2.50,
    "C": 2.00, "D": 1.00, "E": 0.00,
}


# PENGGUNA & PERAN (TUGAS INDIVIDU 8)

PENGGUNA = {
    "admin": {
        "nama": "Administrator SISTEKIN",
        "password": generate_password_hash("admin123"),
        "role": "admin",
    },
    "dafi": {
        "nama": "Dafi Deo Ananda Nurrokhim",
        "password": generate_password_hash("dafi1234"),
        "role": "dafi",
    },
}


#  FUNGSI BANTU (pengolahan list Python)

def hitung_total_sks(daftar):
    """Menjumlahkan seluruh SKS dengan perulangan for."""
    total = 0
    for mk in daftar:
        total += mk["sks"]
    return total


def hitung_ip(daftar):
    """Menghitung IP = total (bobot x SKS) dibagi total SKS."""
    total_poin = 0
    for mk in daftar:
        total_poin += mk["bobot"] * mk["sks"]
    return total_poin / hitung_total_sks(daftar)


def hitung_statistik():
    """Menyusun data stat card dashboard langsung dari list Python."""
    total_sks = hitung_total_sks(data_matakuliah)
    ip_semester = hitung_ip(data_matakuliah)
    ipk_terakhir = data_semester[-1]["ipk"]  # ambil IPK terakhir dari list semester

    return [
        {"label": "Matakuliah",      "nilai": len(data_matakuliah), "ikon": "bi-journal-bookmark-fill", "warna": "primary"},
        {"label": "Total SKS",       "nilai": total_sks,            "ikon": "bi-clock-history",         "warna": "success"},
        {"label": "IP Semester Ini", "nilai": "{:.2f}".format(ip_semester), "ikon": "bi-graph-up-arrow", "warna": "info"},
        {"label": "IPK Kumulatif",   "nilai": "{:.2f}".format(ipk_terakhir), "ikon": "bi-award-fill",    "warna": "warning"},
    ]


# DECORATOR AUTENTIKASI & OTORISASI (TUGAS INDIVIDU 8)

def login_required(f):
    """AUTENTIKASI: route hanya untuk yang sudah login.

    Deteksinya dari session: bila kunci "username" belum ada di session,
    user diarahkan ke halaman /login dengan pesan peringatan.
    @wraps menjaga nama fungsi asli (penting agar url_for tetap bekerja).
    """
    @wraps(f)
    def pembungkus(*args, **kwargs):
        if "username" not in session:
            flash("Silakan login terlebih dahulu untuk membuka halaman ini.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return pembungkus


def role_required(*roles):
    """OTORISASI (RBAC): route hanya untuk peran tertentu.

    Dipasang DI BAWAH login_required (login dulu dicek, baru peran).
    Bila session['role'] tidak masuk daftar roles, request dihentikan
    dengan abort(403) — pengecekan dilakukan DI SERVER, bukan sekadar
    menyembunyikan menu di template.
    """
    def decorator(f):
        @wraps(f)
        def pembungkus(*args, **kwargs):
            if session.get("role") not in roles:
                abort(403)
            return f(*args, **kwargs)
        return pembungkus
    return decorator


# ROUTE

@app.route("/")
@login_required
def index():
    """Halaman beranda: hero + kartu profil.

    Tugas 8: halaman ini memuat data akademik sehingga dilindungi
    login_required — tamu yang membuka / diarahkan ke /login.
    """
    return render_template("index.html", profil=profil)


@app.route("/nilai")
@login_required
def nilai():
    """Halaman nilai matakuliah: tabel interaktif (render oleh JavaScript)."""
    return render_template("nilai.html")


@app.route("/ipk")
@login_required
def ipk():
    """Halaman IPK: kartu IPK + rekap semester (dirender JavaScript)."""
    return render_template("ipk.html", profil=profil)


# ---- TUGAS INDIVIDU 7: FORM DAN SUBMIT DATA DENGAN FLASK-WTF ----

@app.route("/kontak", methods=["GET", "POST"])
def kontak():
    """Form kontak publik (KontakForm).

    Halaman ini sengaja TIDAK dilindungi login: tujuannya memudahkan
    pengunjung (termasuk tamu yang belum login) menghubungi mahasiswa,
    jadi menjadi contoh halaman PUBLIK di samping halaman berproteksi.
    """
    form = KontakForm()
    if form.validate_on_submit():  # POST + semua validator lolos + token CSRF valid
        flash(
            "Terima kasih {}, pesanmu berhasil dikirim! "
            "Balasan akan dikirim ke {}.".format(form.nama.data, form.email.data),
            "success",
        )
        return redirect(url_for("kontak"))  # pola Post/Redirect/Get (PRG)
    return render_template("kontak.html", profil=profil, form=form)


# ---- TUGAS INDIVIDU 8: LOGIN & LOGOUT BERBASIS SESSION ----

@app.route("/login", methods=["GET", "POST"])
def login():
    """Halaman login (GET menampilkan form, POST memproses).

    Alur sesuai materi Pertemuan 13:
      1. Cari username di dictionary PENGGUNA.
      2. Cocokkan password dengan check_password_hash() terhadap hash.
      3. Bila cocok: session.clear() lalu simpan identitas + role di session.
      4. Redirect sesuai peran: admin -> dashboard admin, mahasiswa -> beranda.
    Pesan gagal SELALU sama ("Username atau password salah") — tidak
    membocorkan apakah username terdaftar atau password yang salah.
    """
    form = LoginForm()
    if form.validate_on_submit():  # POST + validator lolos + token CSRF valid
        pengguna = PENGGUNA.get(form.username.data)
        if pengguna and check_password_hash(pengguna["password"], form.password.data):
            session.clear()  # buang session lama untuk mencegah session fixation
            session["username"] = form.username.data
            session["nama"] = pengguna["nama"]
            session["role"] = pengguna["role"]
            flash("Login berhasil. Selamat datang, {}!".format(pengguna["nama"]), "success")
            if pengguna["role"] == "admin":
                return redirect(url_for("admin_dashboard"))
            return redirect(url_for("index"))
        # username tidak ditemukan ATAU password salah -> pesan yang sama
        flash("Username atau password salah.", "danger")
    return render_template("login.html", form=form)


@app.route("/logout")
def logout():
    """Logout: hapus seluruh isi session lalu arahkan ke halaman login."""
    session.clear()
    flash("Anda telah keluar dari sistem.", "info")
    return redirect(url_for("login"))


@app.route("/admin", methods=["GET", "POST"])
@login_required
@role_required("admin")
def admin_dashboard():
    """Dashboard admin: sidebar + stat card + tabel data + form tambah
    matakuliah (Tugas 7) + daftar pengguna sistem (Tugas 8).

    Tugas 8: route ini kini dilindungi DUA decorator — login_required
    (harus login) dan role_required("admin") (harus berperan admin).
    Mahasiswa yang login tetap ditolak dengan 403 Forbidden.
    """
    form = MatakuliahForm()
    if form.validate_on_submit():
        data_matakuliah.append({
            "kode": form.kode.data.upper(),
            "nama": form.nama.data.upper(),
            "sks": form.sks.data,
            "nilai": form.nilai.data,
            "bobot": BOBOT_NILAI[form.nilai.data],
        })
        flash(
            "Matakuliah {} - {} ({} SKS, nilai {}) berhasil ditambahkan!".format(
                form.kode.data.upper(), form.nama.data.upper(),
                form.sks.data, form.nilai.data,
            ),
            "success",
        )
        return redirect(url_for("admin_dashboard"))  # pola PRG
    return render_template(
        "admin/dashboard.html",
        profil=profil,
        statistik=hitung_statistik(),
        matakuliah=data_matakuliah,
        pengguna=PENGGUNA,  # Tugas 8: daftar user + role untuk kartu RBAC
        form=form,
    )


# API DENGAN TOKEN JWT (TUGAS INDIVIDU 8)

@app.post("/api/login")
@csrf.exempt  # API berbasis token Bearer tidak memakai cookie session, jadi uji CSRF (cookie) tidak berlaku
def api_login():
    """Verifikasi JSON username+password, balas access_token JWT.

    Role disisipkan sebagai additional_claims sehingga terbaca di
    payload token (get_jwt) — dipakai endpoint admin di bawah.
    """
    data = request.get_json(silent=True) or {}
    pengguna = PENGGUNA.get(data.get("username", ""))
    if not pengguna or not check_password_hash(
            pengguna["password"], data.get("password", "")):
        return jsonify(pesan="Login gagal"), 401
    token = create_access_token(
        identity=data["username"],
        additional_claims={"role": pengguna["role"]},
    )
    return jsonify(access_token=token, token_type="Bearer", role=pengguna["role"])


@app.get("/api/profil")
@jwt_required()  # tanpa / dengan token salah atau kedaluwarsa -> 401/422
def api_profil():
    """Endpoint API dilindungi token JWT: mengembalikan data profil."""
    return jsonify(username=get_jwt_identity(), profil=profil)


@app.get("/api/nilai")
@jwt_required()
def api_nilai():
    """Endpoint API dilindungi token JWT: data matakuliah + total SKS."""
    return jsonify(
        username=get_jwt_identity(),
        total_sks=hitung_total_sks(data_matakuliah),
        matakuliah=data_matakuliah,
    )


@app.get("/api/admin/statistik")
@jwt_required()
def api_admin_statistik():
    """OTORISASI di sisi API: hanya token dengan claim role=admin.

    Token mahasiswa valid (lolos @jwt_required) tetap ditolak 403 —
    pembuktian bahwa otorisasi dicek dari payload JWT di server.
    """
    if get_jwt().get("role") != "admin":
        return jsonify(pesan="Endpoint ini khusus peran admin"), 403
    return jsonify(username=get_jwt_identity(), statistik=hitung_statistik())


# ERROR HANDLER (TUGAS INDIVIDU 8)

@app.errorhandler(403)
def larang_403(e):
    """Dipanggil role_required bila peran tidak sesuai (Forbidden)."""
    return render_template("errors/403.html", profil=profil), 403


@app.errorhandler(404)
def tidak_ada_404(e):
    """URL tidak dikenal (Not Found)."""
    return render_template("errors/404.html", profil=profil), 404


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=os.environ.get("FLASK_DEBUG") == "1",
    )
