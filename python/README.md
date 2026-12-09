# DataPilot Python companion

A local CSV profiling and cleanup script built with Python and Pandas. Files stay on your machine. This is independent of the browser demo, which uses JavaScript and does not call a Python server.

## Requirements

- Python 3.10 or newer
- pandas 2.x

## Run

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install pandas
python datapilot.py path/to/input.csv --output cleaned.csv
```

The script reports row and column counts, missing values and descriptive statistics for numeric columns. It fills missing numeric values with the column median (or 0 if the column is entirely empty), fills missing text values with an empty string and writes a new CSV only when `--output` is supplied. The input file is never overwritten by default.
