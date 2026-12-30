import streamlit as st
from state import select_destination
from utils.formatters import format_rp, get_dominant_age


def _render_header(item: dict) -> None:
    col_t1, col_t2 = st.columns([4, 1])
    with col_t1:
        st.markdown(
            f"<div style='margin-top:10px; margin-bottom:6px;'>"
            f"<span style='background:#E6F4EA; color:#063B2C; padding:4px 10px; border-radius:6px; font-size:11px; font-weight:700; text-transform:uppercase;'>{item['kategori']}</span>"
            f"<span style='color:#94A3B8; font-size:12px; margin-left:8px;'>ID: #{item.get('place_id', 10492)}</span></div>"
            f"<div style='font-size:42px; font-weight:800; color:#063B2C; line-height:1.1;'>{item['nama']}</div>"
            f"<div style='color:#475569; font-size:15px; margin-top:6px; margin-bottom:20px;'>📍 {item['kota']}</div>",
            unsafe_allow_html=True,
        )
    with col_t2:
        st.markdown(
            f"<div style='text-align:right; margin-top:28px;'>"
            f"<span style='background:#FFFFFF; border:1px solid #E2E8F0; padding:8px 16px; border-radius:12px; font-size:16px; font-weight:800; color:#0F172A;'>"
            f"⭐ {item['rating']} <span style='font-size:12px; color:#64748B; font-weight:500;'>({item.get('ulasan', '4.200 ulasan')})</span>"
            f"</span></div>",
            unsafe_allow_html=True,
        )


def _render_highlights(item: dict, dom_label: str, dom_pct: int) -> None:
    st.markdown(
        f"<div class='white-box'>"
        f"<div class='detail-label-top'>RINGKASAN METRIK</div>"
        f"<div class='detail-section-title'>Dataset Highlights</div>"
        f"<div class='highlight-item'><div><div class='mini-stat-title'>HARGA TIKET</div><div class='highlight-val'>🎫 {format_rp(item['harga'])}</div></div><div class='highlight-sub'>/pengunjung</div></div>"
        f"<div class='highlight-item'><div><div class='mini-stat-title'>DURASI KUNJUNGAN</div><div class='highlight-val'>⏱️ {item.get('durasi', '120 menit')}</div></div><div class='highlight-sub'>rata-rata</div></div>"
        f"<div class='highlight-item'><div><div class='mini-stat-title'>TOTAL PENGUNJUNG</div><div class='highlight-val'>👥 {item.get('pengunjung', '850.000')}</div></div><div class='highlight-sub'>/tahun</div></div>"
        f"<div class='highlight-item'><div><div class='mini-stat-title'>DOMINASI PENGUNJUNG</div><div class='highlight-val'>📊 {dom_label.split()[0]} ({dom_pct}%)</div></div><div class='highlight-sub'>mayoritas</div></div>"
        f"<div style='display:flex; justify-content:space-between; font-size:11px; color:#64748B; margin-top:14px;'><span>✅ Status: Terverifikasi</span><span>UNESCO / Official Ref</span></div>"
        f"</div>",
        unsafe_allow_html=True,
    )


def _render_description(item: dict) -> None:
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
        unsafe_allow_html=True,
    )


def _render_map_section(item: dict) -> None:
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
        unsafe_allow_html=True,
    )


def _render_demography_section(item: dict, dom_key: str, dom_label: str, dom_pct: int) -> None:
    y, a, o = item.get("young", 35), item.get("adult", 48), item.get("old", 17)
    dom_badge = "<span style='background:#063B2C; color:#FFF; font-size:9px; padding:2px 6px; border-radius:4px; margin-left:4px;'>DOMINAN</span>"

    def _bar_row(key: str, label: str, pct: int, bar_class: str) -> str:
        badge = f" {dom_badge}" if key == dom_key else ""
        color = "#063B2C" if key == dom_key else "#334155"
        return (
            f"<div style='display:flex; justify-content:space-between; font-size:12px; font-weight:600; color:{color};'>"
            f"<span>{label}{badge}</span><span>{pct}%</span></div>"
            f"<div class='bar-bg'><div class='{bar_class}' style='width:{pct}%;'></div></div>"
        )

    st.markdown(
        f"<div class='white-box'>"
        f"<div class='detail-label-top'>STATISTIK WISATAWAN</div>"
        f"<div class='detail-section-title'>Demografi Pengunjung</div>"
        f"<div style='display:grid; grid-template-columns: 1fr 1fr; gap:12px; margin-bottom:20px;'>"
        f"<div class='mini-stat-box'><div class='mini-stat-title'>TOTAL PENGUNJUNG</div><div class='mini-stat-val'>{item.get('pengunjung', '850.000')}</div><div class='mini-stat-desc'>pengunjung / tahun</div></div>"
        f"<div class='mini-stat-box'><div class='mini-stat-title'>DOMINASI PENGUNJUNG</div><div class='mini-stat-val' style='color:#0F766E;'>{dom_label}</div><div class='mini-stat-desc'>{dom_pct}% mayoritas</div></div></div>"
        f"<div style='font-size:14px; font-weight:700; color:#063B2C; margin-bottom:12px;'>Distribusi Kelompok Usia</div>"
        f"{_bar_row('young', 'Young / Remaja & Pemuda (15–25 th)', y, 'bar-fill-teal')}"
        f"{_bar_row('adult', 'Adult / Dewasa (26–50 th)', a, 'bar-fill-dark')}"
        f"{_bar_row('old', 'Old / Lanjut Usia (>50 th)', o, 'bar-fill-gray')}"
        f"</div>",
        unsafe_allow_html=True,
    )


def render(item: dict) -> None:
    if st.button("← Kembali ke Daftar Wisata", key="btn_kembali", type="secondary"):
        select_destination(None)

    dom_key, dom_label, dom_pct = get_dominant_age(item)
    _render_header(item)

    c_left, c_right = st.columns([1, 2])
    with c_left:
        _render_highlights(item, dom_label, dom_pct)
    with c_right:
        _render_description(item)

    b_left, b_right = st.columns(2)
    with b_left:
        _render_map_section(item)
    with b_right:
        _render_demography_section(item, dom_key, dom_label, dom_pct)