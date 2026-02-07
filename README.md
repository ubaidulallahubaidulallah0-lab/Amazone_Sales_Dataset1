# Amazon Sales Dashboard

Simple Streamlit dashboard that uses `pandas`, `numpy`, `seaborn`, and `matplotlib` to visualize `amazon_sales_dataset.csv`.

Quick start

1. Create a virtual environment (recommended):

```bash
python -m venv .venv
```

2. Activate the environment:

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the dashboard:

```bash
streamlit run app.py
```

Notes

- Place `amazon_sales_dataset.csv` next to `app.py` (already present in the repo).
- The app auto-detects numeric and categorical columns and provides distribution, count, scatter, and correlation visualizations.
