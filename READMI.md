# Preloved Scraper & Monitoring Dashboard

Tools scraping berbasis Python untuk mengambil data daftar barang *second* dari platform **Preloved** dan menampilkannya ke dalam dashboard interaktif yang dilengkapi sistem autentikasi login.

## Latar Belakang & Tujuan
Platform jual beli barang bekas memiliki dinamika harga dan ketersediaan produk yang cepat berubah. Proyek ini dibuat untuk mengotomatisasi pengumpulan data produk (nama barang, harga, penjual, deskripsi, dan URL) ke dalam database lokal agar mudah dipantau dan dianalisis melalui dashboard.

## Struktur File
- `scraper.py`: Skrip utama pengambilan data dinamis menggunakan Selenium.
- `database.py`: Pengelolaan penyimpanan data menggunakan SQLite (`preloved_data.db`).
- `auth.py`: Sistem verifikasi login dan keamanan sesi pengguna.
- `app.py`: Antarmuka dashboard berbasis Streamlit.

## Cara Instalasi & Menjalankan
1. Instal seluruh library yang diperlukan:
   ```bash
   pip install -r requirements.txt
