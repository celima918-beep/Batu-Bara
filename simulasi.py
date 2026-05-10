import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Konfigurasi Halaman
st.set_page_config(page_title="PBL - Analisis Intertemporal Batu Bara", layout="wide")

# --- SIDEBAR: INPUT DATA (METODOLOGI BAB III) ---
st.sidebar.header("📁 Input Data & Parameter (Metodologi)")
r = st.sidebar.slider("Tingkat Bunga / Suku Bunga Acuan (r)", 0.01, 0.15, 0.05)
biaya_ekstraksi = st.sidebar.number_input("Biaya Ekstraksi Awal ($/Ton)", value=50)
harga_awal = st.sidebar.number_input("Harga Pasar Saat Ini ($/Ton)", value=100)
estimasi_sumber_daya = st.sidebar.number_input("Total Resources (Juta Ton)", value=1000)

# --- MENU UTAMA (SISTEMATIKA BAB) ---
menu = st.radio("Pilih Bab Penelitian:", ["Pendahuluan", "Landasan Teori", "Simulasi & Analisis (Bab IV)", "Kesimpulan & Kebijakan"])

# ==========================================
# BAB I & II: FILOSOFI & TEORI
# ==========================================
if menu == "Pendahuluan":
    st.header("BAB I: PENDAHULUAN")
    st.subheader("1.1 Latar Belakang: Perspektif George Santayana")
    st.write("""
    Batu bara bukan sekadar benda mati di dalam tanah. Berdasarkan *The Sense of Beauty*, nilai batu bara muncul 
    karena preferensi manusia akan energi. Terjadi pertukaran nilai: Mengambilnya sekarang demi ekonomi 
    jangka pendek, atau menyimpannya untuk masa depan?
    """)
    st.info("Urgensi: Bagaimana kita mengelola ekstraksi sebelum sumber daya ini habis atau tidak lagi berharga?")

elif menu == "Landasan Teori":
    st.header("BAB II: TINJAUAN PUSTAKA")
    st.latex(r"dP/dt = rP")
    st.write("""
    **Aturan Hotelling:** Harga bersih sumber daya harus tumbuh setara dengan tingkat bunga (r). 
    Jika harga naik lebih lambat dari (r), produsen akan 'race to extract' (menguras habis sekarang).
    """)
    st.markdown("---")
    st.subheader("2.2 Taksonomi Cadangan (McKelvey Box)")
    st.write("Hubungan antara *Resources* (total) dan *Reserves* (yang layak ditambang) bersifat dinamis terhadap harga.")

# ==========================================
# BAB IV: HASIL DAN PEMBAHASAN (INTI KODING)
# ==========================================
elif menu == "Simulasi & Analisis (Bab IV)":
    st.header("BAB IV: HASIL DAN PEMBAHASAN")
    
    tab1, tab2, tab3 = st.tabs(["Analisis Cadangan", "Uji Hotelling", "Green Paradox"])

    with tab1:
        st.subheader("4.1 Pergeseran Resource ke Reserve")
        # Simulasi: Jika harga naik, cadangan (reserve) bertambah
        harga_range = np.linspace(50, 200, 20)
        reserves = [min(estimasi_sumber_daya, (h - biaya_ekstraksi) * 5) for h in harga_range]
        df_res = pd.DataFrame({"Harga": harga_range, "Reserves (Juta Ton)": reserves})
        fig1 = px.area(df_res, x="Harga", y="Reserves (Juta Ton)", title="Dinamika Cadangan vs Harga")
        st.plotly_chart(fig1)
        st.write("Grafik ini menunjukkan bagaimana inovasi teknis dan harga pasar menggeser spektrum cadangan.")

    with tab2:
        st.subheader("4.2 Evaluasi Efisiensi Intertemporal (Jalur Hotelling)")
        durasi = 20
        waktu = np.arange(durasi)
        jalur_hotelling = [harga_awal * (1 + r)**t for t in waktu]
        # Realita (Simulasi penyimpangan karena substitusi)
        jalur_riil = [harga_awal * (1 + (r*0.6))**t + np.random.normal(0, 5) for t in waktu]
        
        df_hot = pd.DataFrame({"Tahun": waktu, "Teori Hotelling": jalur_hotelling, "Realitas Pasar": jalur_riil})
        fig2 = px.line(df_hot, x="Tahun", y=["Teori Hotelling", "Realitas Pasar"], title="Uji Efisiensi Jalur Ekstraksi")
        st.plotly_chart(fig2)
        st.write("**Kritik:** Realitas menyimpang dari teori karena adanya energi substitusi (Renewable) yang menekan harga.")

    with tab3:
        st.subheader("4.3 Fenomena Green Paradox")
        skenario = st.selectbox("Skenario Kebijakan:", ["Tanpa Regulasi", "Pengumuman Pajak Karbon di Masa Depan"])
        
        if skenario == "Pengumuman Pajak Karbon di Masa Depan":
            st.warning("⚠️ TERDETEKSI: Produsen mempercepat ekstraksi hari ini untuk menghindari kerugian pajak di masa depan!")
            produksi = [15, 25, 35, 20, 5] # Produksi melonjak di awal
        else:
            produksi = [20, 20, 18, 15, 10] # Produksi stabil
        
        df_gp = pd.DataFrame({"Tahun": [1, 2, 3, 4, 5], "Produksi": produksi})
        st.bar_chart(df_gp, x="Tahun", y="Produksi")

# ==========================================
# BAB V: KESIMPULAN
# ==========================================
else:
    st.header("BAB V: KESIMPULAN & REKOMENDASI")
    st.subheader("5.2 Strategic Policy")
    st.success("""
    1. **Pajak Karbon Bertahap:** Untuk menghindari Green Paradox, pajak jangan diumumkan jauh-jauh hari tanpa mitigasi.
    2. **Investasi Teknologi:** Mengarahkan nilai ekonomi batu bara saat ini untuk transisi ke energi terbarukan.
    """)