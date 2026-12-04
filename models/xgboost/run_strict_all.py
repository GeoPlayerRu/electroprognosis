"""Строгий протокол: локальный XGBoost, переобучение на КАЖДЫЕ сутки, все пять областей.

Для каждых суток прогнозного периода (lib/split.py, по умолчанию весь 2025 год, 365 суток) модель
обучается заново на всех данных до предыдущих суток. Два режима: без планового потребления и с ним.
Результат: results/xgboost_strict_predictions.csv (долгий формат), затем python make_metrics.py.

Запуск (из папки models/xgboost):  python run_strict_all.py
Время: около 4 минут на область и режим на одном ядре (всего около 40 минут).
Пример быстрой проверки:  python run_strict_all.py --start 2025-01-01 --end 2025-01-05 --regions Киров
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'lib'))                   # общие модули проекта
sys.path.insert(0, HERE)                                        # код метода XGBoost

import numpy as np
import pandas as pd

import split
import xgboost_model as xm
import xgboost_spatial as xs

REGION_FILES = {'Киров': '33_kyrov.csv', 'Курган': '37_kurgan.csv', 'Тюмень': '71_tumen.csv',
                'Челябинск': '75_chelyabinsk.csv', 'Удмуртия': '94_udmurtya.csv'}

ap = argparse.ArgumentParser()
ap.add_argument('--start', default=split.FORECAST_START)
ap.add_argument('--end', default=split.FORECAST_END)
ap.add_argument('--regions', nargs='*', default=list(REGION_FILES))
ap.add_argument('--out', default=os.path.join(HERE, 'results', 'xgboost_strict_predictions.csv'))
args = ap.parse_args()

parts = []
for name in args.regions:
    days, data = xs.load_regions({name: os.path.join(ROOT, 'data', 'clean', REGION_FILES[name])})
    actual, plan, valid = data[name]
    preds = {}
    for key, use_plan in (('noplan', False), ('plan', True)):
        X, Y = xm.build_features(days, actual, plan, use_plan=use_plan, valid=valid)
        test_idx, preds[key] = xm.rolling_forecast(days, X, Y, args.start, args.end, n_jobs=1, verbose=False)
        print(f'{name}, {"с планом" if use_plan else "без плана"}: готово', flush=True)
    td = days[test_idx]
    parts.append(pd.DataFrame({
        'date': np.repeat(td, 23), 'область': name, 'hour': np.tile(np.arange(23), len(td)),
        'actual': actual[test_idx].ravel(), 'actual_valid': valid[test_idx].ravel(),
        'plan_dispatcher': plan[test_idx].ravel(), 'pred_yesterday': actual[test_idx - 1].ravel(),
        'pred_noplan_local': preds['noplan'].ravel(), 'pred_plan_local': preds['plan'].ravel()}))
os.makedirs(os.path.dirname(args.out), exist_ok=True)
pd.concat(parts).to_csv(args.out, index=False)
print('Сохранено:', args.out)
