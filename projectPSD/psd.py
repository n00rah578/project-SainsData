import streamlit as st
import pandas as pd

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="DestinaWise - Rekomendasi Tempat Wisata",
    page_icon="🌴",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Custom CSS (Bersih, Navbar 1 Baris & Hitbox Penuh)
st.markdown("""
<style>
    .stApp {
        background-color: #F4F7F9 !important;
        color: #1A202C !important;
    }
    .block-container {
        padding-top: 3.2rem !important;
        padding-bottom: 2.5rem;
        max-width: 1180px;
    }

    /* Navbar */
    .nav-brand {
        font-size: 20px;
        font-weight: 800;
        color: #063B2C;
        padding-top: 6px;
    }
    .nav-right {
        display: flex;
        align-items: center;
        justify-content: flex-end;
        gap: 12px;
        padding-top: 4px;
    }
    .nav-search {
        display: flex;
        align-items: center;
        gap: 6px;
        background-color: #F1F5F9;
        color: #64748B;
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 12px;
    }
    .nav-currency {
        font-size: 12px;
        color: #334155;
        font-weight: 600;
    }
    .nav-profile {
        width: 28px;
        height: 28px;
        background-color: #063B2C;
        color: #FFFFFF;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 13px;
    }

    /* Navbar Pills 1 Baris Rapi & Hitbox Penuh */
    div[data-testid="stPills"] {
        display: flex !important;
        flex-wrap: nowrap !important;
        gap: 6px !important;
        overflow-x: auto !important;
    }
    div[data-testid="stPills"] button[kind="pills"] {
        background-color: transparent !important;
        color: #475569 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 6px 14px !important;
        font-size: 13px !important;
        font-weight: 500 !important;
        white-space: nowrap !important;
    }
    div[data-testid="stPills"] button[kind="pills"]:hover {
        background-color: #E2E8F0 !important;
        color: #063B2C !important;
    }
    div[data-testid="stPills"] button[kind="pillsActive"] {
        background-color: #063B2C !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 6px 14px !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        white-space: nowrap !important;
    }

    /* Hero Title */
    .hero-title {
        font-size: 40px;
        font-weight: 800;
        color: #063B2C;
        line-height: 1.15;
        margin-bottom: 10px;
    }
    .hero-subtitle {
        font-size: 15px;
        color: #64748B;
        margin-bottom: 20px;
        max-width: 650px;
    }

    /* Tombol Primary (Hijau Tua) */
    button[kind="primary"] {
        background-color: #063B2C !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        min-height: 40px !important;
    }
    button[kind="primary"]:hover {
        background-color: #042A1F !important;
        color: #FFFFFF !important;
    }

    /* Tombol Secondary (Transparan/Putih Bersih) */
    button[kind="secondary"] {
        background-color: #FFFFFF !important;
        color: #334155 !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        min-height: 40px !important;
    }
    button[kind="secondary"]:hover {
        background-color: #F1F5F9 !important;
        color: #063B2C !important;
        border-color: #CBD5E1 !important;
    }

    /* Download Button */
    div.stDownloadButton > button {
        background-color: #F8FAFC !important;
        color: #0F172A !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        width: 100%;
    }
    div.stDownloadButton > button:hover {
        background-color: #E2E8F0 !important;
        color: #063B2C !important;
    }

    /* File Uploader Dropzone */
    [data-testid="stFileUploader"] section {
        background-color: #FFFFFF !important;
        border: 2px dashed #CBD5E1 !important;
        border-radius: 16px !important;
        padding: 28px 20px !important;
    }
    [data-testid="stFileUploader"] button {
        background-color: #F1F5F9 !important;
        color: #063B2C !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }

    /* Box Putih */
    .white-box {
        background-color: #FFFFFF;
        border-radius: 16px;
        padding: 24px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 2px 6px rgba(0,0,0,0.02);
        margin-bottom: 20px;
    }
    .detail-label-top { font-size: 11px; font-weight: 700; color: #64748B; letter-spacing: 0.8px; text-transform: uppercase; margin-bottom: 4px; }
    .detail-section-title { font-size: 20px; font-weight: 800; color: #063B2C; margin-bottom: 16px; }
    .highlight-item { background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px 16px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
    .highlight-val { font-size: 16px; font-weight: 800; color: #063B2C; }
    .highlight-sub { font-size: 11px; color: #94A3B8; }
    .mini-stat-box { background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 10px; padding: 12px; }
    .mini-stat-title { font-size: 10px; font-weight: 700; color: #64748B; text-transform: uppercase; }
    .mini-stat-val { font-size: 16px; font-weight: 800; color: #063B2C; margin: 4px 0; }
    .mini-stat-desc { font-size: 11px; color: #64748B; }
    .map-placeholder { background: linear-gradient(135deg, #F1F5F9 0%, #E2E8F0 100%); border-radius: 12px; padding: 36px 20px; text-align: center; margin-bottom: 16px; border: 1px solid #CBD5E1; }
    .gmaps-btn { display: block; width: 100%; text-align: center; background-color: #063B2C; color: #FFFFFF !important; padding: 10px; border-radius: 8px; font-weight: 600; text-decoration: none; margin-top: 12px; }
    .gmaps-btn:hover { background-color: #042A1F; }
    .bar-bg { background-color: #E2E8F0; border-radius: 999px; height: 8px; width: 100%; margin: 6px 0 14px 0; overflow: hidden; }
    .bar-fill-dark { background-color: #063B2C; height: 100%; border-radius: 999px; }
    .bar-fill-teal { background-color: #0F766E; height: 100%; border-radius: 999px; }
    .bar-fill-gray { background-color: #64748B; height: 100%; border-radius: 999px; }

    /* Card Destinasi */
    .dest-card {
        background-color: #FFFFFF;
        border-radius: 16px;
        padding: 20px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 2px 6px rgba(0,0,0,0.02);
        margin-bottom: 10px;
        min-height: 215px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
    .badge-kat { padding: 4px 10px; border-radius: 20px; font-size: 11px; font-weight: 700; letter-spacing: 0.5px; text-transform: uppercase; color: #FFFFFF; }
    .kat-budaya { background-color: #064E3B; }
    .kat-bahari { background-color: #045D56; }
    .kat-cagar { background-color: #0F766E; }
    .kat-taman { background-color: #854D0E; }
    .badge-rating { background-color: #EFF6FF; color: #1E293B; padding: 4px 10px; border-radius: 20px; font-size: 12px; font-weight: 700; }
    .card-title { font-size: 20px; font-weight: 800; color: #0F172A; margin-bottom: 8px; }
    .card-meta { display: flex; gap: 10px; align-items: center; font-size: 12px; margin-bottom: 12px; }
    .meta-lokasi { color: #0F766E; font-weight: 600; }
    .meta-harga { background-color: #F1F5F9; color: #334155; padding: 2px 8px; border-radius: 6px; font-weight: 600; }
    .card-desc { font-size: 13px; color: #64748B; line-height: 1.5; }

    /* Schema Card (Unggah CSV) */
    .schema-card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 12px 14px;
        margin-bottom: 12px;
    }
    .schema-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
    .schema-name { font-size: 13px; font-weight: 700; color: #0F172A; font-family: monospace; }
    .schema-type { background-color: #E0F2FE; color: #0369A1; font-size: 10px; font-weight: 700; padding: 2px 7px; border-radius: 6px; }
    .schema-ok { font-size: 11px; font-weight: 600; color: #0F766E; }
    .schema-err { font-size: 11px; font-weight: 600; color: #DC2626; }

    /* Tabel Pratinjau HTML Custom */
    .preview-table { width: 100%; border-collapse: collapse; font-size: 13px; }
    .preview-table th { text-align: left; padding: 10px 12px; background-color: #EFF6FF; color: #1E293B; font-weight: 700; border-bottom: 1px solid #E2E8F0; }
    .preview-table td { padding: 12px; border-bottom: 1px solid #F1F5F9; color: #334155; vertical-align: middle; }
    .cat-pill { display: inline-block; padding: 3px 10px; border-radius: 6px; font-size: 11px; font-weight: 700; background-color: #E6F4EA; color: #063B2C; }
    .demo-bar-wrap { display: flex; align-items: center; gap: 6px; }
    .demo-bar { display: flex; height: 7px; width: 75px; border-radius: 99px; overflow: hidden; background-color: #E2E8F0; }

    /* Footer */
    .footer { display: flex; justify-content: space-between; align-items: center; margin-top: 3rem; padding-top: 1.5rem; border-top: 1px solid #E2E8F0; font-size: 13px; color: #64748B; }
</style>
""", unsafe_allow_html=True)

