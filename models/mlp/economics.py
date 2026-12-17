"""Экономический эффект локальной модели с планом и ежедневным переобучением."""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.economic_effect import REGIONS, evaluate

RESULTS = Path(__file__).resolve().parent / "results"


if __name__ == "__main__":
    forecasts = {
        region: pd.read_csv(
            RESULTS / f"{region}_mlp_predictions.csv", parse_dates=["date"]
        ).rename(columns={"pred_mlp_plan": "prediction"})
        for region in REGIONS
    }
    evaluate(forecasts, "MLP", RESULTS / "economics")
