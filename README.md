# S15 – Mission Telemetry Analytics Dashboard

Python Programming and Applications — Course Project, Group 13  
III Semester R&AI, School of ECE, REVA University

Software-only Python project that simulates warehouse robots, analyses their telemetry data, and displays the results through an interactive Streamlit dashboard with alerts.

## Team

| Name | SRN | GitHub | Responsibility |
|---|---|---|---|
| Dhruv Vinod | R25EV010 | [@Dhruv-2209-vinod](https://github.com/Dhruv-2209-vinod) | Data Generation |
| Shreya BY | R25EV049 | [@Shreya-1012](https://github.com/Shreya-1012) | Data Analytics |
| Aaditya Suraj | R25EV001 | [@aadityasuraj776](https://github.com/aadityasuraj776) | Dashboard Development |
| Adhidev Pradeepkumar | R25EV002 | [@adhidevpradeep8525-cell](https://github.com/adhidevpradeep8525-cell) | Alerts and Integration |

## What This Project Does

This project simulates telemetry data from five warehouse robots. It generates readings such as battery level, speed, temperature, distance travelled, tasks completed, obstacles detected, robot status, and warehouse zone. Python libraries are used to generate, organize, and analyse the data. A Streamlit dashboard displays the results using tables, graphs, performance metrics, and alerts, helping users monitor the simulated robot fleet.

## Libraries Used

- **NumPy:** Generates simulated robot telemetry readings.
- **Pandas:** Organizes, stores, reads, and analyses telemetry data.
- **Streamlit:** Builds the interactive dashboard.
- **Matplotlib:** Creates graphs and charts for data visualization.

## Project Structure

```text
S15-Mission-Telemetry-Analytics-Dashboard/
│
├── data/
│   └── robot_telemetry.csv
│
├── modules/
│   ├── data_generator.py
│   ├── analytics.py
│   └── alerts.py
│
├── dashboard.py
├── requirements.txt
└── README.md
```

## How to Run It

### Run on Windows (VS Code Terminal / PowerShell)

1. Open the project folder in VS Code.
2. Select **Terminal → New Terminal**.
3. Run the following commands one at a time:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py -m modules.data_generator
py -m streamlit run dashboard.py
```

If activation is blocked, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

If `py` is not recognised, install Python from https://www.python.org/downloads/, select **Add python.exe to PATH**, and restart VS Code.

## Important Note

Keep the CSV column names unchanged:

`timestamp, robot_id, speed, battery, temperature, distance, tasks_completed, obstacles_detected, status, zone`

The project currently uses simulated telemetry data, not readings collected from physical robots.

## Git Collaboration

Each member works on their own Git branch, commits and pushes their changes, and then opens a Pull Request to the `main` branch.

**Do not perform normal project work directly on `main`.**

## Milestones

- [x] M0 – Team charter and repository setup
- [x] M1 – Data generation and CSV creation
- [x] M2 – Data analytics using Pandas
- [x] M3 – Alert detection and integration
- [x] M4 – Streamlit dashboard and data visualization
