import pandas as pd
from backend.schemas.destination import AGE_RAW_COLS, RAW_SCHEMA_COLUMNS
from backend.validators.csv_validator import normalize_columns
from config.constants import DEFAULT_MERGE_MODE, MERGE_MODE_OVERWRITE


def _merge_overwrite(existing_df: pd.DataFrame, new_df: pd.DataFrame) -> pd.DataFrame:
    return new_df.copy().reset_index(drop=True)


def _merge_upsert(existing_df: pd.DataFrame, new_df: pd.DataFrame) -> pd.DataFrame:
    combined = pd.concat([existing_df, new_df], ignore_index=True)
    return combined.drop_duplicates(subset=["Place_Id"], keep="last").reset_index(drop=True)


MERGE_STRATEGIES = {
    MERGE_MODE_OVERWRITE: _merge_overwrite,
    DEFAULT_MERGE_MODE: _merge_upsert,
}


def compute_demographics_summary(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    for col in AGE_RAW_COLS:
        result[col] = pd.to_numeric(result[col], errors="coerce").fillna(0).astype(int)
    age_values = result[list(AGE_RAW_COLS)]
    totals = age_values.sum(axis=1)
    result["Total_Pengunjung"] = totals.astype(int)
    dominance = age_values.idxmax(axis=1)
    result["Dominasi_Pengunjung"] = dominance.where(totals > 0, "Belum Ada Data")
    return result


def ingest_dataset(
    existing_df: pd.DataFrame,
    new_df: pd.DataFrame,
    mode: str = DEFAULT_MERGE_MODE,
    auto_calc_dominance: bool = True,
) -> pd.DataFrame:
    """Gabungkan dataset kanonis 16 kolom; pastikan new_df sudah lolos validate_places_csv()."""
    strategy = MERGE_STRATEGIES.get(mode)
    if strategy is None:
        raise ValueError(f"Mode penggabungan tidak dikenal: {mode}")

    src_new = normalize_columns(new_df)[list(RAW_SCHEMA_COLUMNS)].copy()
    src_new["Place_Id"] = pd.to_numeric(src_new["Place_Id"], errors="raise").astype(int)

    src_existing = normalize_columns(existing_df)[list(RAW_SCHEMA_COLUMNS)].copy()
    src_existing["Place_Id"] = pd.to_numeric(src_existing["Place_Id"], errors="raise").astype(int)

    merged = strategy(src_existing, src_new)
    return compute_demographics_summary(merged) if auto_calc_dominance else merged