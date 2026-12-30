import sys
from pathlib import Path
import numpy as np
import pandas as pd

# Pastikan folder projectPSD/ selalu terbaca saat import
PROJECT_DIR = Path(__file__).resolve().parents[1]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from config.constants import DEFAULT_MERGE_MODE, MERGE_MODE_OVERWRITE
from config.paths import MODEL_PATH, PLACES_CSV, RATINGS_CSV
from backend.repositories.destination_repo import (
    clear_dataset_cache,
    load_places_raw,
    load_ratings_raw,
    load_user_ids,
)
from backend.repositories.model_repo import load_svd_model
from backend.schemas.destination import adapt_places_to_ui
from backend.services.analytics_service import get_highest_rated, get_travel_insights
from backend.services.bookmark_service import (
    get_saved_destinations,
    is_bookmarked,
    toggle_bookmark,
)
from backend.services.csv_ingestion_service import ingest_dataset
from backend.services.recommendation_service import (
    get_recommendations,
    get_valid_map_points,
)
from backend.validators.csv_validator import validate_places_csv
from utils.filters import filter_and_sort_wisata


class _FakePred:
    def __init__(self, est: float):
        self.est = est


class _FakeTrainset:
    def to_inner_uid(self, uid: int) -> int:
        if uid == 1:
            return 0
        raise ValueError("unknown user")

    def knows_user(self, inner_uid: int) -> bool:
        return inner_uid == 0


class _FakeSVDModel:
    """Tiruan model SVD untuk menguji alur skor prediksi & cold-start sebelum model.pkl ada."""
    trainset = _FakeTrainset()

    def predict(self, uid: int, iid: int) -> _FakePred:
        return _FakePred(4.9 if iid == 5 else 2.5)


def test_paths_and_repos():
    assert PLACES_CSV.exists(), f"Tidak ditemukan: {PLACES_CSV}"
    assert RATINGS_CSV.exists(), f"Tidak ditemukan: {RATINGS_CSV}"

    clear_dataset_cache()
    raw_places = load_places_raw()
    raw_ratings = load_ratings_raw()
    user_ids = load_user_ids()

    assert raw_places.shape == (437, 16), f"Shape places tak terduga: {raw_places.shape}"
    assert raw_ratings.shape == (9921, 3), f"Shape ratings tak terduga: {raw_ratings.shape}"
    assert len(user_ids) == 300 and user_ids[0] == 1 and user_ids[-1] == 300

    # Aman baik sebelum maupun sesudah model.pkl dibuat
    model = load_svd_model()
    if MODEL_PATH.exists():
        assert model is not None, "model.pkl ada tetapi gagal dimuat."
    else:
        assert model is None, "Seharusnya None jika model.pkl belum tersedia."
    return raw_places


def test_schema_adapter(raw_places: pd.DataFrame):
    ui_df = adapt_places_to_ui(raw_places)
    monas = ui_df.loc[ui_df["place_id"] == 1].iloc[0]
    assert (monas["young"], monas["adult"], monas["old"]) == (33.3, 38.9, 27.8)
    assert monas["durasi"] == "15 menit"
    assert monas["ulasan"] == "18 responden"

    # Edge case: total pengunjung 0, Time_Minutes & Description kosong
    zero_row = raw_places.iloc[[0]].copy()
    zero_row[["Remaja (18-22)", "Muda (23-30)", "Tua (31-40)", "Total_Pengunjung"]] = 0
    zero_row["Time_Minutes"] = np.nan
    zero_row["Description"] = np.nan
    zero_ui = adapt_places_to_ui(zero_row).iloc[0]
    assert (zero_ui["young"], zero_ui["adult"], zero_ui["old"]) == (0.0, 0.0, 0.0)
    assert zero_ui["durasi"] == "-"
    assert zero_ui["deskripsi"] == "Tidak ada deskripsi."
    return ui_df


