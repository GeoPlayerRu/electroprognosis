"""Графики и помесячная таблица метода XGBoost из results/xgboost_strict_predictions.csv.

Запуск (из папки models/xgboost):  python make_plots.py
Результат: results/mape_by_month.csv, results/mape_by_month.png, results/fact_vs_pred.png
"""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results')
FOCUS = 'Челябинск'                                             # область для графика «факт и прогноз»
METHODS = {'pred_noplan_local': 'XGBoost без плана', 'pred_plan_local': 'XGBoost с планом', 'plan_dispatcher': 'План диспетчера'}
COLORS = {'XGBoost без плана': 'tab:blue', 'XGBoost с планом': 'tab:red', 'План диспетчера': 'tab:orange'}

df = pd.read_csv(os.path.join(RES, 'xgboost_strict_predictions.csv'), parse_dates=['date'])
df = df[df['actual_valid']].copy()
df['месяц'] = df['date'].dt.month

# ---- помесячный MAPE по областям и методам
rows = []
for col, name in METHODS.items():
    err = ((df[col] - df['actual']).abs() / df['actual'] * 100).rename('MAPE, %')
    g = pd.concat([df[['область', 'месяц']], err], axis=1).groupby(['область', 'месяц'])['MAPE, %'].mean().reset_index()
    g['метод'] = name
    rows.append(g)
by_month = pd.concat(rows)[['метод', 'область', 'месяц', 'MAPE, %']]
by_month['MAPE, %'] = by_month['MAPE, %'].round(3)
by_month.to_csv(os.path.join(RES, 'mape_by_month.csv'), index=False)

fig, axes = plt.subplots(1, 2, figsize=(14, 4.8), sharey=False)
avg = by_month.groupby(['метод', 'месяц'])['MAPE, %'].mean().unstack(0)
for name in METHODS.values():
    axes[0].plot(avg.index, avg[name], marker='o', color=COLORS[name], label=name)
axes[0].set_title('MAPE по месяцам 2025 года, среднее по 5 областям')
reg = by_month[by_month['метод'] == 'XGBoost с планом'].pivot(index='месяц', columns='область', values='MAPE, %')
for r in reg:
    axes[1].plot(reg.index, reg[r], marker='o', ms=4, label=r)
axes[1].set_title('XGBoost с планом: MAPE по месяцам, по областям')
for ax in axes:
    ax.set_xlabel('месяц'); ax.set_ylabel('MAPE, %'); ax.set_xticks(range(1, 13)); ax.grid(alpha=.3); ax.legend(fontsize=8)
plt.tight_layout(); plt.savefig(os.path.join(RES, 'mape_by_month.png'), dpi=200); plt.close()

# ---- факт и прогноз: последние 14 суток 2025 года
d = pd.read_csv(os.path.join(RES, 'xgboost_strict_predictions.csv'), parse_dates=['date'])
d = d[d['область'] == FOCUS]
last = sorted(d['date'].unique())[-14:]
w = d[d['date'].isin(last)]
x = np.arange(len(w))
fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(x, w['actual'], 'k', lw=1.8, label='факт')
for col, name in METHODS.items():
    ax.plot(x, w[col], color=COLORS[name], lw=1.2, ls='--' if col == 'plan_dispatcher' else '-', label=name)
ax.set_xticks(np.arange(14) * 23 + 11)
ax.set_xticklabels([f'{pd.Timestamp(t):%d.%m}' for t in last], rotation=45)
ax.set_ylabel('МВт·ч'); ax.set_title(f'{FOCUS}: факт и прогноз, {pd.Timestamp(last[0]):%d.%m.%Y} - {pd.Timestamp(last[-1]):%d.%m.%Y}')
ax.legend(ncol=4, loc='upper center', bbox_to_anchor=(0.5, -0.18), frameon=False); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig(os.path.join(RES, 'fact_vs_pred.png'), dpi=200); plt.close()
print('готово: mape_by_month.csv, mape_by_month.png, fact_vs_pred.png')