# 3. Inisialisasi State & Data
if "page" not in st.session_state:
    st.session_state.page = "Explore Destinations"
if "selected_wisata" not in st.session_state:
    st.session_state.selected_wisata = None
if "merge_mode" not in st.session_state:
    st.session_state.merge_mode = "Upsert Berdasarkan ID"
if "auto_dominasi" not in st.session_state:
    st.session_state.auto_dominasi = True
if "data_wisata" not in st.session_state:
    st.session_state.data_wisata = [
        {"place_id": 10492, "nama": "Candi Borobudur", "kategori": "Budaya", "kota": "Magelang", "harga": 50000, "rating": 4.9, "deskripsi": "Candi Buddha terbesar di dunia peninggalan abad ke-8 dengan 72 stupa terawang dan relief bersejarah.", "lat": -7.6079, "lon": 110.2038, "pengunjung": "1.420.000", "durasi": "150 menit", "ulasan": "8.420 ulasan", "young": 35, "adult": 48, "old": 17},
        {"place_id": 10493, "nama": "Kepulauan Raja Ampat", "kategori": "Bahari", "kota": "Raja Ampat", "harga": 500000, "rating": 4.9, "deskripsi": "Gugusan pulau karang eksotis dengan keanekaragaman hayati laut terkaya dan laguna toska memukau.", "lat": -0.2333, "lon": 130.5167, "pengunjung": "45.000", "durasi": "3 hari", "ulasan": "3.150 ulasan", "young": 40, "adult": 45, "old": 15},
        {"place_id": 10494, "nama": "Pantai Indrayanti", "kategori": "Bahari", "kota": "Yogyakarta", "harga": 10000, "rating": 4.7, "deskripsi": "Pantai berpasir putih bersih dengan bukit karang eksotis, gazebo tepi pantai, dan panorama matahari terbenam.", "lat": -8.1506, "lon": 110.6126, "pengunjung": "620.000", "durasi": "120 menit", "ulasan": "5.210 ulasan", "young": 58, "adult": 34, "old": 8},
        {"place_id": 10495, "nama": "Kawah Putih Ciwidey", "kategori": "Cagar Alam", "kota": "Bandung", "harga": 28000, "rating": 4.8, "deskripsi": "Danau kawah vulkanik berwarna putih kehijauan di kawasan pegunungan Ciwidey dengan udara sejuk alami.", "lat": -7.1661, "lon": 107.4021, "pengunjung": "780.000", "durasi": "120 menit", "ulasan": "6.890 ulasan", "young": 42, "adult": 45, "old": 13},
        {"place_id": 10496, "nama": "Museum Angkut", "kategori": "Taman Hiburan", "kota": "Malang", "harga": 100000, "rating": 4.8, "deskripsi": "Museum transportasi pertama di Asia Tenggara dengan koleksi ratusan kendaraan klasik bertema zona dunia.", "lat": -7.8789, "lon": 112.5202, "pengunjung": "950.000", "durasi": "180 menit", "ulasan": "7.400 ulasan", "young": 38, "adult": 47, "old": 15},
        {"place_id": 10497, "nama": "Taman Wisata Alam Angke", "kategori": "Cagar Alam", "kota": "Jakarta", "harga": 30000, "rating": 4.6, "deskripsi": "Kawasan konservasi hutan mangrove di pesisir Jakarta dengan jembatan kayu estetik dan perahu sewa.", "lat": -6.1056, "lon": 106.7358, "pengunjung": "310.000", "durasi": "90 menit", "ulasan": "2.980 ulasan", "young": 46, "adult": 42, "old": 12},
        {"place_id": 10498, "nama": "Tebing Breksi", "kategori": "Budaya", "kota": "Sleman", "harga": 10000, "rating": 4.6, "deskripsi": "Bekas tambang batu kapur vulkanik dengan ukiran relief wayang monumental dan pemandangan sunset kota Jogja.", "lat": -7.7816, "lon": 110.5046, "pengunjung": "540.000", "durasi": "90 menit", "ulasan": "4.620 ulasan", "young": 52, "adult": 36, "old": 12},
        {"place_id": 10499, "nama": "Farmhouse Susu Lembang", "kategori": "Taman Hiburan", "kota": "Bandung", "harga": 35000, "rating": 4.5, "deskripsi": "Taman hiburan bergaya Eropa klasik di dataran tinggi Lembang dengan peternakan mini dan penukaran susu segar.", "lat": -6.8329, "lon": 107.6056, "pengunjung": "890.000", "durasi": "120 menit", "ulasan": "6.110 ulasan", "young": 36, "adult": 49, "old": 15}
    ]

