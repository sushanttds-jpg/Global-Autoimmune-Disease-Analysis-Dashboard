# analysis.py
# Global Autoimmune Disease Analysis Dashboard
# Data: illustrative regional dataset. Global case totals are checked against
# published estimates (see README, "Where the numbers come from").
# Personal motivation: dedicated to everyone fighting autoimmune disease

import os

import matplotlib.patches as mpatches
import matplotlib.pyplot as ply
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec

df = pd.read_csv('autoimmune_global.csv')

print("Dataset loaded:")
print(f"  {len(df)} records | {df['Disease'].nunique()} diseases | {df['Region'].nunique()} regions")


df['Saved_Thousands']    = (df['Estimated_Cases_Thousands'] *
                            df['Survival_Rate_Pct'] / 100).round(1)
df['Lost_Thousands']     = (df['Estimated_Cases_Thousands'] *
                            df['Mortality_Rate_Pct'] / 100).round(1)

by_disease = df.groupby('Disease').agg(
    Total_Cases=('Estimated_Cases_Thousands', 'sum'),
    Avg_Survival=('Survival_Rate_Pct', 'mean'),
    Avg_Delay=('Avg_Diagnosis_Delay_Years', 'mean'),
    Total_Saved=('Saved_Thousands', 'sum'),
    Total_Lost=('Lost_Thousands', 'sum')
).reset_index()

by_region = df.groupby('Region').agg(
    Total_Cases=('Estimated_Cases_Thousands', 'sum'),
    Avg_Survival=('Survival_Rate_Pct', 'mean'),
    Avg_Delay=('Avg_Diagnosis_Delay_Years', 'mean')
).reset_index().sort_values('Total_Cases', ascending=True)

lupus_data = df[df['Disease'] == 'Lupus (SLE)'].copy()

disease_colors = {
    'Lupus (SLE)':             '#e76f51',
    'Rheumatoid Arthritis':    '#2a9d8f',
    'Multiple Sclerosis':      '#264653',
    'Type 1 Diabetes':         '#e9c46a',
    "IBD (Crohn's/Colitis)":   '#8ecae6',
}

region_colors = ['#264653','#2a9d8f','#e9c46a','#f4a261','#e76f51','#8ecae6','#a8dadc']

fig = ply.figure(figsize=(20, 15))
fig.patch.set_facecolor('#0d1117')

gs = GridSpec(3, 3, figure=fig, hspace=0.45, wspace=0.38)
ax1 = fig.add_subplot(gs[0, :2])   # global cases by disease
ax2 = fig.add_subplot(gs[0, 2])    # survival rates by disease
ax3 = fig.add_subplot(gs[1, :2])   # lupus: saved vs lost by region
ax4 = fig.add_subplot(gs[1, 2])    # diagnosis delay heatmap
ax5 = fig.add_subplot(gs[2, :2])   # regional survival comparison
ax6 = fig.add_subplot(gs[2, 2])    # summary stats table

def style(ax, title):
    ax.set_facecolor('#161b22')
    ax.tick_params(colors='#c9d1d9', labelsize=8)
    ax.xaxis.label.set_color('#c9d1d9')
    ax.yaxis.label.set_color('#c9d1d9')
    ax.set_title(title, color='#e6edf3', fontsize=10,
                 fontweight='bold', pad=8)
    for spine in ax.spines.values():
        spine.set_edgecolor('#30363d')

fig.suptitle(
    "Global Autoimmune Disease — Survival & Burden Analysis\n"
    "Illustrative regional estimates; global case totals checked against published studies",
    fontsize=14, fontweight='bold', color='#e6edf3', y=0.99
)


style(ax1, "Global Patient Burden — Estimated Cases (Thousands)")

x      = np.arange(len(by_disease))
width  = 0.5
colors = [disease_colors.get(d, '#888') for d in by_disease['Disease']]

bars_saved = ax1.bar(x, by_disease['Total_Saved'],
                     width, color=colors, alpha=0.9, label='Survived')
bars_lost  = ax1.bar(x, by_disease['Total_Lost'],
                     width, bottom=by_disease['Total_Saved'],
                     color=colors, alpha=0.35, label='Mortality')

ax1.set_xticks(x)
ax1.set_xticklabels(by_disease['Disease'], rotation=15, ha='right', fontsize=8)
ax1.set_ylabel("Cases (Thousands)")
ax1.grid(True, alpha=0.15, color='#30363d', axis='y')

survived_patch = mpatches.Patch(color='#3fb950', alpha=0.9, label='Survived')
lost_patch     = mpatches.Patch(color='#f85149', alpha=0.6, label='Mortality')
ax1.legend(handles=[survived_patch, lost_patch],
           facecolor='#161b22', labelcolor='#c9d1d9',
           edgecolor='#30363d', fontsize=8)

