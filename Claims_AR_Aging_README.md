# Claims A/R Aging & Reconciliation

MBA SQL practice applied to healthcare operations, using nine synthetic claims and a fixed December 31, 2026 cutoff. This is a practice demonstration, not a live billing or claims-processing system.

## Run
Open `06_Claims_AR_Aging.ipynb` in Anaconda/Jupyter or VS Code with a Python 3 kernel and SQLite 3.25+. Run All. No downloads, external files or third-party Python packages are required. All fixture data are embedded. All cells were executed in Python and results saved.

## Results
- Positive A/R: $650; billed $800 less $140 payments and $10 adjustments.
- $100 (15.38%) is in the 91+ bucket.
- Assertions check cutoff, boundaries, aggregate join behavior, credits and rollback.

No personal or employer data. Aging is based on bill date; production systems need validated data and reconciliation rules. The notebook contains the full query, output and interview questions.
