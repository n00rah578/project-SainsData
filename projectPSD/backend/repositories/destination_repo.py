from pathlib import Path
import pandas as pd
import streamlit as st
from config.paths import PLACES_CSV, RATINGS_CSV


@st.cache_data(show_spinner=False)
def _read_csv_cached(path_str: str) -> pd.DataFrame:
    return pd.read_csv(path_str)


def load_places_raw(path: Path = PLACES_CSV) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"File dataset tempat wisata tidak ditemukan: {path}")
    return _read_csv_cached(str(path)).copy()


def load_ratings_raw(path: Path = RATINGS_CSV) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"File dataset rating tidak ditemukan: {path}")
    return _read_csv_cached(str(path)).copy()


def clear_dataset_cache() -> None:
    _read_csv_cached.clear()

def load_user_ids(path: Path = RATINGS_CSV) -> list[int]:
    """Ambil daftar User_Id terurut untuk referensi simulasi"""
    df = load_ratings_raw(path)
    if "User_Id" not in df.columns:
        return []
    return sorted(df["User_Id"].dropna().astype(int).unique().tolist())