def test_csv_validator(raw_places: pd.DataFrame):
    # 1. CSV asli harus valid dengan 1 peringatan koordinat Pelabuhan Marina
    res_ok = validate_places_csv(raw_places)
    assert res_ok.is_valid and res_ok.invalid_rows == 0
    assert any("Pelabuhan Marina" in w for w in res_ok.warnings)

    # 2. BOM Excel + kolom kurang
    bad_cols = pd.DataFrame({"\ufeffPlace_Id": [1], "Place_Name": ["Uji"]})
    res_missing = validate_places_csv(bad_cols)
    assert not res_missing.is_valid and len(res_missing.missing_columns) == 14

    # 3. CSV kosong
    assert not validate_places_csv(raw_places.iloc[0:0]).is_valid

    # 4. Data kotor (harga negatif, rating > 5, lat NaN, usia negatif, ID duplikat)
    dirty = raw_places.head(2).copy()
    dirty.loc[0, "Price"] = -5000
    dirty.loc[0, "Rating"] = 6.0
    dirty.loc[1, "Lat"] = np.nan
    dirty.loc[1, "Remaja (18-22)"] = -1
    dirty.loc[1, "Place_Id"] = dirty.loc[0, "Place_Id"]
    res_dirty = validate_places_csv(dirty)
    assert not res_dirty.is_valid
    assert res_dirty.invalid_rows == 2
    assert res_dirty.duplicate_ids == 1
    assert len(res_dirty.errors) == 4


def test_csv_ingestion(raw_places: pd.DataFrame):
    # Upsert: update ID=1 (usia 0 -> "Belum Ada Data") + tambah ID=9999
    upd = raw_places.iloc[[0]].copy()
    upd["Place_Name"] = "Monas Baru"
    upd[["Remaja (18-22)", "Muda (23-30)", "Tua (31-40)"]] = 0

    new_item = raw_places.iloc[[0]].copy()
    new_item["Place_Id"] = 9999
    new_item["Place_Name"] = "Destinasi Uji"

    upserted = ingest_dataset(
        raw_places,
        pd.concat([upd, new_item]),
        mode=DEFAULT_MERGE_MODE,
        auto_calc_dominance=True,
    )
    assert len(upserted) == 438
    assert upserted.loc[upserted["Place_Id"] == 1, "Place_Name"].iloc[0] == "Monas Baru"
    assert upserted.loc[upserted["Place_Id"] == 1, "Dominasi_Pengunjung"].iloc[0] == "Belum Ada Data"
    assert upserted.loc[upserted["Place_Id"] == 9999, "Place_Name"].iloc[0] == "Destinasi Uji"

    # Overwrite & opsi auto_calc_dominance=False
    overwritten = ingest_dataset(raw_places, raw_places.head(2), mode=MERGE_MODE_OVERWRITE)
    assert len(overwritten) == 2

    manual = ingest_dataset(
        raw_places,
        upd.assign(Dominasi_Pengunjung="Manual"),
        mode=MERGE_MODE_OVERWRITE,
        auto_calc_dominance=False,
    )
    assert manual["Dominasi_Pengunjung"].iloc[0] == "Manual"

    # Mode salah wajib melempar ValueError
    try:
        ingest_dataset(raw_places, raw_places.head(1), mode="Mode Tidak Ada")
        raise AssertionError("Seharusnya melempar ValueError")
    except ValueError:
        pass


