from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSS_PATH = BASE_DIR / "assets" / "styles" / "main.css"

PAGE_TITLE = "DestinaWise - Rekomendasi Tempat Wisata"
PAGE_ICON = "🌴"

MENU_OPTIONS = [
    "Explore Destinations",
    "Highest Rated",
    "Travel Insights",
    "Unggah CSV",
    "Saved Places",
]

CATEGORY_OPTIONS = ["Semua Kategori", "Budaya", "Taman Hiburan", "Cagar Alam", "Bahari"]
PRICE_OPTIONS = ["Semua Harga", "< Rp 30.000", "Rp 30.000 - Rp 100.000", "> Rp 100.000"]
RATING_OPTIONS = ["Semua Rating", "4.5+", "4.7+", "4.8+"]
SORT_OPTIONS = ["Rating Tertinggi", "Harga Termurah", "Harga Termahal", "Nama (A-Z)"]

CATEGORY_CSS_MAP = {
    "Budaya": "kat-budaya",
    "Bahari": "kat-bahari",
    "Cagar Alam": "kat-cagar",
    "Taman Hiburan": "kat-taman",
}

DEFAULT_MERGE_MODE = "Upsert Berdasarkan ID"
MERGE_MODE_OVERWRITE = "Overwrite Total"
DEFAULT_FALLBACK_TOTAL_OK = 148

SCHEMA_COLUMNS = [
    ("place_id", "Integer"), ("place_name", "String"),
    ("description", "Text"), ("category", "String"),
    ("city", "String"), ("price", "Numeric"),
    ("rating", "Float (1-5)"), ("time_minutes", "Integer"),
    ("coordinates", "GeoJSON/Str"), ("lat", "Float"),
    ("long", "Float"), ("young", "Percentage"),
    ("adult", "Percentage"), ("old", "Percentage"),
    ("total_pengunjung", "Integer"), ("dominasi_pengunjung", "Category"),
]