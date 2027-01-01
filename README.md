<div align="center">

<img src="portfolio-banner.png" alt="Healthcare Technology and Data Analytics Portfolio: clinical operations, business intelligence and software implementation" width="100%">

[**Featured projects**](#featured-projects) · [**Project library**](#project-library) · [**Run locally**](#run-locally) · [**IIT learning library**](https://github.com/asd1298/iit-data-science-portfolio)

</div>

## From clinical workflows to better business decisions

Career focus: healthcare technology implementation, clinical operations analytics, and AI adoption.

These applied demonstrations turn operational questions into measurable insights and reproducible solutions. The linked IIT learning library documents the underlying technical practice.

**Tools:** Python · Pandas · SQL · SQLite · Excel · Tableau · Matplotlib · scikit-learn · Jupyter

## Featured projects

| Clinic Operations BI | AI Adoption & Quality | Missed Visit Risk |
|:---:|:---:|:---:|
| <a href="01_Clinic_Operations_BI.ipynb"><img src="clinic_bi_preview.png" alt="Clinic operations dashboard" width="270"></a> | <a href="02_AI_Adoption_Quality.ipynb"><img src="ai_adoption_preview.png" alt="Adoption and quality monitoring dashboard" width="270"></a> | <a href="03_Missed_Visit_Risk_Model.ipynb"><img src="missed_visit_preview.png" alt="Missed visit model evaluation" width="270"></a> |
| Identify capacity and attendance gaps: Central has 95.4% scheduled utilization but only 77.0% completed. | Track rollout progress and quality: simulated audit pass rate moves from 73.2% to 83.6%. | Compare a synthetic risk model with a baseline: weak held-out discrimination and calibration limit use. |
| [Notebook](01_Clinic_Operations_BI.ipynb) · [Excel dashboard](Clinic_Operations_BI.xlsx) · [Interactive Tableau dashboard](https://public.tableau.com/app/profile/aashvi.doshi/viz/ClinicOperationsSyntheticPractice/ClinicOperationsSyntheticPractice) | [Notebook](02_AI_Adoption_Quality.ipynb) · [Implementation playbook](AI_Implementation_Playbook.md) | [Notebook](03_Missed_Visit_Risk_Model.ipynb) |

The interactive Tableau dashboard uses a separate fictional clinic-day dataset, so its totals do not need to match the notebook or Excel demo.

## Project library

| Project | Business question | Tools & skills |
|---|---|---|
| [Clinic Operations BI](01_Clinic_Operations_BI.ipynb) | Where do missed visits and scheduling gaps affect utilization? | Python, SQL, Excel, KPIs |
| [AI Adoption & Quality](02_AI_Adoption_Quality.ipynb) | How can adoption and quality be monitored during a rollout? | Python, dashboards, project planning |
| [Missed Visit Risk](03_Missed_Visit_Risk_Model.ipynb) | How does a hypothetical outreach model compare with a baseline? | Python, scikit-learn, model evaluation |
| [Banking SQL Modernization](04_Banking_SQL_Modernization.ipynb) | Can reporting balances be reconciled with transaction records? | Python, SQLite, transaction integrity |
| [Claims A/R Aging](06_Claims_AR_Aging.ipynb) | Which receivables are open at cutoff, and do totals reconcile? | Python, SQLite, reconciliation |
| [Python Fundamentals](Python_Fundamentals_18_Exercises.ipynb) | How can foundational programming concepts be applied concisely? | Python, functions, control flow |

Project identifiers remain stable: 05 is currently unassigned, and the Python fundamentals notebook is unnumbered.

## Learning & development

The applied projects above complement a separate [IIT Guwahati data science learning library](https://github.com/asd1298/iit-data-science-portfolio), which follows a progression from Python fundamentals through analysis and visualization. See the [learning paths](Learning_Path.md) for the wider MBA, IIT, EDUCBA, and coding-practice roadmap.

## Run locally

[![Notebook checks](https://github.com/asd1298/portfolio-projects/actions/workflows/notebooks.yml/badge.svg?branch=main)](https://github.com/asd1298/portfolio-projects/actions/workflows/notebooks.yml)

Open the notebooks in Anaconda/Jupyter or your preferred Python environment. The pinned requirements are tested on Python 3.12.

```bash
python -m pip install -r requirements.txt
python -m notebook
```

Run each notebook from this repository's directory. The Python fundamentals notebook uses reproducible fixed examples; uncomment the optional input lines for interactive practice. The Excel dashboard and implementation playbook can be opened directly without running Python.

To execute all notebooks in fresh kernels without changing the saved notebooks or repository artifacts:

```bash
python tests/run_notebooks.py
```

The checks execute actual notebook cells in a temporary workspace, reconcile regenerated CSV/SQL files, and verify generated chart files. They do not establish clinical validity.

---

<sub>Practice projects and reconstructed learning examples use fictional data. No patient or employer records, proprietary course materials, or credentials are included. Models and systems are educational demonstrations, not validated clinical or production tools.</sub>