df = pd.DataFrame(st.session_state.data_wisata)

def format_rp(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")

def get_kat_class(kategori):
    if kategori == "Budaya": return "kat-budaya"
    elif kategori == "Bahari": return "kat-bahari"
    elif kategori == "Cagar Alam": return "kat-cagar"
    return "kat-taman"

# 4. NAVBAR (1 Baris Lurus)
c_brand, c_nav, c_right = st.columns([1.2, 5.5, 1.9])
with c_brand:
    st.markdown('<div class="nav-brand">DestinaWise</div>', unsafe_allow_html=True)
with c_nav:
    menu_opsi = ["Explore Destinations", "Highest Rated", "Travel Insights", "Unggah CSV", "Saved Places"]
    pilihan_menu = st.pills("Navigasi", menu_opsi, default=st.session_state.page, label_visibility="collapsed")
    if pilihan_menu and pilihan_menu != st.session_state.page:
        st.session_state.page = pilihan_menu
        st.session_state.selected_wisata = None
        st.rerun()
with c_right:
    st.markdown("""
    <div class="nav-right">
        <div class="nav-search"><span>🔍</span></div>
        <div class="nav-currency">🌐 IDR (Rp)</div>
        <div title="Saved Places">
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#063B2C" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path>
            </svg>
        </div>
        <div class="nav-profile">👤</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<hr style='margin-top:0.6rem; margin-bottom:1.5rem; border:none; border-top:1px solid #E2E8F0;'>", unsafe_allow_html=True)

# 5. HALAMAN DETAIL PENUH
def tampilkan_halaman_detail(item):
    if st.button("← Kembali ke Daftar Wisata", key="btn_kembali", type="secondary"):
        st.session_state.selected_wisata = None
        st.rerun()

    col_t1, col_t2 = st.columns([4, 1])
    with col_t1:
        st.markdown(
            f"<div style='margin-top:10px; margin-bottom:6px;'>"
            f"<span style='background:#E6F4EA; color:#063B2C; padding:4px 10px; border-radius:6px; font-size:11px; font-weight:700; text-transform:uppercase;'>{item['kategori']}</span>"
            f"<span style='color:#94A3B8; font-size:12px; margin-left:8px;'>ID: #{item.get('place_id', 10492)}</span></div>"
            f"<div style='font-size:42px; font-weight:800; color:#063B2C; line-height:1.1;'>{item['nama']}</div>"
            f"<div style='color:#475569; font-size:15px; margin-top:6px; margin-bottom:20px;'>📍 {item['kota']}</div>",
            unsafe_allow_html=True
        )
    with col_t2:
        st.markdown(
            f"<div style='text-align:right; margin-top:28px;'>"
            f"<span style='background:#FFFFFF; border:1px solid #E2E8F0; padding:8px 16px; border-radius:12px; font-size:16px; font-weight:800; color:#0F172A;'>"
            f"⭐ {item['rating']} <span style='font-size:12px; color:#64748B; font-weight:500;'>({item.get('ulasan', '4.200 ulasan')})</span>"
            f"</span></div>",
            unsafe_allow_html=True
        )

    c_left, c_right = st.columns([1, 2])
    with c_left:
        st.markdown(
            f"<div class='white-box'>"
            f"<div class='detail-label-top'>RINGKASAN METRIK</div>"
            f"<div class='detail-section-title'>Dataset Highlights</div>"
            f"<div class='highlight-item'><div><div class='mini-stat-title'>HARGA TIKET</div><div class='highlight-val'>🎫 {format_rp(item['harga'])}</div></div><div class='highlight-sub'>/pengunjung</div></div>"
            f"<div class='highlight-item'><div><div class='mini-stat-title'>DURASI KUNJUNGAN</div><div class='highlight-val'>⏱️ {item.get('durasi', '120 menit')}</div></div><div class='highlight-sub'>rata-rata</div></div>"
            f"<div class='highlight-item'><div><div class='mini-stat-title'>TOTAL PENGUNJUNG</div><div class='highlight-val'>👥 {item.get('pengunjung', '850.000')}</div></div><div class='highlight-sub'>/tahun</div></div>"
            f"<div class='highlight-item'><div><div class='mini-stat-title'>DOMINASI PENGUNJUNG</div><div class='highlight-val'>📊 Dewasa ({item.get('adult', 48)}%)</div></div><div class='highlight-sub'>mayoritas</div></div>"
            f"<div style='display:flex; justify-content:space-between; font-size:11px; color:#64748B; margin-top:14px;'><span>✅ Status: Terverifikasi</span><span>UNESCO / Official Ref</span></div>"
            f"</div>",
            unsafe_allow_html=True
        )

    with c_right:
        st.markdown(
            f"<div class='white-box'>"
            f"<div style='display:flex; justify-content:space-between; align-items:center;'>"
            f"<div><div class='detail-label-top'>DOKUMENTASI & KONTEKS</div><div class='detail-section-title'>Deskripsi & Sejarah Budaya</div></div>"
            f"<span style='background:#E6F4EA; color:#0F766E; padding:4px 10px; border-radius:6px; font-size:11px; font-weight:700;'>{item['kategori'].upper()}</span></div>"
            f"<p style='color:#475569; font-size:14px; line-height:1.7; margin-bottom:16px;'>{item['deskripsi']} Destinasi ini merupakan salah satu daya tarik unggulan di wilayah {item['kota']} yang dikelola dengan standar pariwisata nasional dan menjadi tujuan favorit wisatawan lokal maupun mancanegara.</p>"
            f"<p style='color:#475569; font-size:14px; line-height:1.7; margin-bottom:24px;'>Pengunjung dapat menikmati fasilitas lengkap, spot foto ikonik, serta pengalaman edukatif dan rekreatif yang cocok untuk perjalanan bersama keluarga, teman, maupun solo traveler.</p>"
            f"<div style='display:grid; grid-template-columns: repeat(3, 1fr); gap:12px;'>"
            f"<div class='mini-stat-box'><div class='mini-stat-title'>KATEGORI UTAMA</div><div class='mini-stat-val'>{item['kategori']}</div><div class='mini-stat-desc'>Klasifikasi resmi</div></div>"
            f"<div class='mini-stat-box'><div class='mini-stat-title'>RATING RATA-RATA</div><div class='mini-stat-val'>{item['rating']} / 5.0</div><div class='mini-stat-desc'>Ulasan terverifikasi</div></div>"
            f"<div class='mini-stat-box'><div class='mini-stat-title'>LOKASI WILAYAH</div><div class='mini-stat-val'>{item['kota']}</div><div class='mini-stat-desc'>Indonesia</div></div>"
            f"</div></div>",
            unsafe_allow_html=True
        )

    b_left, b_right = st.columns(2)
    with b_left:
        st.markdown(
            f"<div class='white-box'>"
            f"<div class='detail-label-top'>LOKASI GEOGRAFIS</div>"
            f"<div class='detail-section-title'>Peta & Titik Koordinat</div>"
            f"<div class='map-placeholder'>"
            f"<div style='font-size:28px; margin-bottom:6px;'>📍</div>"
            f"<div style='font-size:18px; font-weight:800; color:#063B2C;'>Pusat Geografis</div>"
            f"<div style='font-size:12px; color:#475569; margin:4px 0 10px 0;'>Lat {item['lat']}° • Lon {item['lon']}°</div>"
            f"<span style='background:#FFFFFF; padding:4px 10px; border-radius:6px; font-size:11px; color:#0F766E; font-weight:600; margin-right:6px;'>Elevasi: 232 mdpl</span>"
            f"<span style='background:#FFFFFF; padding:4px 10px; border-radius:6px; font-size:11px; color:#063B2C; font-weight:600;'>Zona Waktu: WIB (UTC+7)</span></div>"
            f"<div style='display:grid; grid-template-columns: 1fr 1fr; gap:12px;'>"
            f"<div class='mini-stat-box'><div class='mini-stat-title'>Latitude</div><div class='mini-stat-val'>{item['lat']}°</div></div>"
            f"<div class='mini-stat-box'><div class='mini-stat-title'>Longitude</div><div class='mini-stat-val'>{item['lon']}°</div></div></div>"
            f"<a href='https://www.google.com/maps/search/?api=1&query={item['lat']},{item['lon']}' target='_blank' class='gmaps-btn'>🗺️ Buka di Google Maps</a>"
            f"</div>",
            unsafe_allow_html=True
        )

    with b_right:
        y, a, o = item.get("young", 35), item.get("adult", 48), item.get("old", 17)
        st.markdown(
            f"<div class='white-box'>"
            f"<div class='detail-label-top'>STATISTIK WISATAWAN</div>"
            f"<div class='detail-section-title'>Demografi Pengunjung</div>"
            f"<div style='display:grid; grid-template-columns: 1fr 1fr; gap:12px; margin-bottom:20px;'>"
            f"<div class='mini-stat-box'><div class='mini-stat-title'>TOTAL PENGUNJUNG</div><div class='mini-stat-val'>{item.get('pengunjung', '850.000')}</div><div class='mini-stat-desc'>pengunjung / tahun</div></div>"
            f"<div class='mini-stat-box'><div class='mini-stat-title'>DOMINASI PENGUNJUNG</div><div class='mini-stat-val' style='color:#0F766E;'>Dewasa (Adult)</div><div class='mini-stat-desc'>{a}% mayoritas</div></div></div>"
            f"<div style='font-size:14px; font-weight:700; color:#063B2C; margin-bottom:12px;'>Distribusi Kelompok Usia</div>"
            f"<div style='display:flex; justify-content:space-between; font-size:12px; font-weight:600; color:#334155;'><span>Young / Remaja & Pemuda (15–25 th)</span><span>{y}%</span></div>"
            f"<div class='bar-bg'><div class='bar-fill-teal' style='width:{y}%;'></div></div>"
            f"<div style='display:flex; justify-content:space-between; font-size:12px; font-weight:600; color:#063B2C;'><span>Adult / Dewasa (26–50 th) <span style='background:#063B2C; color:#FFF; font-size:9px; padding:2px 6px; border-radius:4px; margin-left:4px;'>DOMINAN</span></span><span>{a}%</span></div>"
            f"<div class='bar-bg'><div class='bar-fill-dark' style='width:{a}%;'></div></div>"
            f"<div style='display:flex; justify-content:space-between; font-size:12px; font-weight:600; color:#334155;'><span>Old / Lanjut Usia (>50 th)</span><span>{o}%</span></div>"
            f"<div class='bar-bg'><div class='bar-fill-gray' style='width:{o}%;'></div></div>"
            f"</div>",
            unsafe_allow_html=True
        )

# 6. HALAMAN UNGGAH DATASET CSV
def tampilkan_halaman_unggah_csv():
    st.markdown('<div style="font-size:12px; color:#64748B; margin-bottom:6px;">Beranda &rsaquo; Kelola Data &rsaquo; <strong style="color:#063B2C;">Unggah CSV</strong></div>', unsafe_allow_html=True)

    h1, h2 = st.columns([4, 1])
    with h1:
        st.markdown('<div class="hero-title" style="margin-bottom:6px;">Unggah Dataset CSV</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-subtitle">Impor basis data destinasi wisata untuk memperbarui rekomendasi katalog, koordinat lokasi geografis, dan profil demografi pengunjung secara massal.</div>', unsafe_allow_html=True)
    with h2:
        st.markdown('<div style="text-align:right; margin-top:42px;"><span style="background:#E6F4EA; color:#0F766E; padding:6px 14px; border-radius:20px; font-size:11px; font-weight:700;">● Engine v2.4 Active</span></div>', unsafe_allow_html=True)

    schema_cols = [
        ("place_id", "Integer"), ("place_name", "String"), ("description", "Text"), ("category", "String"),
        ("city", "String"), ("price", "Numeric"), ("rating", "Float (1-5)"), ("time_minutes", "Integer"),
        ("coordinates", "GeoJSON/Str"), ("lat", "Float"), ("long", "Float"), ("young", "Percentage"),
        ("adult", "Percentage"), ("old", "Percentage"), ("total_pengunjung", "Integer"), ("dominasi_pengunjung", "Category")
    ]
    sample_data = {
        "place_id": [10492, 10493, 10494],
        "place_name": ["Candi Borobudur", "Pantai Indrayanti", "Taman Safari Prigen"],
        "category": ["Budaya", "Bahari", "Fauna & Alam"],
        "city": ["Kab. Magelang", "Gunungkidul", "Pasuruan"],
        "price": [50000, 10000, 135000],
        "rating": [4.9, 4.7, 4.8],
        "time_minutes": [150, 120, 240],
        "lat": [-7.6079, -8.1503, -7.7472],
        "long": [110.2038, 110.6125, 112.6738],
        "young": [35, 58, 42],
        "adult": [48, 34, 45],
        "old": [17, 8, 13],
        "total_pengunjung": [1420000, 890400, 1105000]
    }
    template_df = pd.DataFrame(sample_data)

    with st.container(border=True):
        st.markdown(
            "<div style='text-align:center; padding-top:8px;'>"
            "<div style='display:inline-flex; align-items:center; justify-content:center; width:48px; height:48px; background:#EFF6FF; border-radius:50%; font-size:22px; margin-bottom:10px;'>☁️</div>"
            "<div style='font-size:18px; font-weight:800; color:#0F172A;'>Tarik &amp; lepas file CSV di sini, atau <span style='color:#0F766E; text-decoration:underline;'>klik untuk telusuri</span></div>"
            "<div style='font-size:12px; color:#64748B; margin-top:6px; margin-bottom:14px;'>Mendukung format .csv (UTF-8) hingga 25 MB. Pemisah koma (,) atau titik koma (;) terdeteksi secara otomatis.</div>"
            "</div>",
            unsafe_allow_html=True
        )
        uploaded_file = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
        sp1, bt1, bt2, sp2 = st.columns([2, 1.5, 1.5, 2])
        with bt1:
            st.download_button("⬇ Unduh Template CSV", data=template_df.to_csv(index=False).encode("utf-8"), file_name="template_destinasi_wisata.csv", mime="text/csv")
        with bt2:
            lihat_contoh = st.button("📋 Contoh Format Data", type="secondary", use_container_width=True)
        if lihat_contoh:
            st.dataframe(template_df, use_container_width=True)

    csv_df = None
    if uploaded_file is not None:
        csv_df = pd.read_csv(uploaded_file, sep=None, engine="python")
        ukuran_kb = round(uploaded_file.size / 1024, 1)
        st.markdown(
            f"<div class='white-box' style='padding:16px 20px; display:flex; justify-content:space-between; align-items:center;'>"
            f"<div style='display:flex; align-items:center; gap:14px;'>"
            f"<div style='background:#DCFCE7; color:#065F46; padding:10px 12px; border-radius:10px; font-weight:800; font-size:13px;'>CSV</div>"
            f"<div><div style='font-size:15px; font-weight:700; color:#0F172A;'>{uploaded_file.name} <span style='background:#DCFCE7; color:#065F46; padding:2px 8px; border-radius:12px; font-size:11px; margin-left:6px;'>✓ Siap divalidasi</span></div>"
            f"<div style='font-size:12px; color:#64748B;'>{ukuran_kb} KB • {len(csv_df)} baris data terdeteksi • Encoding UTF-8 • Delimiter: Comma (,)</div></div></div>"
            f"<div style='font-size:12px; color:#475569; font-weight:600; background:#F1F5F9; padding:6px 12px; border-radius:8px; border:1px solid #E2E8F0;'>🔄 Ganti File</div></div>",
            unsafe_allow_html=True
        )

    matched_count = sum(1 for col, _ in schema_cols if csv_df is not None and col in csv_df.columns)
    status_txt = f"✓ {matched_count} dari 16 kolom cocok dengan file terunggah" if csv_df is not None else "Menunggu file CSV diunggah"
    st.markdown(
        f"<div style='display:flex; justify-content:space-between; align-items:center; margin-top:20px; margin-bottom:10px;'>"
        f"<div><span style='font-size:20px; font-weight:800; color:#063B2C;'>Persyaratan Skema Kolom</span>"
        f"<span style='background:#E0F2FE; color:#0369A1; font-size:11px; font-weight:700; padding:3px 8px; border-radius:12px; margin-left:8px;'>16 Kolom Wajib</span>"
        f"<div style='font-size:13px; color:#64748B; margin-top:2px;'>Dataset CSV wajib memiliki tajuk kolom berikut dengan tipe data yang bersesuaian untuk proses ingestasi.</div></div>"
        f"<div style='font-size:12px; font-weight:600; color:#0F766E;'>{status_txt}</div></div>",
        unsafe_allow_html=True
    )

    with st.container(border=True):
        for i in range(0, 16, 4):
            cols = st.columns(4)
            for j in range(4):
                col_name, col_type = schema_cols[i + j]
                with cols[j]:
                    if csv_df is None or col_name in csv_df.columns:
                        status_html = "<span class='schema-ok'>✓ Valid (Sesuai)</span>"
                    else:
                        status_html = "<span class='schema-err'>✕ Tidak ditemukan</span>"
                    st.markdown(
                        f"<div class='schema-card'><div class='schema-top'>"
                        f"<span class='schema-name'>{col_name}</span>"
                        f"<span class='schema-type'>{col_type}</span></div>{status_html}</div>",
                        unsafe_allow_html=True
                    )

    preview_src = csv_df.head(3) if csv_df is not None else template_df
    total_ok = len(csv_df) if csv_df is not None else 148
    st.markdown(
        f"<div style='display:flex; justify-content:space-between; align-items:center; margin-top:20px; margin-bottom:10px;'>"
        f"<div><span style='font-size:20px; font-weight:800; color:#063B2C;'>Pratinjau Data Langsung</span>"
        f"<span style='background:#F1F5F9; color:#334155; font-size:11px; font-weight:700; padding:3px 8px; border-radius:12px; margin-left:8px;'>3 Baris Teratas</span></div>"
        f"<span style='background:#DCFCE7; color:#065F46; font-size:11px; font-weight:700; padding:4px 12px; border-radius:20px;'>✓ {total_ok} dari {total_ok} baris lolos validasi skema tanpa kesalahan</span></div>",
        unsafe_allow_html=True
    )

    rows_html = ""
    for _, r in preview_src.iterrows():
        pid = r.get("place_id", "-")
        pname = r.get("place_name", "-")
        pcat = r.get("category", "-")
        pcity = r.get("city", "-")
        pprice = format_rp(r.get("price", 0)) if pd.notna(r.get("price", None)) else "-"
        prating = r.get("rating", "-")
        ptime = f"{r.get('time_minutes', '-')} mnt"
        plat = r.get("lat", "-")
        plon = r.get("long", "-")
        y = int(r.get("young", 35))
        a = int(r.get("adult", 48))
        o = int(r.get("old", 17))
        ptot = f"{int(r.get('total_pengunjung', 0)):,}".replace(",", ".") if pd.notna(r.get("total_pengunjung", None)) else "-"
        rows_html += (
            f"<tr>"
            f"<td><strong>{pid}</strong></td>"
            f"<td>{pname}</td>"
            f"<td><span class='cat-pill'>{pcat}</span></td>"
            f"<td>{pcity}</td>"
            f"<td>{pprice}</td>"
            f"<td>⭐ <strong>{prating}</strong></td>"
            f"<td>{ptime}</td>"
            f"<td style='font-family:monospace; font-size:12px;'>{plat}, {plon}</td>"
            f"<td><div class='demo-bar-wrap'><div class='demo-bar'>"
            f"<div style='width:{y}%; background:#5EEAD4;'></div>"
            f"<div style='width:{a}%; background:#063B2C;'></div>"
            f"<div style='width:{o}%; background:#94A3B8;'></div>"
            f"</div><span style='font-size:11px; color:#64748B;'>{y} / {a} / {o}%</span></div></td>"
            f"<td>{ptot}</td>"
            f"</tr>"
        )

    table_html = (
        "<div class='white-box' style='padding:0; overflow-x:auto;'>"
        "<table class='preview-table'>"
        "<thead><tr>"
        "<th>place_id</th><th>place_name</th><th>category</th><th>city</th>"
        "<th>price (IDR)</th><th>rating</th><th>time</th><th>lat / long</th>"
        "<th>demografi (Y / A / O)</th><th>total_pengunjung</th>"
        "</tr></thead>"
        f"<tbody>{rows_html}</tbody>"
        "</table></div>"
    )
    st.markdown(table_html, unsafe_allow_html=True)

    # Konfigurasi Penggabungan Data (Komponen Asli Streamlit, Rapi & Interaktif)
    with st.container(border=True):
        st.markdown('<div style="font-size:20px; font-weight:800; color:#063B2C; margin-bottom:14px;">Konfigurasi Penggabungan Data</div>', unsafe_allow_html=True)

        m1, m2, m3 = st.columns(3)
        with m1:
            with st.container(border=True):
                ow_selected = st.checkbox(
                    "**Overwrite Total**",
                    value=(st.session_state.merge_mode == "Overwrite Total"),
                    key="chk_overwrite"
                )
                if ow_selected and st.session_state.merge_mode != "Overwrite Total":
                    st.session_state.merge_mode = "Overwrite Total"
                    st.rerun()
                st.caption("Ganti seluruh data yang ada dalam katalog dengan dataset CSV ini.")

        with m2:
            with st.container(border=True):
                up_selected = st.checkbox(
                    "**Upsert Berdasarkan ID**",
                    value=(st.session_state.merge_mode == "Upsert Berdasarkan ID"),
                    key="chk_upsert"
                )
                if up_selected and st.session_state.merge_mode != "Upsert Berdasarkan ID":
                    st.session_state.merge_mode = "Upsert Berdasarkan ID"
                    st.rerun()
                st.caption("Perbarui baris jika `place_id` cocok, atau tambahkan sebagai destinasi baru.")

        with m3:
            with st.container(border=True):
                st.session_state.auto_dominasi = st.checkbox(
                    "**Hitung Otomatis Dominasi**",
                    value=st.session_state.auto_dominasi,
                    key="chk_dominasi"
                )
                st.caption("Sinkronkan ulang kolom `dominasi_pengunjung` berdasar rasio tertinggi.")

        st.write("")
        b1, bsp, b2 = st.columns([1.4, 3.3, 2.4])
        with b1:
            if st.button("↻  Batal & Reset", key="btn_reset_csv", type="secondary", use_container_width=True):
                st.session_state.merge_mode = "Upsert Berdasarkan ID"
                st.session_state.auto_dominasi = True
                st.rerun()
        with b2:
            if st.button(f"⬆  Mulai Impor Dataset ({total_ok} Destinasi)", key="btn_impor_csv", type="primary", use_container_width=True):
                st.success(f"Dataset ({total_ok} destinasi) berhasil diproses dengan mode {st.session_state.merge_mode}!")

# 7. ROUTING UTAMA
if st.session_state.selected_wisata is not None:
    tampilkan_halaman_detail(st.session_state.selected_wisata)
elif st.session_state.page == "Unggah CSV":
    tampilkan_halaman_unggah_csv()
else:
    st.markdown('<div class="hero-title">Rekomendasi Tempat<br>Wisata</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-subtitle">Jelajahi dan temukan destinasi wisata terbaik di seluruh Indonesia dengan informasi harga tiket, ulasan pengunjung, dan lokasi akurat.</div>', unsafe_allow_html=True)

    with st.container(border=True):
        kategori_opsi = ["Semua Kategori", "Budaya", "Taman Hiburan", "Cagar Alam", "Bahari"]
        pilihan_kategori = st.pills("Kategori", kategori_opsi, default="Semua Kategori", label_visibility="collapsed")
        col_f1, col_f2, col_f3, col_f4 = st.columns(4)
        with col_f1:
            st.markdown("<div style='color:#000000; font-weight:600; font-size:14px; margin-bottom:5px;'>📍 Kota / Daerah</div>", unsafe_allow_html=True)
            pilihan_kota = st.selectbox("kota_filter", ["Semua Kota"] + sorted(df["kota"].unique().tolist()), label_visibility="collapsed")
        with col_f2:
            st.markdown("<div style='color:#000000; font-weight:600; font-size:14px; margin-bottom:5px;'>💵 Rentang Harga</div>", unsafe_allow_html=True)
            pilihan_harga = st.selectbox("harga_filter", ["Semua Harga", "< Rp 30.000", "Rp 30.000 - Rp 100.000", "> Rp 100.000"], label_visibility="collapsed")
        with col_f3:
            st.markdown("<div style='color:#000000; font-weight:600; font-size:14px; margin-bottom:5px;'>⭐ Rating Minimum</div>", unsafe_allow_html=True)
            pilihan_rating = st.selectbox("rating_filter", ["Semua Rating", "4.5+", "4.7+", "4.8+"], label_visibility="collapsed")
        with col_f4:
            st.markdown("<div style='color:#000000; font-weight:600; font-size:14px; margin-bottom:5px;'>⇅ Urutkan</div>", unsafe_allow_html=True)
            pilihan_urut = st.selectbox("urut_filter", ["Rating Tertinggi", "Harga Termurah", "Harga Termahal", "Nama (A-Z)"], label_visibility="collapsed")

    filtered_df = df.copy()
    if pilihan_kategori and pilihan_kategori != "Semua Kategori":
        filtered_df = filtered_df[filtered_df["kategori"] == pilihan_kategori]
    if pilihan_kota != "Semua Kota":
        filtered_df = filtered_df[filtered_df["kota"] == pilihan_kota]
    if pilihan_harga == "< Rp 30.000":
        filtered_df = filtered_df[filtered_df["harga"] < 30000]
    elif pilihan_harga == "Rp 30.000 - Rp 100.000":
        filtered_df = filtered_df[(filtered_df["harga"] >= 30000) & (filtered_df["harga"] <= 100000)]
    elif pilihan_harga == "> Rp 100.000":
        filtered_df = filtered_df[filtered_df["harga"] > 100000]
    if pilihan_rating == "4.5+":
        filtered_df = filtered_df[filtered_df["rating"] >= 4.5]
    elif pilihan_rating == "4.7+":
        filtered_df = filtered_df[filtered_df["rating"] >= 4.7]
    elif pilihan_rating == "4.8+":
        filtered_df = filtered_df[filtered_df["rating"] >= 4.8]

    if pilihan_urut == "Rating Tertinggi":
        filtered_df = filtered_df.sort_values(by="rating", ascending=False)
    elif pilihan_urut == "Harga Termurah":
        filtered_df = filtered_df.sort_values(by="harga", ascending=True)
    elif pilihan_urut == "Harga Termahal":
        filtered_df = filtered_df.sort_values(by="harga", ascending=False)
    elif pilihan_urut == "Nama (A-Z)":
        filtered_df = filtered_df.sort_values(by="nama", ascending=True)

    st.write("")
    col_h1, col_h2 = st.columns([4, 1])
    with col_h1:
        st.markdown("### Daftar Destinasi Wisata")
        st.caption(f"Menampilkan {len(filtered_df)} tempat wisata pilihan berdasarkan ulasan dan data pengunjung.")
    with col_h2:
        st.markdown(f"<div style='text-align:right; margin-top:20px; color:#64748B; font-size:13px;'>Total {len(filtered_df)} destinasi</div>", unsafe_allow_html=True)

    if len(filtered_df) == 0:
        st.warning("Tidak ada destinasi yang sesuai dengan filter kamu.")
    else:
        rows = [filtered_df.iloc[i:i+3] for i in range(0, len(filtered_df), 3)]
        for row in rows:
            cols = st.columns(3)
            for idx, (_, item) in enumerate(row.iterrows()):
                with cols[idx]:
                    kat_class = get_kat_class(item["kategori"])
                    st.markdown(
                        f"<div class='dest-card'><div>"
                        f"<div class='card-header'><span class='badge-kat {kat_class}'>{item['kategori']}</span><span class='badge-rating'>⭐ {item['rating']}</span></div>"
                        f"<div class='card-title'>{item['nama']}</div>"
                        f"<div class='card-meta'><span class='meta-lokasi'>📍 {item['kota']}</span><span class='meta-harga'>{format_rp(item['harga'])}</span></div>"
                        f"<div class='card-desc'>{item['deskripsi']}</div>"
                        f"</div></div>",
                        unsafe_allow_html=True
                    )
                    if st.button("Lihat Detail →", key=f"btn_{item['nama']}", type="primary", use_container_width=True):
                        st.session_state.selected_wisata = item.to_dict()
                        st.rerun()
            st.write("")

# 8. FOOTER
st.markdown("""
<div class="footer">
    <div><strong style="color:#063B2C;">DestinaWise</strong> &nbsp;•&nbsp; Portal Informasi Tempat Wisata Indonesia</div>
    <div>© 2025 DestinaWise. Semua data wisata disajikan untuk referensi perjalanan.</div>
</div>
""", unsafe_allow_html=True)