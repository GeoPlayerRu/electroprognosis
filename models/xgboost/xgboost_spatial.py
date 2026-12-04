"""Пространственный XGBoost: учёт нескольких областей (задача 2).

Использует общие модули проекта (preprocessing.py, split.py) и локальную модель из
xgboost_model.py. Сравниваются три подхода, все на одном и том же XGBoost с теми же
параметрами и по тому же протоколу скользящего окна:

* local   - отдельная модель на каждую область, только её собственные данные;
* spatial - модель области + признаки других областей, известные к моменту прогноза:
            вчерашние значения соседей (в долях их уровня) и их плановое потребление на
            прогнозируемые сутки (если use_plan);
* pooled  - одна общая модель на все области сразу (строки всех областей вместе,
            область указана признаком), то есть области делят знания о форме суток.

Все области приводятся к общим суткам (пересечение дат), чтобы индексы суток совпадали.
"""
import numpy as np
import pandas as pd

import preprocessing as pp
import split
import xgboost_model as xm

NEIGHBOR_FEATURES = ['lag1_rel', 'mean1_rel']      # история соседей: вчерашний час и среднее за вчера (в долях уровня)
NEIGHBOR_PLAN = 'plan_rel'                          # план соседей на прогнозируемый час (если use_plan)


def load_regions(paths):
    """paths: {имя области: путь к clean csv}. Возвращает (общие сутки, {область: (ACTUAL, PLAN, VALID)}).

    Как в preprocessing.py: в сутках 23 часа, пропуски заполняются прошлым значением и помечаются в VALID.
    Если в файле пропущен целый час (как у Кургана 15.02.2022), строка добавляется как «пропущенная»,
    чтобы сутки не выпадали и области остались согласованными по датам.
    """
    raw = {}
    for name, path in paths.items():
        df = pd.read_csv(path, parse_dates=['date'], index_col='date').sort_index()
        df = df[df.index.hour < pp.HOURS_PER_DAY]
        full = pd.date_range(df.index.min().normalize(),
                             df.index.max().normalize() + pd.Timedelta(hours=pp.HOURS_PER_DAY - 1), freq='h')
        df = df.reindex(full[full.hour < pp.HOURS_PER_DAY])
        df['actual_missing'] = df['actual_missing'].fillna(True).astype(bool)
        df[[pp.TARGET, pp.PLAN]] = df[[pp.TARGET, pp.PLAN]].ffill()
        raw[name] = pp.to_day_matrices(df)
    common = None
    for days, *_ in raw.values():
        common = days if common is None else common.intersection(days)
    out = {}
    for name, (days, actual, plan, valid) in raw.items():
        idx = days.get_indexer(common)
        out[name] = (actual[idx], plan[idx], valid[idx])
    return common, out


def build_all(days, data, use_plan):
    """Локальные признаки каждой области (xgboost_model.build_features)."""
    X, Y = {}, {}
    for name, (actual, plan, valid) in data.items():
        X[name], Y[name] = xm.build_features(days, actual, plan, use_plan=use_plan, valid=valid)
    return X, Y


def neighbor_columns(X, region, use_plan):
    """Признаки соседей для области region: столбцы из локальных признаков других областей."""
    names = xm.feature_names(use_plan)
    feats = NEIGHBOR_FEATURES + ([NEIGHBOR_PLAN] if use_plan else [])
    cols, labels = [], []
    for other in X:
        if other == region:
            continue
        for f in feats:
            k = 1 + names.index(f)
            cols.append(X[other][..., k:k + 1])
            labels.append(f'{other}: {f}')
    return np.concatenate(cols, axis=2), labels


def spatial_design(X, region, use_plan):
    """Матрица признаков «область + соседи»; столбец 0 (уровень) остаётся служебным."""
    cols, labels = neighbor_columns(X, region, use_plan)
    return np.concatenate([X[region], cols], axis=2), xm.feature_names(use_plan) + labels


def pooled_design(X):
    """Матрицы признаков для общей модели: локальные признаки + признак области (one-hot)."""
    names = list(X)
    out = {}
    for k, name in enumerate(names):
        onehot = np.zeros(X[name].shape[:2] + (len(names),))
        onehot[..., k] = 1.0
        out[name] = np.concatenate([X[name], onehot], axis=2)
    return out, [f'область: {n}' for n in names]


def blocks(days, start, end, window_days=None, step_days=1):
    """Блоки прогноза по протоколу split.rolling_origin. step_days=1 - строго по протоколу
    (модель переобучается на каждые сутки); step_days=k - одна модель на k суток подряд
    (обучение по-прежнему только на данных ДО первых суток блока), это ускоряет расчёт в k раз."""
    jobs = list(split.rolling_origin(days, start, end, window_days))
    for k in range(0, len(jobs), step_days):
        grp = jobs[k:k + step_days]
        yield np.array([i for i, _ in grp]), grp[0][1]


def rolling_local(days, Xd, Yd, start, end, window_days=None, step_days=1):
    """local / spatial: по одной модели на область. Xd, Yd - словари {область: матрица}."""
    test_idx, preds = None, {}
    for name in Xd:
        rows, idx = [], []
        for te, tr in blocks(days, start, end, window_days, step_days):
            rows.append(xm._fit_predict(Xd[name], Yd[name], tr, te, threads=-1))
            idx.append(te)
        preds[name] = np.vstack(rows)
        test_idx = np.concatenate(idx)
    return test_idx, preds


def rolling_pooled(days, Xd, Yd, start, end, window_days=None, step_days=1):
    """pooled: одна модель на все области на каждый блок."""
    rows = {name: [] for name in Xd}
    idx = []
    for te, tr in blocks(days, start, end, window_days, step_days):
        Xtr = np.concatenate([Xd[n][tr] for n in Xd])
        Ytr = np.concatenate([Yd[n][tr] for n in Xd])
        model = xm.train_model(Xtr, Ytr, np.arange(len(Xtr)), threads=-1)
        for n in Xd:
            Xte = Xd[n][te]
            rows[n].append(model.predict(xm._flat(Xte)).reshape(len(te), Xte.shape[1]) * Xte[..., 0])
        idx.append(te)
    return np.concatenate(idx), {n: np.vstack(r) for n, r in rows.items()}


def cached(path, fn, recompute=False):
    """Кэш результатов на диске: повторный запуск ноутбука не пересчитывает модели."""
    import os
    if os.path.exists(path) and not recompute:
        z = np.load(path, allow_pickle=True)
        print('Загружено из кэша:', path)
        return z['test_idx'], z['preds'].item()
    test_idx, preds = fn()
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    np.savez(path, test_idx=test_idx, preds=np.array(preds, dtype=object))
    return test_idx, preds
