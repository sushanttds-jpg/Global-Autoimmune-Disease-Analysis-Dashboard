# Global Autoimmune Disease Analysis Dashboard
### Epidemiological Outcomes, Diagnosis Delays & Regional Survival Disparities

[![CI Pipeline](https://github.com/sushanttds-jpg/Global-Autoimmune-Disease-Analysis-Dashboard/actions/workflows/ci.yml/badge.svg)](https://github.com/sushanttds-jpg/Global-Autoimmune-Disease-Analysis-Dashboard/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)

An exploratory data analysis of five major autoimmune conditions across seven world regions: case counts, survival, diagnosis delays and the female share of patients, drawn as one six-panel dashboard. Global case totals are checked against published studies; the regional figures are illustrative.

> *This project holds deep personal significance. It was built while someone close to me navigated Lupus (SLE) Stage III, reflecting a genuine motivation to understand and illuminate health outcome disparities worldwide.*

---

## 📊 Dashboard Preview

![Global Autoimmune Disease Analysis Dashboard](assets/autoimmune_global_dashboard.png)

---

## 📁 Repository Structure

```
Global-Autoimmune-Disease-Analysis-Dashboard/
├── .github/workflows/ci.yml          # lint, tests, script run on every push
├── assets/
│   └── autoimmune_global_dashboard.png   # 6-panel dashboard (made by analysis.py)
├── tables/                           # summary CSVs (made by export_tables.py)
├── tests/                            # data checks and tests for metrics.py
├── autoimmune_global.csv             # illustrative regional dataset (35 rows)
├── metrics.py                        # the calculations, with no plotting
├── analysis.py                       # draws the dashboard and prints the key numbers
├── export_tables.py                  # saves the summary tables as CSV
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🔬 What the dashboard shows

The regional figures in this dataset are illustrative (see [Where the numbers come from](#-where-the-numbers-come-from)), so read these as what the dashboard displays, not as published findings.

1. **Overall survival:** a case-weighted **83.5%** across 39.3 million estimated cases (32.8 million survived, 6.5 million deaths).
2. **Regional gap:** average survival ranges from **59.6%** in Africa to **91.6%** in Europe and **91.2%** in North America.
3. **Diagnosis delay:** patients in Africa wait **6.9 years** on average for a diagnosis, against **1.8 years** in Europe.
4. **Sex:** about **66.5%** of cases are female (case-weighted). The share varies a lot by disease: **89%** for lupus, about **47%** for type 1 diabetes.
5. **Lupus by region:** survival in the lupus rows runs from **92%** (North America) down to **78%** (South Asia) and **65%** (Africa), with diagnosis delays from 3.5 to 8 years.

---

## 📈 Diseases in the dataset

Numbers are computed from `autoimmune_global.csv`. "Avg survival", delay and female share are simple averages over the seven regions; "case-weighted" survival counts each region by its number of cases, which is what the first chart shows.

| Disease | Cases in dataset | Avg survival | Case-weighted survival | Avg diagnosis delay | Female share (avg) |
|---|---|---|---|---|---|
| **Lupus (SLE)** | 5.1 million | 82.4% | 86.4% | 5.5 years | 89% |
| **Rheumatoid Arthritis** | 16.5 million | 76.3% | 79.8% | 3.9 years | 74% |
| **Multiple Sclerosis** | 2.83 million | 83.0% | 91.6% | 4.4 years | 70% |
| **Type 1 Diabetes** | 8.0 million | 80.0% | 84.3% | 1.6 years | 47% |
| **IBD (Crohn's / Colitis)** | 6.85 million | 79.0% | 86.2% | 4.0 years | 51% |

**Regions:** North America • Europe • East Asia • South Asia • Latin America • Africa • Middle East

---

## 🚀 Getting Started

### 1. Clone & Set Up Environment
```bash
git clone https://github.com/sushanttds-jpg/Global-Autoimmune-Disease-Analysis-Dashboard.git
cd Global-Autoimmune-Disease-Analysis-Dashboard

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Generate Analysis & Charts
```bash
python3 analysis.py
```
The dashboard is saved to `assets/autoimmune_global_dashboard.png`, and the key numbers are printed in the terminal.

### 3. Save the summary tables
```bash
python3 export_tables.py
```
Writes `tables/by_disease.csv`, `tables/by_region.csv` and `tables/published_check.csv`.

### 4. Run the tests
```bash
python3 -m unittest discover tests
```
The tests check the dataset's structure and value ranges, that the global case totals stay close to the published figures below, and that each calculation in `metrics.py` gives the right answer on a small made-up table (including the case-weighted averages).

---

## 🌐 Where the numbers come from

I checked the dataset's **global case totals** against published estimates:

| Disease | This dataset | Published estimate | Source |
|---|---|---|---|
| Rheumatoid Arthritis | 16.5 M | 17.6 M (2020) | GBD 2021 RA Collaborators, *Lancet Rheumatol* 2023 ([PMC10546867](https://pmc.ncbi.nlm.nih.gov/articles/PMC10546867/)) |
| Type 1 Diabetes | 8.0 M | 8.4 M (2021) | Gregory et al., *Lancet Diabetes Endocrinol* 2022;10(10):741–760 ([PubMed 36113507](https://pubmed.ncbi.nlm.nih.gov/36113507/)) |
| IBD | 6.85 M | 6.8 M (2017) | GBD 2017 IBD Collaborators, *Lancet Gastroenterol Hepatol* 2020;5(1):17–30 ([PubMed 31648971](https://pubmed.ncbi.nlm.nih.gov/31648971/)) |
| Multiple Sclerosis | 2.83 M | 2.8 M (2020) | Atlas of MS, 3rd edition, *Mult Scler J* 2020 ([PMC7720355](https://pmc.ncbi.nlm.nih.gov/articles/PMC7720355)) |
| Lupus (SLE) | 5.1 M | 3.41 M | Tian et al., *Ann Rheum Dis* 2023;82(3):351–356 ([PubMed 36241363](https://pubmed.ncbi.nlm.nih.gov/36241363/)) |

Four of the five totals are within about 7% of the published figure. **Lupus is about 50% too high** in this dataset, so the lupus panels overstate its size.

**What is illustrative:** the split of cases by region, the survival and mortality rates, the diagnosis delays and the female shares were not taken from a single published dataset. They are rough values chosen to reflect the general direction reported in the literature (for example, longer diagnosis delays where specialist care is scarce). "Survival rate" also has no defined time horizon here (5-year? 10-year?), so it should not be compared with published survival statistics.

This project is for learning data analysis and visualization. It is not a source of medical or epidemiological facts and is not for clinical use.

---

## 👤 Author
**Sushant Singh Thapa**  
School of Mathematical Sciences, Tribhuvan University, Kathmandu  
🎯 Building toward Erasmus Mundus EMJM in Data Science & AI  
[![GitHub](https://img.shields.io/badge/GitHub-sushanttds--jpg-181717?style=flat&logo=github)](https://github.com/sushanttds-jpg)
