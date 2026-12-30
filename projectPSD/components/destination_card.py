import streamlit as st
from state import select_destination
from utils.formatters import format_rp, get_kat_class


def render_destination_card(item: dict) -> None:
    kat_class = get_kat_class(item["kategori"])
    st.markdown(
        f"<div class='dest-card'><div>"
        f"<div class='card-header'><span class='badge-kat {kat_class}'>{item['kategori']}</span>"
        f"<span class='badge-rating'>⭐ {item['rating']}</span></div>"
        f"<div class='card-title'>{item['nama']}</div>"
        f"<div class='card-meta'><span class='meta-lokasi'>📍 {item['kota']}</span>"
        f"<span class='meta-harga'>{format_rp(item['harga'])}</span></div>"
        f"<div class='card-desc'>{item['deskripsi']}</div>"
        f"</div></div>",
        unsafe_allow_html=True,
    )

    btn_key = f"btn_{item.get('place_id', item['nama'])}"
    if st.button("Lihat Detail →", key=btn_key, type="primary", use_container_width=True):
        select_destination(item)