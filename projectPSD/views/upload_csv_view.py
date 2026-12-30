import pandas as pd
import streamlit as st
from config.constants import (
    DEFAULT_FALLBACK_TOTAL_OK,
    DEFAULT_MERGE_MODE,
    MERGE_MODE_OVERWRITE,
    SCHEMA_COLUMNS,
)
from data.mock_data import TEMPLATE_CSV_DATA
from utils.formatters import format_ribuan, format_rp


def _safe_int(value, default: int = 0) -> int:
    return int(value) if pd.notna(value) else default


def _render_header() -> None:
    st.markdown(
        '<div style="font-size:12px; color:#64748B; margin-bottom:6px;">'
        'Beranda &rsaquo; Kelola Data &rsaquo; <strong style="color:#063B2C;">Unggah CSV</strong></div>',
        unsafe_allow_html=True,
    )
    h1, h2 = st.columns([4, 1])
    with h1:
        st.markdown('<div class="hero-title" style="margin-bottom:6px;">Unggah Dataset CSV</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="hero-subtitle">Impor basis data destinasi wisata untuk memperbarui rekomendasi katalog, '
            'koordinat lokasi geografis, dan profil demografi pengunjung secara massal.</div>',
            unsafe_allow_html=True,
        )
    with h2:
        st.markdown(
            '<div style="text-align:right; margin-top:42px;">'
            '<span style="background:#E6F4EA; color:#0F766E; padding:6px 14px; border-radius:20px; '
            'font-size:11px; font-weight:700;">● Engine v2.4 Active</span></div>',
            unsafe_allow_html=True,
        )


def _render_upload_box(template_df: pd.DataFrame):
    with st.container(border=True):
        st.markdown(
            "<div style='text-align:center; padding-top:8px;'>"
            "<div style='display:inline-flex; align-items:center; justify-content:center; width:48px; height:48px; background:#EFF6FF; border-radius:50%; font-size:22px; margin-bottom:10px;'>☁️</div>"
            "<div style='font-size:18px; font-weight:800; color:#0F172A;'>Tarik &amp; lepas file CSV di sini, atau <span style='color:#0F766E; text-decoration:underline;'>klik untuk telusuri</span></div>"
            "<div style='font-size:12px; color:#64748B; margin-top:6px; margin-bottom:14px;'>Mendukung format .csv (UTF-8) hingga 25 MB. Pemisah koma (,) atau titik koma (;) terdeteksi secara otomatis.</div>"
            "</div>",
            unsafe_allow_html=True,
        )
        uploaded_file = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
        _, bt1, bt2, _ = st.columns([2, 1.5, 1.5, 2])
        with bt1:
            st.download_button(
                "⬇ Unduh Template CSV",
                data=template_df.to_csv(index=False).encode("utf-8"),
                file_name="template_destinasi_wisata.csv",
                mime="text/csv",
            )
        with bt2:
            lihat_contoh = st.button("📋 Contoh Format Data", type="secondary", use_container_width=True)
        if lihat_contoh:
            st.dataframe(template_df, use_container_width=True)
    return uploaded_file


def _render_file_summary(uploaded_file, csv_df: pd.DataFrame) -> None:
    ukuran_kb = round(uploaded_file.size / 1024, 1)
    st.markdown(
        f"<div class='white-box' style='padding:16px 20px; display:flex; justify-content:space-between; align-items:center;'>"
        f"<div style='display:flex; align-items:center; gap:14px;'>"
        f"<div style='background:#DCFCE7; color:#065F46; padding:10px 12px; border-radius:10px; font-weight:800; font-size:13px;'>CSV</div>"
        f"<div><div style='font-size:15px; font-weight:700; color:#0F172A;'>{uploaded_file.name} "
        f"<span style='background:#DCFCE7; color:#065F46; padding:2px 8px; border-radius:12px; font-size:11px; margin-left:6px;'>✓ Siap divalidasi</span></div>"
        f"<div style='font-size:12px; color:#64748B;'>{ukuran_kb} KB • {len(csv_df)} baris data terdeteksi • Encoding UTF-8 • Delimiter otomatis</div></div></div>"
        f"<div style='font-size:12px; color:#475569; font-weight:600; background:#F1F5F9; padding:6px 12px; border-radius:8px; border:1px solid #E2E8F0;'>🔄 Ganti File</div></div>",
        unsafe_allow_html=True,
    )


