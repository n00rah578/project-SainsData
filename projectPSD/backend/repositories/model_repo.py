import pickle
from pathlib import Path
from typing import Any
import streamlit as st
from config.paths import MODEL_PATH


@st.cache_resource(show_spinner=False)
def load_svd_model(path: Path = MODEL_PATH) -> Any | None:
    """Muat model SVD sekali ke memori, kembalikan None jika file belum tersedia."""
    if not path.exists():
        return None
    with open(path, "rb") as f:
        return pickle.load(f)