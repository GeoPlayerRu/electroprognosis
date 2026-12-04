### Модели Random Forest (`Local` и `Spatial`)

Пайплайн выполняет прогнозирование суточного профиля электропотребления (23 часа, 00–22`) на полном тестовом периоде `2025-01-01..2025-12-31 с ежедневным переобучением по схеме rolling-origin (`RETRAIN_STEP = 1`):

- Регионы: chelyabinsk (`75_chelyabinsk.csv`), kurgan (`37_kurgan.csv`), tumen (`71_tumen.csv`), udmurtya (`94_udmurtya.csv`), kyrov (`33_kyrov.csv`).
- Постановки:
  1. RandomForest (Local) — отдельная модель на каждый из 5 регионов.
  2. RandomForest (Spatial 5 reg) — единая модель на объединённом датасете 5 регионов с прогнозом для целевого региона (`chelyabinsk`).
- Выходные артефакты (`results/`):
  - results/metrics.csv — сводная таблица метрик (`MAE`, RMSE, MAPE, %, R2, Top-1/3/5, %, `MAPE пиковых часов, %`).
  - results/chelyabinsk_daily_comparison.png — график сравнения факта, RF Local и RF Spatial.
  - results/cache_*.npz — кэш прогнозов для воспроизводимости расчётов.