for bar, row in zip(bars_saved, by_disease.itertuples()):
    ax1.text(bar.get_x() + bar.get_width()/2,
             row.Total_Cases + 200,
             f'{row.Avg_Survival:.0f}% survival',
             ha='center', va='bottom',
             color='#e6edf3', fontsize=7.5, fontweight='bold')

style(ax2, "Avg Survival Rate\nby Disease (%)")

sorted_d = by_disease.sort_values('Avg_Survival')
bar_colors = [disease_colors.get(d, '#888') for d in sorted_d['Disease']]
bars = ax2.barh(range(len(sorted_d)), sorted_d['Avg_Survival'],
                color=bar_colors, alpha=0.85)

ax2.set_yticks(range(len(sorted_d)))
ax2.set_yticklabels(
    [d.replace(' (', '\n(').replace("'s/", "'s/\n") for d in sorted_d['Disease']],
    fontsize=7
)
ax2.set_xlim(0, 110)
ax2.axvline(x=80, color='yellow', linewidth=1,
            linestyle='--', alpha=0.5, label='80% threshold')
ax2.grid(True, alpha=0.15, color='#30363d', axis='x')
ax2.legend(fontsize=7, facecolor='#161b22',
           labelcolor='#c9d1d9', edgecolor='#30363d')

for bar, val in zip(bars, sorted_d['Avg_Survival']):
    ax2.text(val + 0.5, bar.get_y() + bar.get_height()/2,
             f'{val:.1f}%', va='center', color='#e6edf3', fontsize=7.5)


style(ax3, "Lupus (SLE) — Survival vs Mortality by Region\n"
     "[Condition personally relevant to this project]")

regions   = lupus_data['Region'].tolist()
saved     = lupus_data['Saved_Thousands'].tolist()
lost      = lupus_data['Lost_Thousands'].tolist()
x3        = np.arange(len(regions))
w         = 0.35

ax3.bar(x3 - w/2, saved, w, color='#3fb950', alpha=0.85, label='Survived')
ax3.bar(x3 + w/2, lost,  w, color='#f85149', alpha=0.85, label='Mortality')
ax3.set_xticks(x3)
ax3.set_xticklabels(regions, rotation=25, ha='right', fontsize=8)
ax3.set_ylabel("Patients (Thousands)")
ax3.legend(facecolor='#161b22', labelcolor='#c9d1d9',
           edgecolor='#30363d', fontsize=8)
ax3.grid(True, alpha=0.15, color='#30363d', axis='y')


africa_idx = regions.index('Africa')
ax3.annotate('Highest\nmortality\n(35%)',
             xy=(africa_idx + w/2, lost[africa_idx]),
             xytext=(africa_idx + 1.0, lost[africa_idx] + 10),
             fontsize=7.5, color='#f85149', fontweight='bold',
             arrowprops={'arrowstyle': '->', 'color': '#f85149', 'lw': 1.2})

style(ax4, "Avg Diagnosis Delay\nby Region (Years)")

delay_data = df.groupby('Region')['Avg_Diagnosis_Delay_Years'].mean()
delay_data = delay_data.sort_values(ascending=True)

delay_colors = ['#3fb950' if v < 3 else '#ffa657' if v < 5
                else '#f85149' for v in delay_data.values]

bars4 = ax4.barh(range(len(delay_data)), delay_data.values,
                 color=delay_colors, alpha=0.85)
ax4.set_yticks(range(len(delay_data)))
ax4.set_yticklabels(delay_data.index, fontsize=8)
ax4.set_xlabel("Years to Diagnosis")
ax4.grid(True, alpha=0.15, color='#30363d', axis='x')

for bar, val in zip(bars4, delay_data.values):
    ax4.text(val + 0.05, bar.get_y() + bar.get_height()/2,
             f'{val:.1f} yrs', va='center',
             color='#e6edf3', fontsize=7.5)

p1 = mpatches.Patch(color='#3fb950', label='< 3 yrs (good)')
p2 = mpatches.Patch(color='#ffa657', label='3–5 yrs')
p3 = mpatches.Patch(color='#f85149', label='> 5 yrs (critical)')
ax4.legend(handles=[p1, p2, p3], fontsize=7,
           facecolor='#161b22', labelcolor='#c9d1d9',
           edgecolor='#30363d')


style(ax5, "Survival Rate by Region & Disease (%)")

diseases = df['Disease'].unique()
x5       = np.arange(len(by_region))
n        = len(diseases)
bar_w    = 0.15

for i, disease in enumerate(diseases):
    subset = df[df['Disease'] == disease]
    subset = subset.set_index('Region').reindex(
        by_region['Region']).reset_index()
    offset = (i - n/2) * bar_w + bar_w/2
    ax5.bar(x5 + offset, subset['Survival_Rate_Pct'],
            bar_w,
            color=disease_colors.get(disease, '#888'),
            alpha=0.85,
            label=disease.split(' (')[0])

