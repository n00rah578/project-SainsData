import pandas as pd
import streamlit as st
from backend.repositories.destination_repo import load_places_raw
from backend.schemas.destination import adapt_places_to_ui
from config.constants import DEFAULT_MERGE_MODE
from data.mock_data import MOCK_WISATA


def init_session_state() -> None:
    if "places_raw_df" not in st.session_state:
        try:
            raw_df = load_places_raw()
            ui_records = adapt_places_to_ui(raw_df).to_dict(orient="records")
            load_error = None
        except Exception as err:
            raw_df = pd.DataFrame()
            ui_records = [dict(item) for item in MOCK_WISATA]
            load_error = str(err)

        st.session_state.places_raw_df = raw_df
        st.session_state.data_wisata = ui_records
        st.session_state.data_load_error = load_error

    defaults = {
        "page": "Explore Destinations",
        "selected_wisata": None,
        "merge_mode": DEFAULT_MERGE_MODE,
        "auto_dominasi": True,
        "saved_ids": [],
        "selected_user_id": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def apply_ingested_dataset(new_raw_df: pd.DataFrame) -> None:
    """Perbarui state kanonis + tampilan UI setelah impor CSV sukses."""
    st.session_state.places_raw_df = new_raw_df
    st.session_state.data_wisata = adapt_places_to_ui(new_raw_df).to_dict(orient="records")
    st.session_state.selected_wisata = None


def navigate_to(page_name: str) -> None:
    st.session_state.page = page_name
    st.session_state.selected_wisata = None
    st.rerun()


def select_destination(item: dict | None) -> None:
    st.session_state.selected_wisata = item
    st.rerun()