from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]  # .../projectPSD
ROOT_DIR = Path(__file__).resolve().parents[2]     # <root_repo>

DATA_RAW_DIR = ROOT_DIR / "dataSETFIKS"
OUTPUT_DIR = ROOT_DIR / "output"
MODELS_DIR = PROJECT_DIR / "models"

PLACES_CSV = OUTPUT_DIR / "places_with_demographics.csv"
RATINGS_CSV = OUTPUT_DIR / "rating_clean.csv"
MODEL_PATH = MODELS_DIR / "model.pkl"