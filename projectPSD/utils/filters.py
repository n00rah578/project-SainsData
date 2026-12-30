import pandas as pd
from backend.services.recommendation_service import get_recommendations

RATING_THRESHOLDS = {
    "4.5+": 4.5,
    "4.7+": 4.7,
    "4.8+": 4.8,
}

SORT_CONFIG = {
    "Rating Tertinggi": ("rating", False),
    "Harga Termurah": ("harga", True),
    "Harga Termahal": ("harga", False),
    "Nama (A-Z)": ("nama", True),
}


def filter_and_sort_wisata(
    df: pd.DataFrame,
    kategori: str,
    kota: str,
    harga: str,
    rating: str,
    urut: str,
    search_query: str = "",
) -> pd.DataFrame:
    result, _ = get_recommendations(
        df,
        kategori=kategori,
        kota=kota,
        harga=harga,
        rating=rating,
        urut=urut,
        search_query=search_query,
        model=None,  # Nanti diganti load_svd_model() dari backend/repositories/model_repo.py
    )
    return result