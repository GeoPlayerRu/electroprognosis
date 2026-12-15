# Электропрогноз команда 2: прогноз почасового потребления электроэнергии

Проект по прогнозу потребления электроэнергии для эффективного распределения энергии. Сравниваются несколько методов прогноза на сутки вперёд (23 часа) в едином протоколе: скользящее окно на один год, одинаковая предобработка и разбиение, отдельный режим оценки по пиковым часам.

Единый файл со всеми результатами: [`RESULTS.md`](RESULTS.md). 

## Содержание
1. [Команда и роли](#1-команда-и-роли)
2. [Структура репозитория](#2-структура-репозитория)
3. [Данные и единый протокол](#3-данные-и-единый-протокол)
4. [Результаты между контрольными точками](#4-результаты-между-контрольными-точками)
5. [Ссылки на все результаты](#5-ссылки-на-все-результаты)
6. [Как воспроизвести](#6-как-воспроизвести)

## 1. Команда и роли

Команда: 5 человек. Соответствие «участник → метод → папка»:

| № | Участник | Группа | Метод | Папка метода | README метода |
|--:|---|---|---|---|---|
| 1 | Бобыкин Владислав | ЕТ-241 | LightGBM | [`models/lightgbm/`](models/lightgbm/) | [README](models/lightgbm/README.md) |
| 2 | Боже Игорь | ЕТ-241 | XGBoost | [`models/xgboost/`](models/xgboost/) | [README](models/xgboost/README.md) |
| 3 | Шишкин Кирилл | ЕТ-241 | Random Forest | [`models/random_forest/`](models/random_forest/) | [README](models/random_forest/README.md) |
| 4 | Паршуков Антон | ЕТ-241 | SARIMAX | [`models/SARIMAX/`](models/SARIMAX/) | [README](models/SARIMAX/README.md) |
| 5 | Веселов Фёдор | ЕТ-215 | MLP | [`models/mlp/`](models/mlp/) | [README](models/mlp/README.md) |

Дополнительный метод (не основной, в сравнение и в `RESULTS.md` не входит): Prophet — Паршуков Антон, ЕТ-241 — [`models/prophet/`](models/prophet/).

## 2. Структура репозитория

```
.
├── README.md             # этот файл
├── RESULTS.md            # единый файл результатов
├── data/
│   ├── raw/              # сырые данные по регионам
│   └── clean/            # очищенные данные (33_kyrov, 37_kurgan, 71_tumen, 75_chelyabinsk, 94_udmurtya)
├── lib/                  # общие модули: metrics.py, preprocessing.py, split.py
├── utils/                # сбор и предобработка данных: gather.py, combine.py, preprocess.py, sliding_window.py
├── models/               # по папке на метод (см. раздел 1)
└── docs/                 # текстовые отчёты по методам (папки пока нет)
```

Общие модули: [`lib/metrics.py`](lib/metrics.py), [`lib/preprocessing.py`](lib/preprocessing.py), [`lib/split.py`](lib/split.py). Данные: [`data/clean/`](data/clean/), [`data/raw/`](data/raw/).

## 3. Данные и единый протокол

**Данные.** 5 регионов, почасовые значения с 2022-01-01. Колонки: `planned_consumption`, `actual_consumption`, `planned_generation`, `actual_generation`, `average_price`, `actual_missing`. Название региона в таблицах — имя файла в [`data/clean/`](data/clean/).

| Регион | Файл | Часов в сутках | Данные до |
|---|---|--:|---|
| Киров | [`33_kyrov.csv`](data/clean/33_kyrov.csv) | 23 (часы 0–22) | 2026-09-27 |
| Курган | [`37_kurgan.csv`](data/clean/37_kurgan.csv) | 23 (одни сутки, 2022-02-15, без 5:00) | 2026-09-27 |
| Тюмень | [`71_tumen.csv`](data/clean/71_tumen.csv) | 24 (часы 0–23) | 2026-10-02 |
| Челябинск | [`75_chelyabinsk.csv`](data/clean/75_chelyabinsk.csv) | 23 (часы 0–22) | 2026-09-23 |
| Удмуртия | [`94_udmurtya.csv`](data/clean/94_udmurtya.csv) | 24 (часы 0–23) | 2026-10-02 |

**Единый протокол (Задача 1).**
- Прогнозный период: 2025-01-01 - 2025-12-31, 365 суточных прогнозов, режим скользящего окна: для каждых суток обучение на всех данных до предыдущего дня включительно. Реализация — [`lib/split.py`](lib/split.py).
- Предобработка — [`lib/preprocessing.py`](lib/preprocessing.py); метрики — [`lib/metrics.py`](lib/metrics.py).
- Пиковые часы — отдельный режим оценки: N самых нагруженных часов каждых суток по факту (N = 3), метрики MAE, RMSE, MAPE на этих часах и Top-1 / Top-3 / Top-5 hit rate.
- Параметры моделей записаны в коде и в README каждого метода.

## 4. Результаты между контрольными точками

<!-- Для каждой контрольной точки: дата → что сделано → ключевые метрики → ссылка на артефакт. Если результатов нет, напишите: «результатов нет, работа в процессе». Копируйте блок ниже для каждой даты. -->

### Контрольная точка 2026.10.11
- Получены основные метрики для LightGBM: MAE 80.29, RMSE 102.02, MAPE 1.912, R^2 0.927. -> models/lightgbm/PROGNOZ_ELECTRO.ipynb
- Проведена предобработка данных -> lib/preprocessing.py
- Получены основные метрики для MLP на неделю: MAE 33.90, RMSE 45.19, MAPE 4.05, R^2 0.877. -> models/mlp/results/metrics.csv
- Получены основные метрики для XGBOOST (локально, без плана): MAE 75.151, RMSE 95.149, MAPE 1.784, R^2 0.936. -> models/xgboost/report.md
- Получены основные метрики для SARIMAX (Челябинск, локально): MAE 52.824, RMSE 65.887, MAPE 1.17, R^2 0.9663. -> models/SARIMAX/results/results.docx
- Получены основные метрики для RandomForest (Челябинск, локально): MAE 56.62, RMSE 71.39, MAPE 1.35, R^2 0.638. -> models/random_forest
- Подготовлен код для одинакового разделения на train/test: lib/split.py
### Контрольная точка 2026.10.30
- Запущен LightGBM на 5 областей: Тюмень, Курган, Челябинск, Удмуртия, Киров. С планом: MAE 12.53, MAPE 1.21, Без плана: MAE 18.49, MAPE 2.18, -> models/mlp/report.md
- Запущен XGBOOST на 5 областей: Тюмень, Курган, Челябинск, Удмуртия, Киров. С планом: MAE 74.7, MAPE 1.77, Без плана: MAE 58.3, MAPE 1.39, -> models/xgboost/report.md
- Запущен RandomForest на 5 областей: Тюмень, Курган, Челябинск, Удмуртия, Киров. С планом (Удмуртия): MAE 18.87, MAPE 1.75, -> models/random_forest/RESULTS.md
- Запущен MLP на 5 областей: Тюмень, Курган, Челябинск, Удмуртия, Киров. Без плана: MAE 72.17, MAPE 1.72, С планом: MAE 52.15, MAPE 1.24, -> models/mlp/results/metrics_all.csv
- Запущен MLP на 3 области: Челябинск, Удмуртия, Киров (метрики на примере Кирова). Обычные: MAE 14.156, MAPE 0.968, Baseline lag-7: MAE 34.78, MAPE 0.7853, -> models/SARIMAX/results/results.docx
### Контрольная точка 2026.11.27
- Запущен LightGBM со скользящим окном. Получены проценты точности пиковых часов для всех областей локально: Локально (30 дней): top-1 13.3, top-3 33.3, top-5 53.3 -> models/lightgbm/PROGNOZ_ELECTRO.ipynb
- Запущен XGBOOST со скользящим окном. Получены проценты точности пиковых часов для всех областей локально + пространственно: Локально (по примеру Тюмени): top-1 36.896, top-3 73.699, top-5 83.836,  Пространственно: top-1 39.452, top-3 71.781, top-5 83.288,   -> models/xgboost/results/metrics.csv
- Запущен RandomForest со скользящим окном. Получены проценты точности пиковых часов для всех областей локально + пространственно: Локально (по примеру Тюмени): top-1 37.5, top-3 74.0, top-5 85.8,  Пространственно: top-1 18.9, top-3 50.4, top-5 69.9,   -> models/random_forest/RESULTS.md
- Запущен MLP со скользящим окном. Получены проценты точности пиковых часов для всех областей локально: Локально (по примеру Тюмени): top-1 38.1, top-3 73.7, top-5 85.5  -> models/mlp/results/metrics.csv
- Запущен SARIMAX со скользящим окном. Получены проценты точности пиковых часов для всех областей локально: Локально (по примеру Тюмени): top-1 59.97, top-3 78.83, top-5 86.64  ->  models/SARIMAX/*.docx

## 5. Ссылки на все результаты

Каждый результат, упомянутый в README и `RESULTS.md`, ведёт на существующий файл. Таблица «результат → ссылка»:

| Результат | Метод | Файл | Ссылка |
|---|---|---|---|
| Метрики по регионам (все часы, пики, Top-N) | MLP | `models/mlp/results/metrics.csv` | [metrics.csv](models/mlp/results/metrics.csv) |
| Сводка MLP по регионам | MLP | `models/mlp/results/summary_by_region.csv` | [summary_by_region.csv](models/mlp/results/summary_by_region.csv) |
| Улучшение относительно текущего результата | MLP | `models/mlp/results/improvement.csv` | [improvement.csv](models/mlp/results/improvement.csv) |
| Метрики по месяцам | MLP | `models/mlp/results/metrics_by_month.csv` | [metrics_by_month.csv](models/mlp/results/metrics_by_month.csv) |
| Чувствительность к числу пиковых часов | MLP | `models/mlp/results/peak_sensitivity.csv` | [peak_sensitivity.csv](models/mlp/results/peak_sensitivity.csv) |
| Качество данных и неполные сутки | MLP | `models/mlp/results/data_quality.csv` | [data_quality.csv](models/mlp/results/data_quality.csv) |
| Отчёт | MLP | `models/mlp/report.md` | [report.md](models/mlp/report.md) |
| Метрики | XGBoost | `models/xgboost/results/metrics.csv` | [metrics.csv](models/xgboost/results/metrics.csv) |
| Метрики (все часы / пиковые часы) | XGBoost | `models/xgboost/results/metrics_all.csv` | [metrics_all.csv](models/xgboost/results/metrics_all.csv) |
| Метрики пиковых часов | XGBoost | `models/xgboost/results/metrics_peak.csv` | [metrics_peak.csv](models/xgboost/results/metrics_peak.csv) |
| Top-N hit rate | XGBoost | `models/xgboost/results/peak_hit_top_n.csv` | [peak_hit_top_n.csv](models/xgboost/results/peak_hit_top_n.csv) |
| Улучшение относительно плана / текущего результата | XGBoost | `models/xgboost/results/improvement.csv` | [improvement.csv](models/xgboost/results/improvement.csv) |
| Пространственный подход: метрики | XGBoost | `models/xgboost/results/spatial_metrics.csv` | [spatial_metrics.csv](models/xgboost/results/spatial_metrics.csv) |
| Пространственный подход против локального | XGBoost | `models/xgboost/results/spatial_diff_vs_local.csv` | [spatial_diff_vs_local.csv](models/xgboost/results/spatial_diff_vs_local.csv) |
| Отчёт | XGBoost | `models/xgboost/report.md` | [report.md](models/xgboost/report.md) |
| Сравнение по месяцам (график) | LightGBM | `models/lightgbm/result/compare_monthly.png` | [compare_monthly.png](models/lightgbm/result/compare_monthly.png) |
| Сравнение вариантов (график) | LightGBM | `models/lightgbm/result/compare_variants.png` | [compare_variants.png](models/lightgbm/result/compare_variants.png) |
| Важность признаков: локально | LightGBM | `models/lightgbm/result/importance_local.png` | [importance_local.png](models/lightgbm/result/importance_local.png) |
| Важность признаков: пространственно | LightGBM | `models/lightgbm/result/importance_spatial.png` | [importance_spatial.png](models/lightgbm/result/importance_spatial.png) |
| Прогноз на год (график) | LightGBM | `models/lightgbm/result/forecast_year.png` | [forecast_year.png](models/lightgbm/result/forecast_year.png) |
| Отчёт Random Forest | Random Forest | `models/random_forest/reports.docx` | [reports.docx](models/random_forest/reports.docx) |
| Результаты SARIMAX (общие метрики) | SARIMAX | `models/SARIMAX/+.docx` | [+.docx](models/SARIMAX/+.docx) |
| Результаты SARIMAX (метрики по Челябинску) | SARIMAX | `models/SARIMAX/results/chelyabinsk_metrics/` | [chelyabinsk_metrics](<models/SARIMAX/results/chelyabinsk_metrics/>) |
| Результаты SARIMAX (метрики по Тюмени) | SARIMAX | `models/SARIMAX/results/tumen_metrics/` | [tumen_metrics](<models/SARIMAX/results/tumen_metrics/>) |
| Результаты SARIMAX (метрики по Кирову) | SARIMAX | `models/SARIMAX/results/kyrov_metrics/` | [kyrov_metrics](<models/SARIMAX/results/kyrov_metrics/>) |
| Результаты SARIMAX (метрики по Кургану) | SARIMAX | `models/SARIMAX/results/kurgan_metrics/` | [kurgan_metrics](<models/SARIMAX/results/kurgan_metrics/>) |
| Результаты SARIMAX (метрики по Удмуртии) | SARIMAX | `models/SARIMAX/results/udmurtya_metrics/` | [udmurtya_metrics](<models/SARIMAX/results/udmurtya_metrics/>) |
| Результаты SARIMAX (метрики по Пространственному методу) | SARIMAX | `models/SARIMAX/results/prostranstvenyi_metrics/` | [prostranstvenyi_metrics](<models/SARIMAX/results/prostranstvenyi_metrics/>) |

Блокноты SARIMAX по регионам: [SARIMAX_CHEL_ipynb_ (3).ipynb](<models/SARIMAX/SARIMAX_CHEL_ipynb_ (3).ipynb>), [SARIMAX_KYROV_ipynb_ (2).ipynb](<models/SARIMAX/SARIMAX_KYROV_ipynb_ (2).ipynb>), [SARIMAX_udmurt_ipynb_ (2).ipynb](<models/SARIMAX/SARIMAX_udmurt_ipynb_ (2).ipynb>), [SARIMAX3_kurgan_ipynb_.ipynb](models/SARIMAX/SARIMAX3_kurgan_ipynb_.ipynb), [SARIMAX3_tumen_ipynb_.ipynb](models/SARIMAX/SARIMAX3_tumen_ipynb_.ipynb).

## 6. Как воспроизвести

### 6.1. Зависимости
```
pip install -r requirements.txt     
```
Для XGBoost есть отдельный файл: [`models/xgboost/requirements.txt`](models/xgboost/requirements.txt). 

### 6.2. Порядок запуска
1. **Сбор данных:** `python utils/gather.py`.
2. **Объединение и предобработка`python utils/combine.py`, `python utils/preprocess.py`.
4. **Запуск методов** методы запускаются через jupyter-lab models/*модель*

### 6.3. Команды запуска методов

| Метод | Команда |
|---|---|
| LightGBM | `jupyter notebook models/lightgbm/PROGNOZ_ELECTRO.ipynb`|
| XGBoost | `python models/xgboost/run_strict_all.py`, затем `python models/xgboost/make_metrics.py` и `python models/xgboost/make_plots.py`; пространственный вариант — `python models/xgboost/xgboost_spatial.py`|
| Random Forest | `jupyter notebook models/random_forest/model.ipynb`|
| SARIMAX | блокноты по регионам в `models/SARIMAX/` (по одному на регион)|
| MLP | `cd models/mlp`, затем выполнить все ячейки `mlp_forecast.ipynb` сверху вниз; в первой ячейке настройки `N_SEEDS`, `N_JOBS`, `RECOMPUTE`; результаты — в `models/mlp/results/`, отчёт — `models/mlp/report.md` |
