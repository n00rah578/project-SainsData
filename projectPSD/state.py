import streamlit as st
from config.constants import DEFAULT_MERGE_MODE
from data.mock_data import MOCK_WISATA


def init_session_state() -> None:
    defaults = {
        "page": "Explore Destinations",
        "selected_wisata": None,
        "merge_mode": DEFAULT_MERGE_MODE,
        "auto_dominasi": True,
        "data_wisata": [dict(item) for item in MOCK_WISATA],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def navigate_to(page_name: str) -> None:
    st.session_state.page = page_name
    st.session_state.selected_wisata = None
    st.rerun()


def select_destination(item: dict | None) -> None:
    st.session_state.selected_wisata = item
    st.rerun()