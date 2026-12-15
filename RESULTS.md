# Результаты: единый файл

Последнее обновление: 5.12.2026. Корневой README: [`README.md`](README.md).

## 1. Сводная таблица «метод × участник × регион × метрики»

Окно оценки одно: 2025-01-01 … 2025-12-31, 365 суточных прогнозов, скользящее окно ([`lib/split.py`](lib/split.py)). Регион — имя файла в [`data/clean/`](data/clean/). MAE и RMSE — МВт·ч. Пиковые часы: N = 3 самых нагруженных часов суток по факту. Top-N — доля суток, где час максимума по прогнозу попал в N фактических пиковых часов. Значения округлены: MAE, RMSE, MAPE — до 2 знаков, R² — до 3, Top-N — до 1.

Какой вариант метода взят в таблицу: **MLP** — с планом, скользящее окно, среднее 3 сетей; **XGBoost** — локальная модель с планом, переобучение каждые сутки; **Random Forest** — Local, ежедневное переобучение; **LightGBM** — режим Spatial, только Челябинск (числа из вывода блокнота; сетка 24 часа, поэтому *не сопоставимо* с остальными строками, см. раздел 2); **SARIMAX** — сопоставимых результатов нет.

| Метод | Участник | Регион | Период оценки | MAE, МВт·ч | RMSE, МВт·ч | MAPE, % | R² | Top-1, % | Top-3, % | Top-5, % | MAPE пиковых часов, % | Ссылка на результаты |
|---|---|---|---|--:|--:|--:|--:|--:|--:|--:|--:|---|
| XGBoost | Боже Игорь | 33_kyrov | 2025-01-01 ... 2025-12-31 | 14.82 | 18.93 | 1.78 | 0.978 | 27.4 | 66.8 | 80.8 | 1.88 | [`metrics.csv`](models/xgboost/results/metrics.csv) |
| Random Forest | Шишкин Кирилл | 33_kyrov | 2025-01-01 ... 2025-12-31 | 14.03 | 17.98 | 1.69 | 0.981 | 33.4 | 72.6 | 88.5 | 1.74 | [`RESULTS.md`](models/random_forest/RESULTS.md) |
| SARIMAX | Паршуков Антон | 33_kyrov | 2025-01-01 ... 2025-12-31 |14.71|18.98|1.54|0.9655|62.33|78.59|86.24|0.94| [*.docx](models/SARIMAX/+.docx) |
| MLP | Веселов Фёдор | 33_kyrov | 2025-01-01 ... 2025-12-31 | 12.27 | 15.55 | 1.47 | 0.985 | 36.4 | 74.0 | 87.4 | 1.44 | [`metrics.csv`](models/mlp/results/metrics.csv) |
| XGBoost | Боже Игорь | 37_kurgan | 2025-01-01 ... 2025-12-31 | 15.01 | 18.78 | 3.11 | 0.961 | 21.9 | 48.2 | 66.3 | 3.44 | [`metrics.csv`](models/xgboost/results/metrics.csv) |
| Random Forest | Шишкин Кирилл | 37_kurgan | 2025-01-01 ... 2025-12-31 | 14.23 | 17.91 | 2.97 | 0.965 | 22.7 | 51.5 | 70.4 | 3.12 | [`RESULTS.md`](models/random_forest/RESULTS.md) |
| SARIMAX | Паршуков Антон | 37_kurgan | 2025-01-01 ... 2025-12-31 | 14.97 | 19.09 | 2.69 | 0.940 | 60.01 | 74.08 | 81.74 | 0.94 | [*.docx](models/SARIMAX/+.docx) |
| MLP | Веселов Фёдор | 37_kurgan | 2025-01-01 ... 2025-12-31 | 13.47 | 16.96 | 2.81 | 0.968 | 27.7 | 60.0 | 77.0 | 2.76 | [`metrics.csv`](models/mlp/results/metrics.csv) |
| XGBoost | Боже Игорь | 71_tumen | 2025-01-01 ... 2025-12-31 | 51.07 | 66.30 | 0.50 | 0.994 | 37.8 | 73.7 | 83.6 | 0.50 | [`metrics.csv`](models/xgboost/results/metrics.csv) |
| Random Forest | Шишкин Кирилл | 71_tumen | 2025-01-01 ... 2025-12-31 | 55.04 | 72.41 | 0.55 | 0.993 | 37.5 | 74.0 | 85.8 | 0.54 | [`RESULTS.md`](models/random_forest/RESULTS.md) |
| SARIMAX | Паршуков Антон | 71_tumen | 2025-01-01 ... 2025-12-31 |50.56|65.23|0.48|0.9950|59.82|76.61|85.26|0.58| [*.docx](models/SARIMAX/+.docx) |
| MLP | Веселов Фёдор | 71_tumen | 2025-01-01 ... 2025-12-31 | 44.87 | 58.54 | 0.44 | 0.995 | 38.1 | 73.7 | 85.5 | 0.48 | [`metrics.csv`](models/mlp/results/metrics.csv) |
| XGBoost | Боже Игорь | 75_chelyabinsk | 2025-01-01 ... 2025-12-31 | 58.32 | 73.29 | 1.39 | 0.962 | 16.2 | 45.2 | 61.6 | 1.67 | [`metrics.csv`](models/xgboost/results/metrics.csv) |
| Random Forest | Шишкин Кирилл | 75_chelyabinsk | 2025-01-01 ... 2025-12-31 | 56.62 | 71.39 | 1.35 | 0.964 | 17.3 | 49.3 | 69.0 | 1.69 | [`RESULTS.md`](models/random_forest/RESULTS.md) |
| SARIMAX | Паршуков Антон | 75_chelyabinsk | 2025-01-01 ... 2025-12-31 |53.44|66.79|1.17|0.964|59.56|69.82|76.53|2.92| [*.docx](models/SARIMAX/+.docx) |
| MLP | Веселов Фёдор | 75_chelyabinsk | 2025-01-01 ... 2025-12-31 | 51.18 | 64.57 | 1.22 | 0.970 | 22.2 | 53.2 | 72.9 | 1.46 | [`metrics.csv`](models/mlp/results/metrics.csv) |
| XGBoost | Боже Игорь | 94_udmurtya | 2025-01-01 ... 2025-12-31 | 19.12 | 24.07 | 1.76 | 0.977 | 29.0 | 65.8 | 83.3 | 2.03 | [`metrics.csv`](models/xgboost/results/metrics.csv) |
| Random Forest | Шишкин Кирилл | 94_udmurtya | 2025-01-01 ... 2025-12-31 | 18.89 | 23.79 | 1.75 | 0.978 | 31.2 | 66.3 | 81.9 | 1.90 | [`RESULTS.md`](models/random_forest/RESULTS.md) |
| SARIMAX | Паршуков Антон | 94_udmurtya | 2025-01-01 ... 2025-12-31 |19.72|25.00|1.62|0.966|59.75|76.25|83.14|2.14| [*.docx](models/SARIMAX/+.docx) |
| MLP | Веселов Фёдор | 94_udmurtya | 2025-01-01 ... 2025-12-31 | 17.11 | 21.51 | 1.58 | 0.982 | 32.6 | 70.7 | 84.9 | 1.75 | [`metrics.csv`](models/mlp/results/metrics.csv) |
| LightGBM | Бобыкин Владислав | все регионы | 2025-01-01 ... 2025-12-31 |80.293|102.023|1.912|0.927|15.6|33.4|45.2|-| [`PROGNOZ_ELECTRO.ipynb`](models/lightgbm/PROGNOZ_ELECTRO.ipynb) |

