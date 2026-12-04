import os
from datetime import timedelta

from dotenv import load_dotenv

load_dotenv()  # baca file .env bila ada; di server production file ini tidak ada


class Config:

    # Kunci penanda tangan cookie session (session login + flash message).
    # Wajib ada, harus panjang dan acak — jangan pakai nilai sederhana.
    SECRET_KEY = os.environ.get("SECRET_KEY")

    # Kunci penanda tangan token JWT (berbeda dari SECRET_KEY, sesuai materi:
    # "Gunakan kunci JWT_SECRET_KEY yang panjang dan acak").
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY")

    # Token access dibuat kedaluwarsa dalam 1 jam (praktik aman: masa
    # berlaku singkat, client perlu login ulang setelah itu).
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)

    # --- Praktik keamanan cookie session (materi Pertemuan 13) ---
    # HTTPONLY : cookie session tidak bisa dibaca JavaScript (anti XSS)
    SESSION_COOKIE_HTTPONLY = True
    # SAMESITE : cookie tidak dikirim pada request lintas situs
    SESSION_COOKIE_SAMESITE = "Lax"
    # SECURE   : cookie hanya dikirim lewat HTTPS. Diaktifkan DI PRODUCTION
    #            lewat env var SESSION_COOKIE_SECURE=1 (Render sudah HTTPS).
    #            Dibiarkan 0 saat lokal karena localhost memakai http:// —
    #            cookie Secure tidak akan dikirim browser di http.
    SESSION_COOKIE_SECURE = os.environ.get("SESSION_COOKIE_SECURE", "0") == "1"
