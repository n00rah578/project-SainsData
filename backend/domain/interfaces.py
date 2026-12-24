from typing import protocol
import pandas as pd

class DestinationRepository(Protocol):
    def get_all(self) -> pd.DataFrame: ...


class RatingRepository(Protocol):
    def get_all(self) -> pd.DataFrame: ...
    def get_visited_place_ids(self, user_id: int) -> set[int]: ...


class RatingPredictor(Protocol):
    def predict_rating(self, user_id: int, place_id: int) -> float: ...


class RecommendationStrategy(Protocol):
    @property
    def name(self) -> str: ...

    @property
    def is_mock(self) -> bool: ...

    def score(self, candidates_df: pd.DataFrame, user_id: int | None) -> pd.Series: ...