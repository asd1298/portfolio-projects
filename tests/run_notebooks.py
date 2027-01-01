"""Execute the portfolio in a temporary workspace; leave source notebooks intact."""
import os
import shutil
import tempfile
from pathlib import Path

import nbformat
import pandas as pd
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = (
    "01_Clinic_Operations_BI.ipynb",
    "02_AI_Adoption_Quality.ipynb",
    "03_Missed_Visit_Risk_Model.ipynb",
    "04_Banking_SQL_Modernization.ipynb",
    "06_Claims_AR_Aging.ipynb",
    "Python_Fundamentals_18_Exercises.ipynb",
)
CSV_FILES = (
    "clinic_daily_synthetic.csv",
    "ai_adoption_synthetic.csv",
    "missed_visits_synthetic.csv",
    "banking_reconciliation_synthetic.csv",
)
SQL_FILES = ("clinic_kpis.sql", "bank_schema.sql", "bank_reports.sql")
PNG_FILES = ("clinic_bi_preview.png", "ai_adoption_preview.png", "missed_visit_preview.png")


def check_notebook(path, workspace):
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    for cell in notebook.cells:
        if cell.cell_type == "code":
            assert cell.execution_count is not None, f"Missing saved execution: {path.name}"
            assert not any(o.output_type == "error" for o in cell.outputs), path.name

    executed = NotebookClient(notebook, kernel_name="python3", timeout=120,
                              resources={"metadata": {"path": str(workspace)}}).execute()
    for cell in executed.cells:
        if cell.cell_type == "code":
            assert cell.execution_count is not None, f"Unexecuted cell: {path.name}"
            assert not any(o.output_type == "error" for o in cell.outputs), path.name
    print(f"PASS {path.name}", flush=True)


def main():
    os.environ.setdefault("MPLBACKEND", "module://matplotlib_inline.backend_inline")
    with tempfile.TemporaryDirectory(prefix="portfolio-check-") as temp:
        workspace = Path(temp) / "portfolio"
        shutil.copytree(ROOT, workspace, ignore=shutil.ignore_patterns(
            ".git", ".github", ".venv", "__pycache__", ".ipynb_checkpoints"))
        os.environ.setdefault("MPLCONFIGDIR", str(Path(temp) / "matplotlib"))
        # Remove expected generated files first so stale copies cannot pass.
        for name in CSV_FILES + SQL_FILES + PNG_FILES:
            (workspace / name).unlink()
        assert set(NOTEBOOKS) <= {p.name for p in workspace.glob("*.ipynb")}
        # Include newly added notebooks automatically.
        for path in sorted(workspace.glob("*.ipynb")):
            check_notebook(path, workspace)
        for name in CSV_FILES:
            pd.testing.assert_frame_equal(
                pd.read_csv(ROOT / name), pd.read_csv(workspace / name),
                check_exact=False, rtol=1e-10, atol=1e-10)
        for name in SQL_FILES:
            assert (ROOT / name).read_text().strip() == (workspace / name).read_text().strip(), name
        for name in PNG_FILES:
            assert (workspace / name).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), name
        print("PASS regenerated CSV, SQL, and PNG outputs", flush=True)


if __name__ == "__main__":
    main()
