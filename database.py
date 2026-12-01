
import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "preloved_data.db")

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produk (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_produk TEXT,
            harga TEXT,
            penjual TEXT,
            deskripsi TEXT,
            url TEXT UNIQUE,
            tanggal_scraping TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def simpan_data(data_list):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    berhasil = 0
    for item in data_list:
        try:
            cursor.execute("""
                INSERT OR IGNORE INTO produk (nama_produk, harga, penjual, deskripsi, url)
                VALUES (?, ?, ?, ?, ?)
            """, (
                item.get("nama_produk", "-"),
                item.get("harga", "-"),
                item.get("penjual", "-"),
                item.get("deskripsi", "-"),
                item.get("url", "")
            ))
            if cursor.rowcount > 0:
                berhasil += 1
        except Exception:
            continue
    conn.commit()
    conn.close()
    return berhasil

def ambil_semua_data():
    init_db()
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM produk ORDER BY id DESC", conn)
    conn.close()
    return df

def hapus_semua_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produk")
    conn.commit()
    conn.close()
