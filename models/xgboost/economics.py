"""Экономический эффект локальной модели с планом и ежедневным переобучением."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.economic_effect import REGIONS, evaluate

RESULTS = Path(__file__).resolve().parent / "results"
AREAS = {
    "33_kyrov": "Киров",
    "37_kurgan": "Курган",
    "71_tumen": "Тюмень",
    "75_chelyabinsk": "Челябинск",
    "94_udmurtya": "Удмуртия",
}


if __name__ == "__main__":
    data = pd.read_csv(
        RESULTS / "xgboost_strict_predictions.csv",
        usecols=["date", "область", "hour", "plan_dispatcher", "pred_plan_local"],
        parse_dates=["date"],
    ).rename(columns={"pred_plan_local": "prediction"})
    areas = data.groupby("область")
    forecasts = {region: areas.get_group(AREAS[region]) for region in REGIONS}
    evaluate(forecasts, "XGBoost", RESULTS / "economics")
