import pandas as pd
import streamlit as st
from components.destination_card import render_destination_card
from components.filter_bar import render_filter_bar
from utils.filters import filter_and_sort_wisata


def render(df: pd.DataFrame) -> None:
    st.markdown('<div class="hero-title">Rekomendasi Tempat<br>Wisata</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle">Jelajahi dan temukan destinasi wisata terbaik di seluruh '
        'Indonesia dengan informasi harga tiket, ulasan pengunjung, dan lokasi akurat.</div>',
        unsafe_allow_html=True,
    )

    filters = render_filter_bar(df)
    filtered_df = filter_and_sort_wisata(df, **filters)

    st.write("")
    col_h1, col_h2 = st.columns([4, 1])
    with col_h1:
        st.markdown("### Daftar Destinasi Wisata")
        st.caption(f"Menampilkan {len(filtered_df)} tempat wisata pilihan berdasarkan ulasan dan data pengunjung.")
    with col_h2:
        st.markdown(
            f"<div style='text-align:right; margin-top:20px; color:#64748B; font-size:13px;'>"
            f"Total {len(filtered_df)} destinasi</div>",
            unsafe_allow_html=True,
        )

    if filtered_df.empty:
        st.warning("Tidak ada destinasi yang sesuai dengan filter kamu.")
        return

    for start in range(0, len(filtered_df), 3):
        cols = st.columns(3)
        chunk = filtered_df.iloc[start:start + 3]
        for idx, (_, row) in enumerate(chunk.iterrows()):
            with cols[idx]:
                render_destination_card(row.to_dict())
        st.write("")