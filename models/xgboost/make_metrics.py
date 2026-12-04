"""Сборка единых файлов результатов метода XGBoost из сохранённых прогнозов.

Читает results/spatial_predictions.csv и results/xgboost_strict_predictions.csv,
считает метрики ЕДИНЫМИ функциями проекта (lib/metrics.py) и пишет:
  results/metrics.csv          - метрики по каждой области, варианту и режиму
  results/metrics_summary.csv  - среднее по областям и диапазон (min-max) по областям

Запуск (из папки models/xgboost):  python make_metrics.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'lib'))      # общие модули проекта

import numpy as np
import pandas as pd
from sklearn.metrics import r2_score

import metrics

RES = os.path.join(HERE, 'results')
PERIOD = '2025, год (365 суток)'
H = 23                                                          # часов в сутках (preprocessing.HOURS_PER_DAY)

# источник -> протокол переобучения -> {столбец прогноза: (метод, вариант, режим)}
SOURCES = [
    ('spatial_predictions.csv', 'скользящее окно, переобучение раз в 7 суток', {
        'pred_noplan_local': ('XGBoost', 'локальная', 'без плана'), 'pred_noplan_neighbors': ('XGBoost', '+ соседи', 'без плана'),
        'pred_noplan_pooled': ('XGBoost', 'общая', 'без плана'), 'pred_plan_local': ('XGBoost', 'локальная', 'с планом'),
        'pred_plan_neighbors': ('XGBoost', '+ соседи', 'с планом'), 'pred_plan_pooled': ('XGBoost', 'общая', 'с планом'),
        'plan_dispatcher': ('План диспетчера (опорная линия)', '—', '—'), 'pred_yesterday': ('Как вчера (опорная линия)', '—', '—')}),
    ('xgboost_strict_predictions.csv', 'скользящее окно, переобучение каждые сутки', {
        'pred_noplan_local': ('XGBoost', 'локальная', 'без плана'), 'pred_plan_local': ('XGBoost', 'локальная', 'с планом')}),
]


def day_matrix(frame, col):
    return frame.sort_values(['date', 'hour'])[col].to_numpy(dtype=float).reshape(-1, H)


rows = []
for fname, protocol, cols in SOURCES:
    df = pd.read_csv(os.path.join(RES, fname), parse_dates=['date'])
    for region, d in df.groupby('область', sort=False):
        y = day_matrix(d, 'actual')
        valid = d.sort_values(['date', 'hour'])['actual_valid'].to_numpy(dtype=bool).reshape(-1, H)
        for col, (method, variant, mode) in cols.items():
            if fname != SOURCES[0][0] and method != 'XGBoost':
                continue                                       # опорные линии берём один раз
            p = day_matrix(d, col)
            e = metrics.evaluate(y, p, valid)
            allh, peak = e.iloc[0], e.iloc[1]
            rows.append({'метод': method, 'вариант': variant, 'режим': mode, 'протокол': protocol, 'область': region,
                         'период оценки': PERIOD, 'суток': len(y),
                         'MAE, МВт·ч': allh['MAE'], 'RMSE, МВт·ч': allh['RMSE'], 'MAPE, %': allh['MAPE, %'],
                         'R2': r2_score(y[valid], p[valid]), 'MAPE пиковых часов, %': peak['MAPE, %'],
                         'Top-1, %': metrics.peak_hit_rate(y, p, valid, 1) * 100,
                         'Top-3, %': metrics.peak_hit_rate(y, p, valid, 3) * 100,
                         'Top-5, %': metrics.peak_hit_rate(y, p, valid, 5) * 100})

out = pd.DataFrame(rows)
num = ['MAE, МВт·ч', 'RMSE, МВт·ч', 'MAPE, %', 'R2', 'MAPE пиковых часов, %', 'Top-1, %', 'Top-3, %', 'Top-5, %']
out[num] = out[num].round(3)
out.to_csv(os.path.join(RES, 'metrics.csv'), index=False)

key = ['метод', 'вариант', 'режим', 'протокол', 'период оценки']
g = out.groupby(key, sort=False)
summary = g[num].mean().round(3)
for c in ['Top-1, %', 'Top-3, %', 'Top-5, %']:
    summary[c + ' (min–max по областям)'] = g[c].agg(lambda s: f'{s.min():.1f}–{s.max():.1f}')
summary['областей'] = g.size()
summary.reset_index().to_csv(os.path.join(RES, 'metrics_summary.csv'), index=False)
print('metrics.csv:', out.shape, '| metrics_summary.csv:', summary.shape)