Для сравнения, план диспетчера (опорная линия, одинаков в файлах MLP и XGBoost): Киров MAE 15.56, MAPE 1.87 %; Курган MAE 15.62, MAPE 3.25 %; Тюмень MAE 50.39, MAPE 0.50 %; Челябинск MAE 57.91, MAPE 1.38 %; Удмуртия MAE 19.67, MAPE 1.81 %. Источник: [`metrics.csv`](models/mlp/results/metrics.csv).

Примечания:
- `*` LightGBM: только Челябинск, режим Spatial; числа взяты из вывода блокнота, потому что `metrics.csv` у метода нет. Top-5 не считался. MAE плана диспетчера в этом блокноте 57.40, а в файлах MLP и XGBoost 57.91 для того же региона и периода: расчёт идёт на другой сетке часов.
- SARIMAX: в блокнотах напечатаны MAE, RMSE и MAPE, но Top-1/3/5 по протоколу не считаются, а в `results/results.docx` для Челябинска указан «Всего дней: 1540» и допуски ±1 и ±2 часа.
- MLP усредняет прогнозы 3 сетей на каждые сутки; XGBoost и Random Forest — одна модель на сутки.
- Для XGBoost и MLP есть варианты «без плана» (в файлах метода); для XGBoost — также «+ соседи» и «общая» с переобучением раз в 7 суток (Задача 2).

