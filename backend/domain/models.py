from dataclasses import dataclass
import pandas as pd
from backend.config import SORT_MAPPING, SortKey

@dataclass(frozen=True)
class FilterCriteria:
    categories: tuple[str, ...] = ()
    city: str | None = None
    min_price: int | None = None
    max_price: int | None = None
    only_free: bool = False
    min_rating: float | None = None
    max_time_minutes: int | None = None
    keyword: str | None = None
    only_valid_map_coords: bool = False
    sort_by: SortKey | None = None

    def __post_init__(self) -> None:
        if self.min_price is not None and self.max_price is not None:
            if self.min_price > self.max_price:
                raise ValueError("min_price tidak boleh lebih besar dari max_price.")
        if self.min_rating is not None and not (0.0 <= self.min_rating <= 5.0):
            raise ValueError("min_rating harus berada di rentang 0.0 hingga 5.0.")
        if self.max_time_minutes is not None and self.max_time_minutes <= 0:
            raise ValueError("max_time_minutes harus lebih besar dari 0.")
        if self.sort_by is not None and self.sort_by not in SORT_MAPPING:
            raise ValueError(f"sort_by tidak dikenal: {self.sort_by}")
    
@dataclass(frozen=True)
class FilterOptions:
    cities: tuple[str, ...]
    categories: tuple[str, ...]
    min_price: int
    max_price: int
    min_rating: float
    max_rating: float
    min_time_minutes: int
    max_time_minutes: int
    user_ids: tuple[int, ...]


@dataclass(frozen=True)
class AgeDemographic:
    label: str
    count: int
    percentage: float

@dataclass(frozen=True)
class DestinationDetail:
    place_id: int
    place_name: str
    description: str
    category: str
    city: str
    price: int
    rating: float
    time_minutes: float
    lat: float | None
    long: float | None
    is_valid_coord: bool
    image_url: str | None
    total_pengunjung: int
    dominasi_raw: str
    dominasi_akurat: str
    is_tie_dominasi: bool
    demographics: tuple[AgeDemographic, ...]


@dataclass(frozen=True)
class RecommendationResult:
    items: pd.DataFrame
    strategy_name: str
    is_mock_score: bool