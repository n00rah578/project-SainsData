import pandas as pd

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
) -> pd.DataFrame:
    result = df.copy()

    if kategori and kategori != "Semua Kategori":
        result = result[result["kategori"] == kategori]

    if kota != "Semua Kota":
        result = result[result["kota"] == kota]

    if harga == "< Rp 30.000":
        result = result[result["harga"] < 30000]
    elif harga == "Rp 30.000 - Rp 100.000":
        result = result[(result["harga"] >= 30000) & (result["harga"] <= 100000)]
    elif harga == "> Rp 100.000":
        result = result[result["harga"] > 100000]

    min_rating = RATING_THRESHOLDS.get(rating)
    if min_rating is not None:
        result = result[result["rating"] >= min_rating]

    sort_col, ascending = SORT_CONFIG.get(urut, ("rating", False))
    return result.sort_values(by=sort_col, ascending=ascending)