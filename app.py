import streamlit as st
from auth import tampilkan_halaman_login
from database import ambil_semua_data, hapus_semua_data
from scraper import jalankan_scraping

st.set_page_config(page_title="Dashboard Scraping Preloved", layout="wide")

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

def tampilkan_dashboard():
    # Sidebar Profil & Navigasi
    st.sidebar.title("Navigasi Dashboard")
    st.sidebar.success(f"Login sebagai: {st.session_state.get('nama_user', 'User')}")
    
    if st.sidebar.button("Logout"):
        st.session_state["logged_in"] = False
        st.rerun()

    st.title("Dashboard Monitoring Data Barang Second - Preloved")

    # Bagian Kontrol Scraping
    with st.expander("Jalankan Scraping Data Baru", expanded=True):
        col_url, col_scroll = st.columns([3, 1])
        with col_url:
            target_url = st.text_input("URL Target Preloved", value="https://www.preloved.co.uk/classifieds/all")
        with col_scroll:
            jumlah_scroll = st.number_input("Jumlah Scroll", min_value=1, max_value=15, value=3)

        if st.button("Mulai Scraping Sekarang", type="primary"):
            with st.spinner("Membuka browser dan mengambil data dinamis..."):
                total_ditemukan, data_baru = jalankan_scraping(target_url, jumlah_scroll)
                st.success(f"Scraping selesai! Ditemukan {total_ditemukan} item ({data_baru} data baru tersimpan).")

    # Ambil Data dari SQLite
    df = ambil_semua_data()

    # Ringkasan Metrik
    st.divider()
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Produk Tersimpan", len(df))
    col2.metric("Jumlah Penjual Unik", df["penjual"].nunique() if not df.empty else 0)
    col3.metric("Update Terakhir", str(df["tanggal_scraping"].iloc[0])[:16] if not df.empty else "-")

    # Filter Pencarian & Tabel Data
    st.subheader("Hasil Data Scraping")
    kata_kunci = st.text_input("Cari nama produk atau penjual:")
    if kata_kunci and not df.empty:
        df = df[
            df["nama_produk"].str.contains(kata_kunci, case=False, na=False) |
            df["penjual"].str.contains(kata_kunci, case=False, na=False)
        ]

    st.dataframe(df, use_container_width=True)

    # Tombol Unduh CSV & Hapus Data
    col_dl, col_del = st.columns([1, 5])
    with col_dl:
        csv_data = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download CSV",
            data=csv_data,
            file_name="data_scraping_preloved.csv",
            mime="text/csv"
        )
    with col_del:
        if st.button("Kosongkan Database"):
            hapus_semua_data()
            st.warning("Semua data di database telah dihapus.")
            st.rerun()

if st.session_state["logged_in"]:
    tampilkan_dashboard()
else:
    tampilkan_halaman_login()