## 2. Сравнение по Задаче 1 (единый протокол)

**Единый split.** Прогнозный период и скользящее окно задаёт `lib/split.py`. Через импорт его используют XGBoost, Random Forest, MLP и SARIMAX (`rolling_origin`); в блокноте LightGBM функции `rolling_origin`, `fixed_origin`, `peak_mask`, `evaluate`, `peak_hit_rate` определены заново, а не импортированы. Период оценки у методов с результатами одинаковый: 2025-01-01 … 2025-12-31.

**Соответствие единому протоколу:**

| Метод | Участник | `lib/split.py` | `lib/metrics.py` | `lib/preprocessing.py` | Скользящее окно, 365 суток | Пиковые часы и Top-N | Соответствует протоколу | Комментарий |
|---|---|---|---|---|---|---|---|---|
| LightGBM | Бобыкин Владислав | копия в блокноте | копия в блокноте | нет (своя `regularize`) | да, переобучение каждые сутки | Top-1 и Top-3, без Top-5 | частично | сетка 24 часа с интерполяцией до 6 часов (в `lib` — 23 часа и заполнение прошлым значением); результаты сохранены только для Челябинска; числового файла нет |
| XGBoost | Боже Игорь | да | да | да | да (`run_strict_all.py`) | Top-1/3/5 и MAPE пиков | да | в блокноте отбрасываются часы ≥ 23; пространственное сравнение — с переобучением раз в 7 суток |
| Random Forest | Шишкин Кирилл | да | да | да | да (`RETRAIN_STEP = 1`) | Top-1/3/5 и MAPE пиков | да | `results/metrics.csv` из README в репозитории нет, числа лежат в `RESULTS.md` метода |
| SARIMAX | Паршуков Антон | да | да | частично (импорт в 2 блокнотах из 6) | да | Top-1/3/5 и MAPE пиков | да | час 23 у Тюмени и Удмуртии отбрасывается |
| MLP | Веселов Фёдор | да | да | да, плюс приведение неполных суток в блокноте (`regularize_hourly`) | да | Top-1/3/5 и MAPE пиков | да | час 23 у Тюмени и Удмуртии отбрасывается |

**Таблица «метод × MAE × Top-N × регион» на общем окне** — таблица 1 выше. Корректно сравнимы строки XGBoost, Random Forest и MLP, SARIMAX: у них одинаковые период, сетка часов (0–22), расчёт метрик и план диспетчера. Строка LightGBM для сравнения не годится (см. примечания к таблице 1).

## 3. Сравнение по Задаче 2 (пространственный аспект)

