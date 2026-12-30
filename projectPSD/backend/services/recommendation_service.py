from typing import Any
import numpy as np
import pandas as pd

RATING_THRESHOLDS = {"4.5+": 4.5, "4.7+": 4.7, "4.8+": 4.8}
SORT_CONFIG = {
    "Rating Tertinggi": ("rating", False),
    "Harga Termurah": ("harga", True),
    "Harga Termahal": ("harga", False),
    "Nama (A-Z)": ("nama", True),
}


def filter_destinations(
    df: pd.DataFrame,
    kategori: str = "Semua Kategori",
    kota: str = "Semua Kota",
    harga: str = "Semua Harga",
    rating: str = "Semua Rating",
    search_query: str = "",
    max_price: int | None = None,
) -> pd.DataFrame:
    result = df.copy()
    if result.empty:
        return result

    if kategori and kategori != "Semua Kategori":
        result = result[result["kategori"] == kategori]

    if kota and kota != "Semua Kota":
        result = result[result["kota"] == kota]

    if max_price is not None:
        result = result[result["harga"] <= max_price]
    elif harga == "< Rp 30.000":
        result = result[result["harga"] < 30000]
    elif harga == "Rp 30.000 - Rp 100.000":
        result = result[(result["harga"] >= 30000) & (result["harga"] <= 100000)]
    elif harga == "> Rp 100.000":
        result = result[result["harga"] > 100000]

    min_rating = RATING_THRESHOLDS.get(rating)
    if min_rating is not None:
        result = result[result["rating"] >= min_rating]

    query = (search_query or "").strip().lower()
    if query:
        haystack = (
            result["nama"].fillna("").astype(str).str.lower() + " "
            + result["kota"].fillna("").astype(str).str.lower() + " "
            + result["kategori"].fillna("").astype(str).str.lower() + " "
            + result["deskripsi"].fillna("").astype(str).str.lower()
        )
        result = result[haystack.str.contains(query, regex=False)]

    return result


def get_valid_map_points(df: pd.DataFrame) -> pd.DataFrame:
    """Saring baris dengan koordinat valid agar peta Folium tidak crash."""
    if df.empty:
        return df.copy()
    return df.dropna(subset=["lat", "lon"]).copy()


def get_recommendations(
    df: pd.DataFrame,
    kategori: str = "Semua Kategori",
    kota: str = "Semua Kota",
    harga: str = "Semua Harga",
    rating: str = "Semua Rating",
    urut: str = "Rating Tertinggi",
    search_query: str = "",
    max_price: int | None = None,
    user_id: int | None = None,
    model: Any | None = None,
    top_n: int | None = None,
) -> tuple[pd.DataFrame, str]:
    """Mengembalikan (DataFrame_terurut, score_source: 'empty'|'fallback'|'svd'|'svd_cold_start')."""
    filtered = filter_destinations(
        df,
        kategori=kategori,
        kota=kota,
        harga=harga,
        rating=rating,
        search_query=search_query,
        max_price=max_price,
    )
    if filtered.empty:
        filtered["pred_rating"] = pd.Series(dtype=float)
        return filtered, "empty"

    score_source = "fallback"
    filtered = filtered.copy()

    if model is not None and user_id is not None and urut == "Rekomendasi SVD":
        uid = int(user_id)
        scores = [float(model.predict(uid, int(iid)).est) for iid in filtered["place_id"]]
        filtered["pred_rating"] = [round(s, 3) for s in scores]

        trainset = getattr(model, "trainset", None)
        known_user = False
        if trainset is not None:
            try:
                known_user = trainset.knows_user(trainset.to_inner_uid(uid))
            except ValueError:
                known_user = False

        score_source = "svd" if known_user else "svd_cold_start"
        filtered = filtered.sort_values(
            by=["pred_rating", "rating", "total_pengunjung"],
            ascending=[False, False, False],
        )
    else:
        filtered["pred_rating"] = np.nan
        if urut == "Rekomendasi SVD":
            filtered = filtered.sort_values(
                by=["rating", "total_pengunjung", "nama"],
                ascending=[False, False, True],
            )
        else:
            sort_col, ascending = SORT_CONFIG.get(urut, ("rating", False))
            filtered = filtered.sort_values(by=sort_col, ascending=ascending)

    if top_n is not None and top_n > 0:
        filtered = filtered.head(top_n)

    return filtered.reset_index(drop=True), score_source