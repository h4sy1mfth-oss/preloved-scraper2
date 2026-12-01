import hashlib
import streamlit as st

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Daftar akun yang diizinkan masuk ke dashboard
USERS_DB = {
    "admin": {
        "nama": "Administrator Kelompok",
        "password": hash_password("admin123")
    },
    "dosen": {
        "nama": "Dosen Penguji",
        "password": hash_password("preloved2026")
    }
}

def verifikasi_login(username, password):
    if username in USERS_DB:
        if USERS_DB[username]["password"] == hash_password(password):
            return True, USERS_DB[username]["nama"]
    return False, None

def tampilkan_halaman_login():
    st.markdown("## Login Dashboard Scraping Preloved")
    st.write("Silakan masuk menggunakan akun kelompok atau akun penguji.")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Masuk")

        if submit:
            valid, nama_user = verifikasi_login(username, password)
            if valid:
                st.session_state["logged_in"] = True
                st.session_state["username"] = username
                st.session_state["nama_user"] = nama_user
                st.rerun()
            else:
                st.error("Username atau password salah!")