| Метод | Локальный подход | Пространственный подход | Результаты | Вывод о пространственной связи |
|---|---|---|---|---|
| LightGBM | числа не сохранены (есть график важности) | Spatial запускался для Челябинска | [`importance_local.png`](models/lightgbm/result/importance_local.png), [`importance_spatial.png`](models/lightgbm/result/importance_spatial.png), [`PROGNOZ_ELECTRO.ipynb`](models/lightgbm/PROGNOZ_ELECTRO.ipynb) | пространственный метод незначительно лучше на годовом горизонте. На месячном и недельном горизонтах результаты обоих методов полностью совпадают. Значительного преимущества одного метода нет. |
| XGBoost | да | да: «+ соседи» и «общая» | [`spatial_metrics.csv`](models/xgboost/results/spatial_metrics.csv), [`spatial_diff_vs_local.csv`](models/xgboost/results/spatial_diff_vs_local.csv), [`report.md`](models/xgboost/report.md) | почти ничего не даёт: «+ соседи» с планом снижает MAPE на 0.018 п.п. (значимо, но практически ничтожно); «общая» без плана ухудшает Top-3 на 3.9 п.п. и Top-5 на 3.2 п.п. |
| Random Forest | да, 5 регионов | да: единая модель на 5 регионах, прогноз для Челябинска | [`RESULTS.md`](models/random_forest/RESULTS.md) | почти без изменений: MAPE 1.35 % и в Local, и в Spatial; Top-1 17.3 → 18.9 %, Top-3 49.3 → 50.4 %, Top-5 69.0 → 69.9 % (один регион) |
| SARIMAX | блокнот на каждый регион | да | [`results.docx`](models/SARIMAX/+.docx) | Пространственная модель (Spatial 5 reg) значительно превосходит локальную версию по всем ключевым метрикам точности, кроме RMSE. MAE (с 53,44 до 23,66), MAPE (с 1,1796% до 0,665%), ошибка в пиковые часы (с 1,89% до 0,597%). Показатели Top-1, Top-3 и Top-5 выросли на 0,604, 6,816 и 7,8 п.п. соответственно. RMSE (увеличилось на 2,93 МВт·ч) R² (с 0,9641 до 0,954) |
| MLP | да, каждый регион — отдельная модель | не выполнено (технически применимо: признаки соседних регионов) | [`metrics.csv`](models/mlp/results/metrics.csv), [`report.md`](models/mlp/report.md) (раздел 6) | сделать вывод нельзя |

## 4. Ссылки на результаты

**По методам** (папка результатов и отчёт):

| Метод | Результаты | Отчёт | README метода | Код |
|---|---|---|---|---|
| LightGBM | [`models/lightgbm/result/`](models/lightgbm/result/) | TODO | [README](models/lightgbm/README.md) | [PROGNOZ_ELECTRO.ipynb](models/lightgbm/PROGNOZ_ELECTRO.ipynb) |
| XGBoost | [`models/xgboost/results/`](models/xgboost/results/) | [report.md](models/xgboost/report.md), [report.docx](models/xgboost/report.docx) | [README](models/xgboost/README.md) | [xgboost_forecast.ipynb](models/xgboost/xgboost_forecast.ipynb), [xgboost_spatial.ipynb](models/xgboost/xgboost_spatial.ipynb), [run_strict_all.py](models/xgboost/run_strict_all.py) |
| Random Forest | TODO(папка `results/` в репозитории пуста) | [reports.docx](models/random_forest/reports.docx), [RESULTS.md](models/random_forest/RESULTS.md) | [README](models/random_forest/README.md) | [model.ipynb](models/random_forest/model.ipynb) |
| SARIMAX | [`models/SARIMAX/results/`](models/SARIMAX/results/) | [results.docx](models/SARIMAX/+.docx) | [README](models/SARIMAX/README.md) | [SARIMAX_CHEL_SLIDE_FORECAST (2).ipynb](<models/SARIMAX/SARIMAX_CHEL_SLIDE_FORECAST (2).ipynb>), [SARIMAX_KYROV_SLIDE_FORECAST.ipynb](<models/SARIMAX/SARIMAX_KYROV_SLIDE_FORECAST.ipynb>), [SARIMAX_KURGAN_SLIDE_FORECAST_ipynb_ (1).ipynb](<models/SARIMAX/SARIMAX_KURGAN_SLIDE_FORECAST_ipynb_ (1).ipynb>), [SARIMAX_TUMEN_SLIDE_FORECAST.ipynb](<models/SARIMAX/SARIMAX_TUMEN_SLIDE_FORECAST.ipynb>), [SARIMAX__UDMURTYA_SLIDE_FORECAST (1).ipynb](<models/SARIMAX/SARIMAX__UDMURTYA_SLIDE_FORECAST (1).ipynb>), [Prostranstvennyi_SARIMAX_(1).ipynb](<models/SARIMAX/Prostranstvennyi_SARIMAX_(1).ipynb>) |
| MLP | [`models/mlp/results/`](models/mlp/results/) | [report.md](models/mlp/report.md) | [README](models/mlp/README.md) | [mlp_forecast.ipynb](models/mlp/mlp_forecast.ipynb) |

