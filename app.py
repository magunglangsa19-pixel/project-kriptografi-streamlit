import streamlit as st
from cryptography.fernet import Fernet
import os

# ===============================
# LOAD / BUAT KEY OTOMATIS
# ===============================
KEY_FILE = "key.key"

if not os.path.exists(KEY_FILE):
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
else:
    with open(KEY_FILE, "rb") as f:
        key = f.read()

fernet = Fernet(key)

# ===============================
# FUNGSI
# ===============================
def encrypt_message(message):
    return fernet.encrypt(message.encode()).decode()

def decrypt_message(message):
    return fernet.decrypt(message.encode()).decode()

# ===============================
# STREAMLIT UI
# ===============================
st.set_page_config(page_title="Project Kriptografi", page_icon="🔐")

st.title("🔐 Project Kriptografi")
st.write("Aplikasi Enkripsi dan Dekripsi Pesan menggunakan **Fernet (AES)**")

pesan = st.text_area("Masukkan Pesan")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔒 Enkripsi"):
        if pesan.strip() == "":
            st.warning("Pesan tidak boleh kosong!")
        else:
            hasil = encrypt_message(pesan)
            st.success("Hasil Enkripsi")
            st.code(hasil)

with col2:
    if st.button("🔓 Dekripsi"):
        if pesan.strip() == "":
            st.warning("Pesan tidak boleh kosong!")
        else:
            try:
                hasil = decrypt_message(pesan)
                st.success("Hasil Dekripsi")
                st.code(hasil)
            except:
                st.error("Pesan tidak valid atau key salah!")
