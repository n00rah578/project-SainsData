import pandas as pd
import streamlit as st
from config.constants import (
    CATEGORY_OPTIONS,
    PRICE_OPTIONS,
    RATING_OPTIONS,
    SORT_OPTIONS,
)


def _filter_label(text: str) -> None:
    st.markdown(
        f"<div style='color:#000000; font-weight:600; font-size:14px; margin-bottom:5px;'>{text}</div>",
        unsafe_allow_html=True,
    )


def render_filter_bar(df: pd.DataFrame) -> dict:
    with st.container(border=True):
        kategori = st.pills(
            "Kategori",
            CATEGORY_OPTIONS,
            default="Semua Kategori",
            label_visibility="collapsed",
        )
        col_f1, col_f2, col_f3, col_f4 = st.columns(4)

        with col_f1:
            _filter_label("📍 Kota / Daerah")
            kota_opsi = ["Semua Kota"] + sorted(df["kota"].unique().tolist())
            kota = st.selectbox("kota_filter", kota_opsi, label_visibility="collapsed")

        with col_f2:
            _filter_label("💵 Rentang Harga")
            harga = st.selectbox("harga_filter", PRICE_OPTIONS, label_visibility="collapsed")

        with col_f3:
            _filter_label("⭐ Rating Minimum")
            rating = st.selectbox("rating_filter", RATING_OPTIONS, label_visibility="collapsed")

        with col_f4:
            _filter_label("⇅ Urutkan")
            urut = st.selectbox("urut_filter", SORT_OPTIONS, label_visibility="collapsed")

    return {
        "kategori": kategori,
        "kota": kota,
        "harga": harga,
        "rating": rating,
        "urut": urut,
    }