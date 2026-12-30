import pandas as pd
from backend.schemas.destination import AGE_RAW_COLS, RAW_SCHEMA_COLUMNS, ValidationResult

INDONESIA_LAT_RANGE = (-11.0, 6.0)
INDONESIA_LON_RANGE = (95.0, 141.0)
JAVA_CITIES = {"Jakarta", "Bandung", "Semarang", "Yogyakarta", "Surabaya"}


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()
    result.columns = [str(c).replace("\ufeff", "").strip() for c in result.columns]
    return result


def validate_places_csv(df: pd.DataFrame) -> ValidationResult:
    cleaned = normalize_columns(df)
    errors: list[str] = []
    warnings: list[str] = []

    missing_cols = [col for col in RAW_SCHEMA_COLUMNS if col not in cleaned.columns]
    if missing_cols:
        errors.append(f"Kolom wajib belum lengkap: {', '.join(missing_cols)}")
        return ValidationResult(
            is_valid=False,
            missing_columns=missing_cols,
            invalid_rows=len(cleaned),
            duplicate_ids=0,
            errors=errors,
            warnings=warnings,
            cleaned_df=None,
        )

    if cleaned.empty:
        errors.append("File CSV tidak memiliki baris data.")
        return ValidationResult(
            is_valid=False,
            missing_columns=[],
            invalid_rows=0,
            duplicate_ids=0,
            errors=errors,
            warnings=warnings,
            cleaned_df=cleaned,
        )

    pid = pd.to_numeric(cleaned["Place_Id"], errors="coerce")
    price = pd.to_numeric(cleaned["Price"], errors="coerce")
    rating = pd.to_numeric(cleaned["Rating"], errors="coerce")
    lat = pd.to_numeric(cleaned["Lat"], errors="coerce")
    lon = pd.to_numeric(cleaned["Long"], errors="coerce")
    age_df = cleaned[list(AGE_RAW_COLS)].apply(pd.to_numeric, errors="coerce")
    total_col = pd.to_numeric(cleaned["Total_Pengunjung"], errors="coerce")

    bad_pid = pid.isna()
    bad_price = price.isna() | (price < 0)
    bad_rating = rating.isna() | (rating < 1.0) | (rating > 5.0)
    bad_coords = (
        lat.isna() | lon.isna()
        | (lat < INDONESIA_LAT_RANGE[0]) | (lat > INDONESIA_LAT_RANGE[1])
        | (lon < INDONESIA_LON_RANGE[0]) | (lon > INDONESIA_LON_RANGE[1])
    )
    bad_age = age_df.isna().any(axis=1) | (age_df < 0).any(axis=1)

    invalid_rows = int((bad_pid | bad_price | bad_rating | bad_coords | bad_age).sum())

    if bad_pid.any():
        errors.append(f"{int(bad_pid.sum())} baris memiliki Place_Id tidak valid / kosong.")
    if bad_price.any():
        errors.append(f"{int(bad_price.sum())} baris memiliki Price negatif atau bukan angka.")
    if bad_rating.any():
        errors.append(f"{int(bad_rating.sum())} baris memiliki Rating di luar rentang 1–5.")
    if bad_coords.any():
        errors.append(f"{int(bad_coords.sum())} baris memiliki koordinat Lat/Long kosong atau di luar Indonesia.")
    if bad_age.any():
        errors.append(f"{int(bad_age.sum())} baris memiliki nilai demografi usia kosong atau negatif.")

    duplicate_ids = int(pid.dropna().duplicated().sum())
    if duplicate_ids > 0:
        warnings.append(f"Ditemukan {duplicate_ids} Place_Id duplikat (mode Upsert akan memakai baris terakhir).")

    java_anomaly = (
        cleaned["City"].astype(str).str.strip().isin(JAVA_CITIES)
        & ((lat > -5.5) | (lat < -9.0))
        & ~bad_coords
    )
    if java_anomaly.any():
        names = cleaned.loc[java_anomaly, "Place_Name"].astype(str).tolist()[:3]
        warnings.append(
            f"{int(java_anomaly.sum())} destinasi kota Pulau Jawa memiliki koordinat di luar batas Jawa "
            f"(cek peta): {', '.join(names)}."
        )

    age_sum = age_df.fillna(0).sum(axis=1)
    mismatch_total = (total_col.fillna(-1) != age_sum) & ~bad_age
    if mismatch_total.any():
        warnings.append(
            f"{int(mismatch_total.sum())} baris memiliki Total_Pengunjung tidak sama dengan jumlah 3 kelompok usia."
        )

    return ValidationResult(
        is_valid=(len(errors) == 0),
        missing_columns=[],
        invalid_rows=invalid_rows,
        duplicate_ids=duplicate_ids,
        errors=errors,
        warnings=warnings,
        cleaned_df=cleaned,
    )