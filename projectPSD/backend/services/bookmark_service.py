import pandas as pd


def is_bookmarked(saved_ids: list[int], place_id: int) -> bool:
    return int(place_id) in {int(x) for x in saved_ids}


def toggle_bookmark(saved_ids: list[int], place_id: int) -> list[int]:
    pid = int(place_id)
    cleaned = [int(x) for x in saved_ids]
    if pid in cleaned:
        return [x for x in cleaned if x != pid]
    return cleaned + [pid]


def get_saved_destinations(df: pd.DataFrame, saved_ids: list[int]) -> pd.DataFrame:
    if df.empty or not saved_ids:
        return df.iloc[0:0].copy()
    id_set = {int(x) for x in saved_ids}
    return df[df["place_id"].isin(id_set)].reset_index(drop=True)