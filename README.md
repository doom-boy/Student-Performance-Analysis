# CS2520 - Student Performance Analysis System

### Group name: Tuple of Four

**Members:**
- Aidan Naka
- Elijah Chan
- Grecia Mendoza Cadena
- Juan Byeon

## Run the framework

From this folder, create a project environment with `python -m venv .venv`.
On Windows, install the dependencies with
`.\.venv\Scripts\python.exe -m pip install -r requirements.txt`, then start the
dashboard with `.\.venv\Scripts\python.exe -m streamlit run app.py`.

The dashboard can read the included Math and Portuguese CSVs or a UCI-format CSV you upload.
Uploaded files are used only in the current app session, they're not saved.
Only the data preview works so far. Statistics, charts, and rankings are placeholders.

## Project sections

- `app.py`: dashboard tabs and controls
- `analysis/load_data.py`: CSV loading and format checks
- `analysis/statistics.py`: future averages and pass rates
- `analysis/charts.py`: future charts
- `tests/`: basic checks for working parts of the framework

Run the checks with `.\.venv\Scripts\python.exe -m unittest discover -s tests`.