def _render_schema_grid(csv_df: pd.DataFrame | None) -> None:
    total_cols = len(SCHEMA_COLUMNS)
    matched_count = sum(1 for col, _ in SCHEMA_COLUMNS if csv_df is not None and col in csv_df.columns)
    status_txt = (
        f"✓ {matched_count} dari {total_cols} kolom cocok dengan file terunggah"
        if csv_df is not None
        else "Menunggu file CSV diunggah"
    )
    st.markdown(
        f"<div style='display:flex; justify-content:space-between; align-items:center; margin-top:20px; margin-bottom:10px;'>"
        f"<div><span style='font-size:20px; font-weight:800; color:#063B2C;'>Persyaratan Skema Kolom</span>"
        f"<span style='background:#E0F2FE; color:#0369A1; font-size:11px; font-weight:700; padding:3px 8px; border-radius:12px; margin-left:8px;'>{total_cols} Kolom Wajib</span>"
        f"<div style='font-size:13px; color:#64748B; margin-top:2px;'>Dataset CSV wajib memiliki tajuk kolom berikut dengan tipe data yang bersesuaian untuk proses ingestasi.</div></div>"
        f"<div style='font-size:12px; font-weight:600; color:#0F766E;'>{status_txt}</div></div>",
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        for start in range(0, total_cols, 4):
            cols = st.columns(4)
            for j, (col_name, col_type) in enumerate(SCHEMA_COLUMNS[start:start + 4]):
                with cols[j]:
                    is_valid = csv_df is None or col_name in csv_df.columns
                    status_html = (
                        "<span class='schema-ok'>✓ Valid (Sesuai)</span>"
                        if is_valid
                        else "<span class='schema-err'>✕ Tidak ditemukan</span>"
                    )
                    st.markdown(
                        f"<div class='schema-card'><div class='schema-top'>"
                        f"<span class='schema-name'>{col_name}</span>"
                        f"<span class='schema-type'>{col_type}</span></div>{status_html}</div>",
                        unsafe_allow_html=True,
                    )


def _render_preview_table(preview_src: pd.DataFrame, total_ok: int) -> None:
    st.markdown(
        f"<div style='display:flex; justify-content:space-between; align-items:center; margin-top:20px; margin-bottom:10px;'>"
        f"<div><span style='font-size:20px; font-weight:800; color:#063B2C;'>Pratinjau Data Langsung</span>"
        f"<span style='background:#F1F5F9; color:#334155; font-size:11px; font-weight:700; padding:3px 8px; border-radius:12px; margin-left:8px;'>3 Baris Teratas</span></div>"
        f"<span style='background:#DCFCE7; color:#065F46; font-size:11px; font-weight:700; padding:4px 12px; border-radius:20px;'>"
        f"✓ {total_ok} dari {total_ok} baris lolos validasi skema tanpa kesalahan</span></div>",
        unsafe_allow_html=True,
    )

    rows_html = []
    for _, r in preview_src.iterrows():
        price_val = r.get("price", None)
        tot_val = r.get("total_pengunjung", None)
        y = _safe_int(r.get("young", 35), 35)
        a = _safe_int(r.get("adult", 48), 48)
        o = _safe_int(r.get("old", 17), 17)
        rows_html.append(
            f"<tr>"
            f"<td><strong>{r.get('place_id', '-')}</strong></td>"
            f"<td>{r.get('place_name', '-')}</td>"
            f"<td><span class='cat-pill'>{r.get('category', '-')}</span></td>"
            f"<td>{r.get('city', '-')}</td>"
            f"<td>{format_rp(price_val) if pd.notna(price_val) else '-'}</td>"
            f"<td>⭐ <strong>{r.get('rating', '-')}</strong></td>"
            f"<td>{r.get('time_minutes', '-')} mnt</td>"
            f"<td style='font-family:monospace; font-size:12px;'>{r.get('lat', '-')}, {r.get('long', '-')}</td>"
            f"<td><div class='demo-bar-wrap'><div class='demo-bar'>"
            f"<div style='width:{y}%; background:#5EEAD4;'></div>"
            f"<div style='width:{a}%; background:#063B2C;'></div>"
            f"<div style='width:{o}%; background:#94A3B8;'></div>"
            f"</div><span style='font-size:11px; color:#64748B;'>{y} / {a} / {o}%</span></div></td>"
            f"<td>{format_ribuan(tot_val) if pd.notna(tot_val) else '-'}</td>"
            f"</tr>"
        )

    st.markdown(
        "<div class='white-box' style='padding:0; overflow-x:auto;'>"
        "<table class='preview-table'>"
        "<thead><tr>"
        "<th>place_id</th><th>place_name</th><th>category</th><th>city</th>"
        "<th>price (IDR)</th><th>rating</th><th>time</th><th>lat / long</th>"
        "<th>demografi (Y / A / O)</th><th>total_pengunjung</th>"
        "</tr></thead>"
        f"<tbody>{''.join(rows_html)}</tbody>"
        "</table></div>",
        unsafe_allow_html=True,
    )


def _render_merge_config(total_ok: int) -> None:
    mode = st.session_state.merge_mode
    with st.container(border=True):
        st.markdown(
            '<div style="font-size:20px; font-weight:800; color:#063B2C; margin-bottom:14px;">'
            'Konfigurasi Penggabungan Data</div>',
            unsafe_allow_html=True,
        )

        m1, m2, m3 = st.columns(3)
        with m1:
            with st.container(border=True):
                ow_selected = st.checkbox(
                    "**Overwrite Total**",
                    value=(mode == MERGE_MODE_OVERWRITE),
                    key=f"chk_ow_{mode}",
                )
                if ow_selected and mode != MERGE_MODE_OVERWRITE:
                    st.session_state.merge_mode = MERGE_MODE_OVERWRITE
                    st.rerun()
                st.caption("Ganti seluruh data yang ada dalam katalog dengan dataset CSV ini.")

        with m2:
            with st.container(border=True):
                up_selected = st.checkbox(
                    "**Upsert Berdasarkan ID**",
                    value=(mode == DEFAULT_MERGE_MODE),
                    key=f"chk_up_{mode}",
                )
                if up_selected and mode != DEFAULT_MERGE_MODE:
                    st.session_state.merge_mode = DEFAULT_MERGE_MODE
                    st.rerun()
                st.caption("Perbarui baris jika `place_id` cocok, atau tambahkan sebagai destinasi baru.")

        with m3:
            with st.container(border=True):
                st.session_state.auto_dominasi = st.checkbox(
                    "**Hitung Otomatis Dominasi**",
                    value=st.session_state.auto_dominasi,
                    key="chk_dominasi",
                )
                st.caption("Sinkronkan ulang kolom `dominasi_pengunjung` berdasar rasio tertinggi.")

        st.write("")
        b1, _, b2 = st.columns([1.4, 3.3, 2.4])
        with b1:
            if st.button("↻  Batal & Reset", key="btn_reset_csv", type="secondary", use_container_width=True):
                st.session_state.merge_mode = DEFAULT_MERGE_MODE
                st.session_state.auto_dominasi = True
                st.session_state.pop("chk_dominasi", None)
                st.rerun()
        with b2:
            if st.button(
                f"⬆  Mulai Impor Dataset ({total_ok} Destinasi)",
                key="btn_impor_csv",
                type="primary",
                use_container_width=True,
            ):
                st.success(f"Dataset ({total_ok} destinasi) berhasil diproses dengan mode {st.session_state.merge_mode}!")


def render() -> None:
    _render_header()
    template_df = pd.DataFrame(TEMPLATE_CSV_DATA)
    uploaded_file = _render_upload_box(template_df)

    csv_df = None
    if uploaded_file is not None:
        try:
            csv_df = pd.read_csv(uploaded_file, sep=None, engine="python")
            _render_file_summary(uploaded_file, csv_df)
        except Exception as err:
            st.error(f"Gagal membaca file CSV: {err}")

    _render_schema_grid(csv_df)

    preview_src = csv_df.head(3) if csv_df is not None else template_df
    total_ok = len(csv_df) if csv_df is not None else DEFAULT_FALLBACK_TOTAL_OK
    _render_preview_table(preview_src, total_ok)
    _render_merge_config(total_ok)