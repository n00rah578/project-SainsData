from dataclasses import dataclass
import pandas as pd
import numpy as np

# Skema asli 16 kolom hasil preprocessing_dan_demografi.ipynb
RAW_SCHEMA_COLUMNS = (
    "Place_Id", "Place_Name", "Description", "Category",
    "City", "Price", "Rating", "Time_Minutes",
    "Coordinate", "Lat", "Long", "Muda (23-30)",
    "Remaja (18-22)", "Tua (31-40)", "Total_Pengunjung", "Dominasi_Pengunjung",
)

AGE_RAW_COLS = ("Remaja (18-22)", "Muda (23-30)", "Tua (31-40)")

# Pemetaan ke key yang sudah dipakai komponen frontend saat ini
CSV_TO_UI_MAP = {
    "Place_Id": "place_id",
    "Place_Name": "nama",
    "Description": "deskripsi",
    "Category": "kategori",
    "City": "kota",
    "Price": "harga",
    "Rating": "rating",
    "Time_Minutes": "time_minutes",
    "Coordinate": "coordinates",
    "Lat": "lat",
    "Long": "lon",
    "Remaja (18-22)": "remaja_cnt",
    "Muda (23-30)": "muda_cnt",
    "Tua (31-40)": "tua_cnt",
    "Total_Pengunjung": "total_pengunjung",
    "Dominasi_Pengunjung": "dominasi_pengunjung",
}

AGE_COUNT_COLS = ("remaja_cnt", "muda_cnt", "tua_cnt")


@dataclass
class ValidationResult:
    is_valid: bool
    missing_columns: list[str]
    invalid_rows: int
    duplicate_ids: int
    errors: list[str]
    warnings: list[str]
    cleaned_df: pd.DataFrame | None = None


def adapt_places_to_ui(df: pd.DataFrame) -> pd.DataFrame:
    """Konversi places_with_demographics.csv asli ke skema yang siap dipakai UI."""
    adapted = df.rename(columns=CSV_TO_UI_MAP).copy()

    # Pastikan tipe numerik aman
    adapted["place_id"] = pd.to_numeric(adapted["place_id"], errors="coerce").astype("Int64")
    for col in ("harga", "rating", "time_minutes", "lat", "lon", "remaja_cnt", "muda_cnt", "tua_cnt", "total_pengunjung"):
        if col in adapted.columns:
            adapted[col] = pd.to_numeric(adapted[col], errors="coerce")

    # Hitung persentase usia agar bar chart CSS akurat
    total = adapted["total_pengunjung"].fillna(0).astype(float)
    safe_total = total.replace(0.0, np.nan)
    adapted["young"] = (adapted["remaja_cnt"].fillna(0).astype(float) / safe_total * 100).fillna(0.0).round(1)
    adapted["adult"] = (adapted["muda_cnt"].fillna(0).astype(float) / safe_total * 100).fillna(0.0).round(1)
    adapted["old"] = (adapted["tua_cnt"].fillna(0).astype(float) / safe_total * 100).fillna(0.0).round(1)

    # Field tampilan yang masih dibaca destination_card.py / detail_view.py
    adapted["durasi"] = adapted["time_minutes"].apply(
        lambda x: f"{int(x)} menit" if pd.notna(x) else "-"
    )
    adapted["pengunjung"] = total.astype(int).apply(lambda x: f"{x:,}".replace(",", "."))
    adapted["ulasan"] = total.astype(int).apply(lambda x: f"{x} responden")

    # Hapus spasi berlebih dan pastikan tidak crash
    adapted["deskripsi"] = adapted["deskripsi"].fillna("Tidak ada deskripsi.").astype(str)
    return adapted