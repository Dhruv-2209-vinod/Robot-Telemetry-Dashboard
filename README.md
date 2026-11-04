# S15 – Mission Telemetry Analytics Dashboard
Software-only Python project: simulate warehouse robots, analyse their telemetry, and show a Streamlit dashboard with alerts.

## Team roles
1. Member 1: data generation — `modules/data_generator.py`
2. Member 2: Pandas analytics — `modules/analytics.py`
3. Member 3: dashboard — `dashboard.py`
4. Member 4: alerts and integration — `modules/alerts.py`

## Run on Windows (VS Code Terminal / PowerShell)
Open the project folder in VS Code. Choose **Terminal > New Terminal** and run these one at a time:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m modules.data_generator
py -m streamlit run dashboard.py
```
If activation is blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```
If `py` is not recognised, install Python from https://www.python.org/downloads/, tick **Add python.exe to PATH**, then restart VS Code.

Keep the CSV column names unchanged: `timestamp, robot_id, speed, battery, temperature, distance, tasks_completed, obstacles_detected, status, zone`.

Each member works on their own Git branch, commits and pushes their changes, then opens a Pull Request to `main`. Do not do normal project work directly on `main`.
