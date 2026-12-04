"""XGBoost-модель прогноза на сутки вперёд (23 часа), единый протокол проекта.

Модуль устроен так же, как mlp_model.py: здесь только модель (признаки, параметры,
обучение), а данные, разбиение и метрики берутся из общих модулей
preprocessing.py, split.py, metrics.py.

Одна модель на все часы: строка обучения = один час одних суток (сутки x 23 часа),
час суток - обычный признак. Модель предсказывает не саму нагрузку, а её
отношение к «уровню» (среднее потребление за предыдущие 7 суток): деревья не умеют
выходить за диапазон значений, виденных при обучении, а так уровень и его дрейф
не мешают, и все признаки сопоставимы по масштабу.
"""
import numpy as np
from xgboost import XGBRegressor

import split

LAG_DAYS = (1, 2, 7)        # те же часы 1, 2 и 7 суток назад
LEVEL_DAYS = 7              # «уровень» = среднее потребление за последние 7 суток
HOLIDAYS = {(1, d) for d in range(1, 9)} | {(2, 23), (3, 8), (5, 1), (5, 9), (6, 12), (11, 4)}   # без учёта переносов

# Параметры и их обоснование - в ноутбуке (раздел «Параметры модели»).
XGB_PARAMS = dict(n_estimators=300, learning_rate=0.05, max_depth=6, min_child_weight=5,
                  subsample=0.8, colsample_bytree=0.8, reg_lambda=1.0,
                  tree_method='hist', random_state=0)

FEATURES = ['hour', 'dow', 'is_weekend', 'is_holiday', 'doy',
            'lag1_rel', 'lag2_rel', 'lag7_rel', 'mean1_rel', 'max1_rel']
PLAN_FEATURE = 'plan_rel'


def feature_names(use_plan=True):
    return FEATURES + ([PLAN_FEATURE] if use_plan else [])


def build_features(days, actual, plan, use_plan=True, valid=None):
    """Признаки X (сутки x 23 часа x (1 + число признаков)) и цель Y = actual.

    X[..., 0]  - служебный столбец «уровень» (среднее за 7 предыдущих суток), на него
                 делится цель и умножается прогноз; в признаки он не входит;
    X[..., 1:] - признаки (см. feature_names): календарь, вчерашние / позавчерашние /
                 недельной давности значения того же часа, среднее и максимум вчерашних
                 суток (всё в долях уровня) и, если use_plan, плановое потребление
                 прогнозируемых суток (план публикуется заранее).
    Строка суток i использует только данные суток < i. Первые LEVEL_DAYS суток без признаков (NaN).
    Если передан valid, часы с восстановленным (не измеренным) фактом получают в Y значение NaN
    и в обучении не участвуют.
    """
    n, n_hours = actual.shape
    X = np.full((n, n_hours, 1 + len(feature_names(use_plan))), np.nan)
    hours = np.arange(n_hours, dtype=float)
    for i in range(max(LEVEL_DAYS, max(LAG_DAYS)), n):
        level = actual[i - LEVEL_DAYS:i].mean()
        d = days[i]
        const = lambda v: np.full(n_hours, float(v))
        cols = [const(level), hours, const(d.dayofweek), const(d.dayofweek >= 5),
                const((d.month, d.day) in HOLIDAYS), const(d.dayofyear)]
        cols += [actual[i - lag] / level for lag in LAG_DAYS]
        cols += [const(actual[i - 1].mean() / level), const(actual[i - 1].max() / level)]
        if use_plan:
            cols.append(plan[i] / level)
        X[i] = np.column_stack(cols)
    Y = actual.astype(float).copy()
    if valid is not None:
        Y[~valid] = np.nan
    return X, Y


def _flat(X):
    return X[..., 1:].reshape(-1, X.shape[2] - 1)


def train_model(X, Y, train_idx, threads=1):
    """Обучает XGBoost на сутках train_idx (все 23 часа каждых суток - отдельные строки)."""
    feats = _flat(X[train_idx])
    y = (Y[train_idx] / X[train_idx][..., 0]).ravel()
    ok = ~np.isnan(feats).any(axis=1) & ~np.isnan(y)               # сутки без признаков и пропущенные часы выбрасываем
    return XGBRegressor(n_jobs=threads, **XGB_PARAMS).fit(feats[ok], y[ok])


def _fit_predict(X, Y, train_idx, test_idx, threads=1):
    model = train_model(X, Y, train_idx, threads)
    Xte = X[test_idx]
    pred = model.predict(_flat(Xte)).reshape(len(test_idx), X.shape[1]) * Xte[..., 0]
    return pred


def rolling_forecast(days, X, Y, start=split.FORECAST_START, end=split.FORECAST_END,
                     window_days=None, n_jobs=1, verbose=True):
    """Скользящее окно: для каждых суток прогнозного периода модель обучается заново
    на всех сутках до предыдущего дня включительно."""
    from joblib import Parallel, delayed
    jobs = list(split.rolling_origin(days, start, end, window_days))
    threads = -1 if n_jobs == 1 else 1          # один процесс - XGBoost сам занимает все ядра
    if verbose:
        print(f'Скользящее окно: {len(jobs)} суток (по одному обучению на сутки)', flush=True)
    results = Parallel(n_jobs=n_jobs, verbose=5 if verbose else 0)(
        delayed(_fit_predict)(X, Y, tr, np.array([i]), threads) for i, tr in jobs)
    test_idx = np.array([i for i, _ in jobs])
    return test_idx, np.vstack(results)


def fixed_forecast(days, X, Y, start=split.FORECAST_START, end=split.FORECAST_END):
    """Старая постановка: одно обучение на данных до начала прогнозного периода."""
    train_idx, test_idx = split.fixed_origin(days, start, end)
    return test_idx, _fit_predict(X, Y, train_idx, test_idx, threads=-1)


def cached_rolling(name, days, X, Y, start=split.FORECAST_START, end=split.FORECAST_END,
                   window_days=None, n_jobs=1, cache_dir='results', recompute=False):
    """rolling_forecast с кэшем на диске: повторный запуск ноутбука не пересчитывает модель."""
    import os
    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(cache_dir, f'rolling_{name}_w{window_days}_{start}_{end}.npz')
    if os.path.exists(path) and not recompute:
        z = np.load(path)
        print('Загружено из кэша:', path)
        return z['test_idx'], z['pred']
    test_idx, pred = rolling_forecast(days, X, Y, start, end, window_days, n_jobs)
    np.savez(path, test_idx=test_idx, pred=pred)
    return test_idx, pred