def test_recommendation_and_filters(ui_df: pd.DataFrame):
    # Filter kosong, harga gratis, rentang harga, threshold rating, dan pencarian
    empty_df, empty_src = get_recommendations(ui_df, kota="Bandung", kategori="Bahari")
    assert empty_df.empty and empty_src == "empty"

    assert len(get_recommendations(ui_df, max_price=0)[0]) == 137
    assert len(get_recommendations(ui_df, harga="< Rp 30.000")[0]) == 357
    assert len(get_recommendations(ui_df, harga="Rp 30.000 - Rp 100.000")[0]) == 56
    assert len(get_recommendations(ui_df, harga="> Rp 100.000")[0]) == 24
    assert len(get_recommendations(ui_df, rating="4.5+")[0]) == 228
    assert len(get_recommendations(ui_df, rating="4.7+")[0]) == 55
    assert len(get_recommendations(ui_df, rating="4.8+")[0]) == 18
    assert "Candi Borobudur" in get_recommendations(ui_df, search_query="borobudur")[0]["nama"].tolist()

    # Fallback saat model=None
    fb_df, fb_src = get_recommendations(
        ui_df, kota="Yogyakarta", urut="Rekomendasi SVD", model=None, top_n=3
    )
    assert len(fb_df) == 3 and fb_src == "fallback"

    # Simulasi alur SVD (user dikenal vs cold-start)
    fake_model = _FakeSVDModel()
    svd_df, svd_src = get_recommendations(
        ui_df, urut="Rekomendasi SVD", user_id=1, model=fake_model, top_n=3
    )
    assert svd_src == "svd" and svd_df.iloc[0]["place_id"] == 5 and svd_df.iloc[0]["pred_rating"] == 4.9

    _, cold_src = get_recommendations(
        ui_df, urut="Rekomendasi SVD", user_id=999, model=fake_model, top_n=3
    )
    assert cold_src == "svd_cold_start"

    # Penanganan koordinat NaN untuk peta Folium
    nan_coords = ui_df.head(3).copy()
    nan_coords.loc[0, "lat"] = np.nan
    assert len(get_valid_map_points(nan_coords)) == 2

    # Uji wrapper utils/filters.py
    wrapped = filter_and_sort_wisata(
        ui_df,
        kategori="Budaya",
        kota="Yogyakarta",
        harga="Semua Harga",
        rating="4.5+",
        urut="Rating Tertinggi",
    )
    assert len(wrapped) == 20 and "pred_rating" in wrapped.columns


def test_analytics(ui_df: pd.DataFrame):
    top3 = get_highest_rated(ui_df, top_n=3)
    assert len(top3) == 3 and top3.iloc[0]["rating"] == 5.0
    assert get_highest_rated(ui_df, kota="Bandung", kategori="Bahari").empty

    insights = get_travel_insights(ui_df)
    assert insights["kpis"] == {
        "total_destinasi": 437,
        "total_responden": 9921,
        "rata_rata_rating": 4.44,
        "jumlah_gratis": 137,
        "persen_gratis": 31.4,
        "jumlah_kota": 5,
        "jumlah_kategori": 6,
    }
    assert get_travel_insights(ui_df.iloc[0:0])["kpis"]["total_destinasi"] == 0


def test_bookmarks(ui_df: pd.DataFrame):
    saved = toggle_bookmark([], 1)
    assert is_bookmarked(saved, 1) and not is_bookmarked(saved, 2)
    saved = toggle_bookmark(saved, 2)
    saved = toggle_bookmark(saved, 1)
    assert saved == [2]
    assert get_saved_destinations(ui_df, saved)["nama"].tolist() == ["Kota Tua"]
    assert get_saved_destinations(ui_df, []).empty


def main():
    raw_places = test_paths_and_repos()
    print("[OK] 1/7 config/paths.py & repositories/")

    ui_df = test_schema_adapter(raw_places)
    print("[OK] 2/7 backend/schemas/destination.py")

    test_csv_validator(raw_places)
    print("[OK] 3/7 backend/validators/csv_validator.py")

    test_csv_ingestion(raw_places)
    print("[OK] 4/7 backend/services/csv_ingestion_service.py")

    test_recommendation_and_filters(ui_df)
    print("[OK] 5/7 backend/services/recommendation_service.py & utils/filters.py")

    test_analytics(ui_df)
    print("[OK] 6/7 backend/services/analytics_service.py")

    test_bookmarks(ui_df)
    print("[OK] 7/7 backend/services/bookmark_service.py")

    print("\n=== SEMUA 7 KELOMPOK UJI BACKEND LOLOS ===")


if __name__ == "__main__":
    main()