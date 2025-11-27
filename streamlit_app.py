import streamlit as st
import math

st.set_page_config(page_title="Kalkulator Luas & Volume Bangun Ruang", layout="wide")

# --- UI HEADER ---
st.title("📐 Kalkulator Bangun Ruang Serbaguna")
st.write("Aplikasi sederhana untuk menghitung **luas permukaan** dan **volume** berbagai bangun ruang.")

# --- PILIH BANGUN RUANG ---
opsi = [
    "Kubus",
    "Balok",
    "Bola",
    "Tabung",
    "Kerucut",
    "Limas Segitiga",
    "Limas Persegi"
]

pilihan = st.selectbox("Pilih Bangun Ruang:", opsi)

st.divider()

# --- PERHITUNGAN ---
def hitung_kubus(s):
    luas = 6 * s * s
    volume = s ** 3
    return luas, volume

def hitung_balok(p, l, t):
    luas = 2 * (p*l + p*t + l*t)
    volume = p * l * t
    return luas, volume

def hitung_bola(r):
    luas = 4 * math.pi * r*r
    volume = (4/3) * math.pi * r**3
    return luas, volume

def hitung_tabung(r, t):
    luas = 2 * math.pi * r * (r + t)
    volume = math.pi * r*r * t
    return luas, volume

def hitung_kerucut(r, t):
    s = math.sqrt(r*r + t*t)
    luas = math.pi * r * (r + s)
    volume = (1/3) * math.pi * r*r * t
    return luas, volume

def hitung_limas_segitiga(a, t_alas, t):
    luas_alas = 0.5 * a * t_alas
    volume = (1/3) * luas_alas * t
    return None, volume  # luas permukaan kompleks, opsional

def hitung_limas_persegi(s, t):
    luas = s*s + 2*s*math.sqrt((s/2)**2 + t**2)
    volume = (1/3) * s*s * t
    return luas, volume

# --- INPUT DINAMIS ---
st.subheader(f"Input untuk {pilihan}")
col1, col2 = st.columns(2)

if pilihan == "Kubus":
    s = col1.number_input("Sisi (s)", min_value=0.0)
    if s > 0:
        L, V = hitung_kubus(s)

elif pilihan == "Balok":
    p = col1.number_input("Panjang (p)", min_value=0.0)
    l = col1.number_input("Lebar (l)", min_value=0.0)
    t = col1.number_input("Tinggi (t)", min_value=0.0)
    if p > 0 and l > 0 and t > 0:
        L, V = hitung_balok(p, l, t)

elif pilihan == "Bola":
    r = col1.number_input("Jari-jari (r)", min_value=0.0)
    if r > 0:
        L, V = hitung_bola(r)

elif pilihan == "Tabung":
    r = col1.number_input("Jari-jari (r)", min_value=0.0)
    t = col1.number_input("Tinggi (t)", min_value=0.0)
    if r > 0 and t > 0:
        L, V = hitung_tabung(r, t)

elif pilihan == "Kerucut":
    r = col1.number_input("Jari-jari (r)", min_value=0.0)
    t = col1.number_input("Tinggi (t)", min_value=0.0)
    if r > 0 and t > 0:
        L, V = hitung_kerucut(r, t)

elif pilihan == "Limas Segitiga":
    a = col1.number_input("Alas Segitiga (a)", min_value=0.0)
    t_alas = col1.number_input("Tinggi Segitiga Alas", min_value=0.0)
    t = col1.number_input("Tinggi Limas", min_value=0.0)
    if a > 0 and t > 0 and t_alas > 0:
        L, V = hitung_limas_segitiga(a, t_alas, t)

elif pilihan == "Limas Persegi":
    s = col1.number_input("Sisi Alas (s)", min_value=0.0)
    t = col1.number_input("Tinggi Limas (t)", min_value=0.0)
    if s > 0 and t > 0:
        L, V = hitung_limas_persegi(s, t)

# --- OUTPUT ---
st.subheader("Hasil Perhitungan")
st.info("Masukkan nilai positif untuk melihat hasil.")

if 'L' in locals() and 'V' in locals():
    colA, colB = st.columns(2)
    with colA:
        if L is not None:
            st.metric("Luas Permukaan", f"{L:.2f}")
        else:
            st.write("Luas permukaan model ini kompleks, hanya volume ditampilkan.")
    with colB:
        st.metric("Volume", f"{V:.2f}")
