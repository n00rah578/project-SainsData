from typing import any
import pandas as pd
from backend.domain.interfaces import RatingPredictor

class SurpriseSVDAdapter:
    def __init__(self, surprise_model: Any) -> None:
        if not hasattr(surprise_model, "predict"):
            raise TypeError("Model tidak memiliki method predict(uid, iid).")
        self._model = surprise_model

    def predict_rating(self, user_id: int, place_id: int) -> float:
        prediction = self._model.predict(int(user_id), int(place_id))
        return round(float(prediction.est), 3)

class SVDRecommendationStrategy:
    def __init__(self, predictor: RatingPredictor, anonymous_user_id: int = -1) -> None:
        self._predictor = predictor
        self._anonymous_user_id = anonymous_user_id

    @property
    def name(self) -> str:
        return "svd_collaborative_filtering"

    @property
    def is_mock(self) -> bool:
        return False

    def score(self, candidates_df: pd.DataFrame, user_id: int | None) -> pd.Series:
        uid = int(user_id) if user_id is not None else self._anonymous_user_id
        return candidates_df["Place_Id"].apply(
            lambda pid: self._predictor.predict_rating(uid, int(pid))
        )

class PopularityFallbackStrategy:
    @property
    def name(self) -> str:
        return "popularity_rating_fallback"

    @property
    def is_mock(self) -> bool:
        return True

    def score(self, candidates_df: pd.DataFrame, user_id: int | None) -> pd.Series:
        return candidates_df["Rating"].astype(float).round(3)