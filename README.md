Prophet forecasting demo

This small project simulates weekly COVID-like cases and fits a Prophet model with two regressors (`mobility` and `vaccination_pct`). It saves interactive Plotly plots and a CSV forecast.

Quick start

1. Activate your venv (PowerShell):

```powershell
& C:\Users\secha\OneDrive\Documents\VScode\.venv\Scripts\Activate.ps1
```

2. Install dependencies (if not already installed):

```powershell
python -m pip install -r requirements.txt
```

3. Run the script:

```powershell
& C:\Users\secha\OneDrive\Documents\VScode\.venv\Scripts\python.exe c:/Users/secha/OneDrive/Documents/VScode/prophet_run.py
```

What the script does

- Generates simulated weekly data (3 years).
- Trains a Prophet model with `mobility` and `vaccination_pct` regressors.
- Saves `forecast.csv` with the full forecast table.
- Produces interactive HTML plots (if `plotly` is installed):
  - `forecast_plot.html`
  - `components_plot.html`
- If Plotly is not available, the script saves static PNGs instead:
  - `forecast_plot.png`
  - `components_plot.png`

Files

- `prophet_run.py` — runnable script (doesn't shadow installed `prophet` package).
- `forecast.csv` — generated CSV (created when script runs).
- `forecast_plot.html`, `components_plot.html` — interactive plots (if Plotly installed).
- `prophet_old.py`, `prophet_original.py` — backups kept in the workspace.

Notes

- Prophet requires a working CmdStan installation for the `prophet` backend; if you encounter errors during fitting, ensure `cmdstanpy` and CmdStan are set up correctly.
- The script writes outputs to the current working directory (the workspace root).

If you'd like, I can:
- Add CLI options to control horizon and output paths,
- Save PNGs in addition to HTML even when Plotly available,
- Move backups to a `backup/` folder and commit the cleaned state.