ax5.set_xticks(x5)
ax5.set_xticklabels(by_region['Region'], rotation=20,
                    ha='right', fontsize=8)
ax5.set_ylabel("Survival Rate (%)")
ax5.set_ylim(0, 115)
ax5.axhline(y=80, color='yellow', linewidth=1,
            linestyle='--', alpha=0.4)
ax5.grid(True, alpha=0.15, color='#30363d', axis='y')
ax5.legend(fontsize=7.5, facecolor='#161b22',
           labelcolor='#c9d1d9', edgecolor='#30363d',
           ncol=2, loc='upper left')


ax6.axis('off')
ax6.set_facecolor('#161b22')

total_cases = df['Estimated_Cases_Thousands'].sum()
total_saved = df['Saved_Thousands'].sum()
total_lost  = df['Lost_Thousands'].sum()
global_surv = (total_saved / total_cases * 100)

# Region and sex summaries, computed from the data rather than typed in
region_stats = df.groupby('Region').agg(
    survival=('Survival_Rate_Pct', 'mean'),
    delay=('Avg_Diagnosis_Delay_Years', 'mean'),
)
best_region, worst_region = region_stats['survival'].idxmax(), region_stats['survival'].idxmin()
fastest_region, slowest_region = region_stats['delay'].idxmin(), region_stats['delay'].idxmax()
female_share = (df['Female_Pct'] * df['Estimated_Cases_Thousands']).sum() / total_cases

rows = [
    ['Total Cases (est.)',    f"{total_cases:,.0f}K people"],
    ['Survived (est.)',       f"{total_saved:,.0f}K"],
    ['Mortality (est.)',      f"{total_lost:,.0f}K"],
    ['Global Survival Rate',  f"{global_surv:.1f}%"],
    ['Best Survival Region',  f"{best_region} ({region_stats.loc[best_region, 'survival']:.0f}%)"],
    ['Worst Survival Region', f"{worst_region} ({region_stats.loc[worst_region, 'survival']:.0f}%)"],
    ['Fastest Diagnosed',     f"{fastest_region} ({region_stats.loc[fastest_region, 'delay']:.1f} yrs avg)"],
    ['Slowest Diagnosed',     f"{slowest_region} ({region_stats.loc[slowest_region, 'delay']:.1f} yrs avg)"],
    ['Most Affected Gender',  f"Female (~{female_share:.0f}% of cases)"],
    ['Diseases Analyzed',     '5 major autoimmune'],
    ['Regions Covered',       '7 global regions'],
    ['Data',                  'Illustrative (see README)'],
]

table = ax6.table(
    cellText=rows,
    colLabels=['Metric', 'Value'],
    cellLoc='left',
    loc='center',
    bbox=[0, -0.02, 1, 1.05]
)
table.auto_set_font_size(False)
table.set_fontsize(8.2)

for (row, col), cell in table.get_celld().items():
    cell.set_facecolor('#161b22')
    cell.set_edgecolor('#30363d')
    cell.set_text_props(color='#e6edf3')
    if row == 0:
        cell.set_facecolor('#21262d')
        cell.set_text_props(color='#58a6ff', fontweight='bold')
    elif row % 2 == 0:
        cell.set_facecolor('#0d1117')

ax6.set_title("Global Summary", color='#e6edf3',
              fontsize=10, fontweight='bold')

# ── FOOTER NOTE ───────────────────────────────────────────
fig.text(0.5, 0.005,
         "Global case totals are close to published estimates except lupus (published: 3.4M). "
         "Regional survival, mortality and diagnosis delays are illustrative, not from a published dataset. "
         "Not for clinical use.",
         ha='center', fontsize=7, color='#555', style='italic')

# ── SAVE ──────────────────────────────────────────────────
os.makedirs('assets', exist_ok=True)
output_path = 'assets/autoimmune_global_dashboard.png'
ply.savefig(output_path,
            dpi=150, bbox_inches='tight',
            facecolor='#0d1117')
ply.close()
print(f"\nDashboard saved to {output_path}")

# Print key stats
print("\n── KEY FINDINGS ────────────────────────────────────")
print(f"Total cases analyzed:    {total_cases:,.0f}K estimated")
print(f"Global survival rate:    {global_surv:.1f}%")
print(f"Lives saved (est.):      {total_saved:,.0f}K")
print(f"Mortality (est.):        {total_lost:,.0f}K")
print(f"Biggest survival gap:    {worst_region} vs {best_region}")
print(f"Diagnosis delay gap:     {slowest_region} ({region_stats.loc[slowest_region, 'delay']:.1f}yr) "
      f"vs {fastest_region} ({region_stats.loc[fastest_region, 'delay']:.1f}yr)")
print("────────────────────────────────────────────────────")