**Общие артефакты:** [`lib/metrics.py`](lib/metrics.py), [`lib/preprocessing.py`](lib/preprocessing.py), [`lib/split.py`](lib/split.py), [`data/clean/`](data/clean/), [`data/raw/`](data/raw/), [`utils/`](utils/).

## 5. Выводы

- **Лучший метод в едином протоколе** (среди методов с сопоставимыми результатами: MLP, XGBoost, Random Forest; число регионов из 5, где метод лучший): MAE: MLP — 5 из 5; RMSE: MLP — 5 из 5; MAPE: MLP — 5 из 5; MAPE пиковых часов: MLP — 5 из 5; Top-1: MLP — 5 из 5; Top-3: MLP — 4 из 5, Random Forest — 1 из 5; Top-5: MLP — 3 из 5, Random Forest — 2 из 5. По этим числам на общем окне 2025 года MLP впереди почти по всем метрикам; разрывы небольшие, оценка выполнена на одном годе, значимость различий между методами не проверялась (доверительные интервалы есть только у XGBoost для его собственных вариантов). MLP усредняет 3 сети, остальные две модели — одна на сутки.
- **Относительно плана диспетчера** (MAE ниже плана в числе регионов из 5): MLP — 5, XGBoost — 3, Random Forest — 4. У Тюмени план диспетчера (MAE 50.39) сильнее XGBoost и Random Forest.
- **Пиковые часы:** во всех сравнимых методах MAPE на пиковых часах близок к общему MAPE; предсказать, в какой именно час будет максимум, сложнее: Top-1 лежит в диапазоне 16.2–38.1 %, Top-3 — 45.2–74.0 %, Top-5 — 61.6–88.5 %.
- **Улучшает ли пространственный аспект прогноз:** по XGBoost (5 регионов) и Random Forest (Челябинск) почти не улучшает; для LightGBM пространственный вариант почти не улучшает, для MLP и SARIMAX пространственный вариант не выполнен или не подтверждён. TODO(уточнить итоговую формулировку после данных SARIMAX).
- **Улучшение относительно текущего результата:** значительное. Для справки, в файлах методов сравниваются «скользящее окно» и «одно обучение»: [`improvement.csv`](models/mlp/results/improvement.csv) (MLP), [`improvement.csv`](models/xgboost/results/improvement.csv) (XGBoost).
- **Что не удалось и почему:**
  - Данных 2021 года в репозитории нет: обучение для 1.01.2025 идёт на 1096 сутках 2022–2024.
  - LightGBM: свои копии функций `lib`, 24-часовая сетка — сравнение с остальными методами некорректно.
  - SARIMAX: нет `metrics.csv`, но есть +.docx, со скользящим окном и пространственным методом; ссылки в `models/SARIMAX/README.md` указывают на неверные имена файлов.
  - Random Forest: папка `results/` в репозитории пуста, а README ссылается на `results/metrics.csv`; пространственная модель считалась только для Челябинска.
  - MLP: пространственный подход не реализован.
  - Данные: у Тюмени и Удмуртии 24 часа в сутках, у остальных 23; единое правило для часа 23 нужно согласовать (раздел 3 README).
