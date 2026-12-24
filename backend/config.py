from dataclasses import dataclass
from pathlib import Path
from typing import Literal

SortKey = Literal[
    "rating_desc",
    "price_asc",
    "price_desc",
    "visitors_desc",
    "duration_asc",
    "name_asc",
]

@dataclass(frozen=True)
class AppConfig:
    base_dir: Path = Path(__file__).resolve().parent.parent
    places_filename: str = "places_with_demographics.csv"
    ratings_filename: str = "rating_clean.csv"
    model_filename: str = "model.pkl"
    java_lat_bounds: tuple[float, float] = (-9.0, -5.0)
    java_long_bounds: tuple[float, float] = (105.0, 115.0)
    age_columns: tuple[str, ...] = (
        "Remaja (18-22)",
        "Muda (23-30)",
        "Tua (31-40)",
    )
    default_city_label: str = "Semua Kota"

    @property
    def places_path(self) -> Path:
        return self.base_dir / "output" / self.places_filename

    @property
    def ratings_path(self) -> Path:
        return self.base_dir / "output" / self.ratings_filename

    @property
    def model_path(self) -> Path:
        return self.base_dir / "models" / self.model_filename
    
REQUIRED_PLACES_COLUMNS: tuple[str, ...] = (
    "Place_Id", "Place_Name", "Description", "Category", "City",
    "Price", "Rating", "Time_Minutes", "Lat", "Long",
    "Muda (23-30)", "Remaja (18-22)", "Tua (31-40)",
    "Total_Pengunjung", "Dominasi_Pengunjung",
)

REQUIRED_RATINGS_COLUMNS: tuple[str, ...] = (
    "User_Id", "Place_Id", "Place_Ratings",
)

SORT_MAPPING: dict[str, tuple[str, bool]] = {
    "rating_desc": ("Rating", False),
    "price_asc": ("Price", True),
    "price_desc": ("Price", False),
    "visitors_desc": ("Total_Pengunjung", False),
    "duration_asc": ("Time_Minutes", True),
    "name_asc": ("Place_Name", True),
}