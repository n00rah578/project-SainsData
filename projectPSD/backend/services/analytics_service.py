from typing import Any
import pandas as pd
from backend.services.recommendation_service import filter_destinations


def get_highest_rated(
    df: pd.DataFrame,
    kota: str = "Semua Kota",
    kategori: str = "Semua Kategori",
    top_n: int = 12,
) -> pd.DataFrame:
    subset = filter_destinations(df, kategori=kategori, kota=kota)
    if subset.empty:
        return subset
    return (
        subset.sort_values(
            by=["rating", "total_pengunjung", "nama"],
            ascending=[False, False, True],
        )
        .head(top_n)
        .reset_index(drop=True)
    )


def get_travel_insights(df: pd.DataFrame) -> dict[str, Any]:
    if df.empty:
        return {
            "kpis": {
                "total_destinasi": 0,
                "total_responden": 0,
                "rata_rata_rating": 0.0,
                "jumlah_gratis": 0,
                "persen_gratis": 0.0,
                "jumlah_kota": 0,
                "jumlah_kategori": 0,
            },
            "per_kategori": pd.DataFrame(),
            "per_kota": pd.DataFrame(),
            "per_dominasi_usia": pd.DataFrame(),
            "kota_kategori_matrix": pd.DataFrame(),
        }

    total_dest = len(df)
    gratis_cnt = int((df["harga"] == 0).sum())
    kpis = {
        "total_destinasi": total_dest,
        "total_responden": int(df["total_pengunjung"].fillna(0).sum()),
        "rata_rata_rating": round(float(df["rating"].mean()), 2),
        "jumlah_gratis": gratis_cnt,
        "persen_gratis": round(gratis_cnt / total_dest * 100, 1),
        "jumlah_kota": int(df["kota"].nunique()),
        "jumlah_kategori": int(df["kategori"].nunique()),
    }

    per_kategori = (
        df.groupby("kategori", as_index=False)
        .agg(
            jumlah=("place_id", "count"),
            rata_rating=("rating", "mean"),
            rata_harga=("harga", "mean"),
        )
        .sort_values("jumlah", ascending=False)
        .round({"rata_rating": 2, "rata_harga": 0})
        .reset_index(drop=True)
    )

    per_kota = (
        df.groupby("kota", as_index=False)
        .agg(
            jumlah=("place_id", "count"),
            rata_rating=("rating", "mean"),
            rata_harga=("harga", "mean"),
        )
        .sort_values("jumlah", ascending=False)
        .round({"rata_rating": 2, "rata_harga": 0})
        .reset_index(drop=True)
    )

    per_dominasi = (
        df["dominasi_pengunjung"]
        .value_counts()
        .rename_axis("dominasi_pengunjung")
        .reset_index(name="jumlah")
    )

    return {
        "kpis": kpis,
        "per_kategori": per_kategori,
        "per_kota": per_kota,
        "per_dominasi_usia": per_dominasi,
        "kota_kategori_matrix": pd.crosstab(df["kota"], df["kategori"]),
    }