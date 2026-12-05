# Global Autoimmune Disease Analysis Dashboard
### Epidemiological Outcomes, Diagnosis Delays & Regional Survival Disparities

[![CI Pipeline](https://github.com/sushanttds-jpg/Global-Autoimmune-Disease-Analysis-Dashboard/actions/workflows/ci.yml/badge.svg)](https://github.com/sushanttds-jpg/Global-Autoimmune-Disease-Analysis-Dashboard/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)

An epidemiological exploratory data analysis (EDA) examining survival rates, diagnostic delays, and regional healthcare inequalities across five major autoimmune conditions globally.

> *This project holds deep personal significance. It was built while someone close to me navigated Lupus (SLE) Stage III, reflecting a genuine motivation to understand and illuminate health outcome disparities worldwide.*

---

## 📊 Dashboard Preview

![Global Autoimmune Disease Analysis Dashboard](assets/autoimmune_global_dashboard.png)

---

## 📁 Repository Structure

```
Global-Autoimmune-Disease-Analysis-Dashboard/
├── .github/workflows/
│   └── ci.yml                                     # Automated test & script validation workflow
├── assets/
│   ├── autoimmune_global_dashboard.png            # 6-panel comprehensive dashboard output
│   └── regional_survival_analysis.png             # Regional survival rate breakdown chart
├── autoimmune_global.csv                          # Multi-regional epidemiological dataset
├── analysis.py                                    # Full data analysis and visualization pipeline
├── requirements.txt                               # Python dependencies (pandas, numpy, matplotlib)
├── .gitignore                                     # Clean VCS exclusions
├── LICENSE                                        # MIT License
└── README.md                                      # Documentation & findings
```

---

## 🔬 Key Research Findings

1. **Global Survival Average:** **83.5%** survival rate across all analyzed conditions (~32.8 million patients).
2. **The Regional Inequality Gap:** A stark contrast between Africa (**60.0%** average survival) and North America (**92.0%**).
3. **Diagnostic Delay Crisis:** Patients in Africa face an average **7.4 years** diagnostic delay compared to **1.8 years** in Western Europe.
4. **Gender Disproportion:** Approximately **72%** of all diagnosed autoimmune patients globally are female.
5. **Lupus (SLE) Prognosis:** South Asia records a **78.0%** survival rate for advanced SLE cases, heavily influenced by regional access to specialized biologic therapies.

---

## 📈 Diseases & Scope Analyzed

| Disease | Global Cases (est.) | Avg Survival | Diagnosis Delay | Primary Target Group |
|---|---|---|---|---|
| **Lupus (SLE)** | ~5.0 Million | 82.4% | 4.8 Years | Women 15–44 |
| **Rheumatoid Arthritis** | ~16.5 Million | 79.1% | 2.5 Years | Women 30–60 |
| **Multiple Sclerosis** | ~2.8 Million | 83.0% | 3.2 Years | Young Adults 20–40 |
| **Type 1 Diabetes** | ~7.8 Million | 80.3% | 0.8 Years | Children & Teens |
| **IBD (Crohn's / Colitis)** | ~6.8 Million | 82.4% | 2.1 Years | Young Adults 15–35 |

**Geographic Coverage:** North America • Europe • East Asia • South Asia • Latin America • Sub-Saharan Africa • Middle East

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
Outputs are automatically rendered and saved into `assets/autoimmune_global_dashboard.png`.

---

## 🌐 Data Sources & Methodology
* **WHO** Global Health Observatory
* **CDC** Lupus Data Center & Autoimmune Statistics
* **Global Burden of Disease Study 2021** (GBD, PMC10546867)
* **IDF** Diabetes Atlas 2023
* **Multiple Sclerosis International Federation** Atlas 2023

*Disclaimer: Dataset synthesized from published global health survey estimates for comparative epidemiological research and portfolio illustration. Not intended for direct medical or diagnostic use.*

---

## 👤 Author
**Sushant Singh Thapa**  
School of Mathematical Sciences, Tribhuvan University, Kathmandu  
🎯 Building toward Erasmus Mundus EMJM in Data Science & AI  
[![GitHub](https://img.shields.io/badge/GitHub-sushanttds--jpg-181717?style=flat&logo=github)](https://github.com/sushanttds-jpg)
