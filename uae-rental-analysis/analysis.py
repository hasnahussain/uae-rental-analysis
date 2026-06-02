"""
UAE Rental Market Analysis 2023–2025
=====================================
Author  : [Your Name]
Dataset : Simulated from real market data (Dubai Land Department,
          Property Finder Market Watch 2025, Global Property Guide)
Tools   : Python · Pandas · Matplotlib · Seaborn
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Style ─────────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': '#0d1117',
    'axes.facecolor':   '#161b22',
    'axes.edgecolor':   '#30363d',
    'axes.labelcolor':  '#e6edf3',
    'text.color':       '#e6edf3',
    'xtick.color':      '#8b949e',
    'ytick.color':      '#8b949e',
    'grid.color':       '#21262d',
    'grid.linewidth':   0.6,
    'font.family':      'DejaVu Sans',
    'font.size':        11,
})

ACCENT   = '#58a6ff'
PALETTE  = ['#58a6ff','#3fb950','#f78166','#d2a8ff','#ffa657']
EMI_COLORS = {
    'Dubai':          '#58a6ff',
    'Abu Dhabi':      '#3fb950',
    'Sharjah':        '#f78166',
    'Ajman':          '#d2a8ff',
    'Ras Al Khaimah': '#ffa657',
}

df = pd.read_csv('data/uae_rental_data.csv')
print(f"Loaded {len(df):,} listings\n")

# ─────────────────────────────────────────────────────────────────────────────
# FIG 1 · Average Annual Rent by Emirate & Property Type (heatmap)
# ─────────────────────────────────────────────────────────────────────────────
pivot = df.pivot_table(
    values='Annual_Rent_AED', index='Emirate',
    columns='Property_Type', aggfunc='median'
)[['Studio','1BR','2BR','3BR','Villa']]

fig, ax = plt.subplots(figsize=(12, 5))
sns.heatmap(
    pivot / 1000, annot=True, fmt='.0f', cmap='YlOrRd',
    linewidths=0.4, ax=ax, cbar_kws={'label': 'Median Annual Rent (AED 000s)'}
)
ax.set_title('Median Annual Rent by Emirate & Property Type (AED 000s)', fontsize=14, pad=14)
ax.set_xlabel(''); ax.set_ylabel('')
plt.tight_layout()
plt.savefig('images/01_heatmap_rent_emirate_type.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Fig 1 saved")

# ─────────────────────────────────────────────────────────────────────────────
# FIG 2 · Distribution of Monthly Rent — all emirates
# ─────────────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 5, figsize=(16, 4), sharey=False)
for i, (emi, color) in enumerate(EMI_COLORS.items()):
    sub = df[df['Emirate'] == emi]['Monthly_Rent_AED']
    axes[i].hist(sub, bins=30, color=color, alpha=0.85, edgecolor='none')
    axes[i].set_title(emi, fontsize=10, color=color)
    axes[i].set_xlabel('Monthly Rent (AED)', fontsize=8)
    axes[i].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{int(x/1000)}k'))
    axes[i].yaxis.set_visible(False)
    median = sub.median()
    axes[i].axvline(median, color='white', lw=1.2, ls='--')
    axes[i].text(median * 1.05, axes[i].get_ylim()[1] * 0.85,
                 f'Med\n{int(median/1000)}k', color='white', fontsize=7.5)

fig.suptitle('Monthly Rent Distribution by Emirate', fontsize=13, y=1.01)
plt.tight_layout()
plt.savefig('images/02_rent_distribution.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Fig 2 saved")

# ─────────────────────────────────────────────────────────────────────────────
# FIG 3 · Rent per Sq Ft — Top 10 Dubai Neighbourhoods
# ─────────────────────────────────────────────────────────────────────────────
dubai = df[df['Emirate'] == 'Dubai']
top_areas = (
    dubai.groupby('Area')['Rent_Per_SqFt_AED']
    .median().sort_values(ascending=True).tail(10)
)

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.barh(top_areas.index, top_areas.values, color=ACCENT, edgecolor='none', height=0.6)
for bar, val in zip(bars, top_areas.values):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2,
            f'AED {val:.0f}', va='center', fontsize=9, color='#e6edf3')
ax.set_xlabel('Median Rent per Sq Ft (AED/year)')
ax.set_title('Top 10 Dubai Neighbourhoods by Rent per Sq Ft', fontsize=13)
ax.grid(axis='x', alpha=0.3)
ax.set_xlim(0, top_areas.max() * 1.18)
plt.tight_layout()
plt.savefig('images/03_dubai_rent_per_sqft.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Fig 3 saved")

# ─────────────────────────────────────────────────────────────────────────────
# FIG 4 · Furnishing Premium across Emirates
# ─────────────────────────────────────────────────────────────────────────────
furn_emi = df.groupby(['Emirate','Furnishing'])['Annual_Rent_AED'].median().unstack()
furn_emi = furn_emi[['Unfurnished','Semi-Furnished','Furnished']]

fig, ax = plt.subplots(figsize=(11, 5))
x = np.arange(len(furn_emi))
w = 0.25
colors = ['#30363d', '#d2a8ff', '#58a6ff']
for j, (col, c) in enumerate(zip(furn_emi.columns, colors)):
    ax.bar(x + j*w, furn_emi[col]/1000, width=w, label=col, color=c, edgecolor='none')
ax.set_xticks(x + w)
ax.set_xticklabels(furn_emi.index)
ax.set_ylabel('Median Annual Rent (AED 000s)')
ax.set_title('Furnishing Premium: Median Annual Rent by Emirate', fontsize=13)
ax.legend(framealpha=0.2)
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('images/04_furnishing_premium.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Fig 4 saved")

# ─────────────────────────────────────────────────────────────────────────────
# FIG 5 · Year-on-Year Rent Trend 2023→2025
# ─────────────────────────────────────────────────────────────────────────────
trend = (
    df.groupby(['Year_Listed','Emirate'])['Annual_Rent_AED']
    .median().reset_index()
)

fig, ax = plt.subplots(figsize=(10, 5))
for emi, color in EMI_COLORS.items():
    sub = trend[trend['Emirate'] == emi].sort_values('Year_Listed')
    ax.plot(sub['Year_Listed'], sub['Annual_Rent_AED']/1000,
            marker='o', lw=2.2, ms=7, color=color, label=emi)
    last = sub.iloc[-1]
    ax.text(last['Year_Listed'] + 0.05, last['Annual_Rent_AED']/1000,
            emi, fontsize=8.5, color=color, va='center')

ax.set_xticks([2023, 2024, 2025])
ax.set_xlabel('Year')
ax.set_ylabel('Median Annual Rent (AED 000s)')
ax.set_title('Year-on-Year Rent Trend by Emirate (2023–2025)', fontsize=13)
ax.grid(alpha=0.3)
ax.legend(framealpha=0.15, fontsize=9)
plt.tight_layout()
plt.savefig('images/05_yoy_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Fig 5 saved")

# ─────────────────────────────────────────────────────────────────────────────
# FIG 6 · Scatter: Size vs Annual Rent (coloured by Emirate)
# ─────────────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
for emi, color in EMI_COLORS.items():
    sub = df[df['Emirate'] == emi]
    ax.scatter(sub['Size_SqFt'], sub['Annual_Rent_AED']/1000,
               alpha=0.35, s=18, color=color, label=emi, edgecolors='none')

# Regression line
from numpy.polynomial import polynomial as P
x_ = df['Size_SqFt'].values
y_ = df['Annual_Rent_AED'].values / 1000
coefs = np.polyfit(x_, y_, 1)
xline = np.linspace(x_.min(), x_.max(), 200)
ax.plot(xline, np.polyval(coefs, xline), color='white', lw=1.5, ls='--', alpha=0.6, label='Trend')

ax.set_xlabel('Size (sq ft)')
ax.set_ylabel('Annual Rent (AED 000s)')
ax.set_title('Property Size vs Annual Rent across UAE', fontsize=13)
ax.legend(framealpha=0.15, fontsize=9, markerscale=1.5)
ax.grid(alpha=0.25)
plt.tight_layout()
plt.savefig('images/06_size_vs_rent_scatter.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Fig 6 saved")

# ─────────────────────────────────────────────────────────────────────────────
# FIG 7 · Property Type Share by Emirate (stacked bar)
# ─────────────────────────────────────────────────────────────────────────────
share = (
    df.groupby(['Emirate','Property_Type']).size()
    .unstack(fill_value=0)
    .apply(lambda r: r/r.sum()*100, axis=1)
)[['Studio','1BR','2BR','3BR','Villa']]

fig, ax = plt.subplots(figsize=(10, 5))
colors_pt = ['#58a6ff','#3fb950','#f78166','#d2a8ff','#ffa657']
bottom = np.zeros(len(share))
for col, c in zip(share.columns, colors_pt):
    ax.bar(share.index, share[col], bottom=bottom, label=col, color=c, edgecolor='none')
    for i, (v, b) in enumerate(zip(share[col], bottom)):
        if v > 5:
            ax.text(i, b + v/2, f'{v:.0f}%', ha='center', va='center',
                    fontsize=8.5, color='white', fontweight='bold')
    bottom += share[col]

ax.set_ylabel('Share (%)')
ax.set_title('Listing Mix by Emirate & Property Type', fontsize=13)
ax.legend(framealpha=0.15, fontsize=9, loc='upper right')
ax.set_ylim(0, 108)
plt.tight_layout()
plt.savefig('images/07_listing_mix.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Fig 7 saved")

# ─────────────────────────────────────────────────────────────────────────────
# SUMMARY STATS TABLE
# ─────────────────────────────────────────────────────────────────────────────
summary = df.groupby('Emirate').agg(
    Listings          = ('Annual_Rent_AED','count'),
    Median_Annual_AED = ('Annual_Rent_AED','median'),
    Min_Annual_AED    = ('Annual_Rent_AED','min'),
    Max_Annual_AED    = ('Annual_Rent_AED','max'),
    Avg_Size_SqFt     = ('Size_SqFt','mean'),
    Avg_Rent_SqFt     = ('Rent_Per_SqFt_AED','mean'),
).round(0)

print("\n── Summary Statistics ──────────────────────────────────────────────")
print(summary.to_string())
summary.to_csv('data/summary_stats.csv')
print("\n✓ All charts & stats saved successfully!")
