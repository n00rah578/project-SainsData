from pathlib import Path
import pandas as pd
from backend.config import REQUIRED_PLACES_COLUMNS, REQUIRED_RATINGS_COLUMNS

def _validate_required_columns(
    df: pd.DataFrame,
    required_columns: tuple[str, ...],
    source_name: str,
) -> None:
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Kolom wajib hilang di {source_name}: {missing}")

class CsvDestinationRepository:
    def __init__(self, csv_path: Path) -> None:
        self._csv_path = csv_path
        self._df: pd.DataFrame | None = None

    def get_all(self) -> pd.DataFrame:
        if self._df is None:
            self._df = self._load_and_normalize()
        return self._df.copy()

    def _load_and_normalize(self) -> pd.DataFrame:
        if not self._csv_path.exists():
            raise FileNotFoundError(f"Dataset tempat wisata tidak ditemukan: {self._csv_path}")

        df = pd.read_csv(self._csv_path)
        _validate_required_columns(df, REQUIRED_PLACES_COLUMNS, self._csv_path.name)

        df["Place_Id"] = df["Place_Id"].astype(int)
        df["Price"] = pd.to_numeric(df["Price"], errors="coerce").fillna(0).astype(int)
        df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
        df["Time_Minutes"] = pd.to_numeric(df["Time_Minutes"], errors="coerce")
        df["Lat"] = pd.to_numeric(df["Lat"], errors="coerce")
        df["Long"] = pd.to_numeric(df["Long"], errors="coerce")

        if "image_url" not in df.columns:
            df["image_url"] = None

        return df

class CsvRatingRepository:
    def __init__(self, csv_path: Path) -> None:
        self._csv_path = csv_path
        self._df: pd.DataFrame | None = None

    def get_all(self) -> pd.DataFrame:
        if self._df is None:
            self._df = self._load_and_normalize()
        return self._df.copy()

    def get_visited_place_ids(self, user_id: int) -> set[int]:
        if self._df is None:
            self._df = self._load_and_normalize()
        visited = self._df.loc[self._df["User_Id"] == int(user_id), "Place_Id"]
        return set(visited.astype(int).unique())

    def _load_and_normalize(self) -> pd.DataFrame:
        if not self._csv_path.exists():
            raise FileNotFoundError(f"Dataset rating tidak ditemukan: {self._csv_path}")

        df = pd.read_csv(self._csv_path)
        _validate_required_columns(df, REQUIRED_RATINGS_COLUMNS, self._csv_path.name)

        df["User_Id"] = df["User_Id"].astype(int)
        df["Place_Id"] = df["Place_Id"].astype(int)
        df["Place_Ratings"] = pd.to_numeric(df["Place_Ratings"], errors="coerce")
        return df