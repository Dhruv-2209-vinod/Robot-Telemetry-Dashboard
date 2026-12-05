# S15 – Mission Telemetry Analytics Dashboard

**Python Programming and Applications — Course Project, Group 13**  
III Semester R&AI, School of ECE, REVA University

## 1. About the Project

The Mission Telemetry Analytics Dashboard is a Python-based project that simulates and monitors a fleet of five warehouse robots. It generates simulated telemetry readings, analyses robot performance, identifies abnormal conditions, and displays the results through an interactive Streamlit dashboard.

## 2. Problem Statement

Warehouse robots perform tasks such as transporting materials and moving goods between different zones. Monitoring their battery levels, speed, temperature, and operational status is important for identifying potential problems.

Our project demonstrates how robot telemetry data can be generated, analysed, and visualized to help monitor robot performance and detect possible operational issues.

## 3. Project Objectives

- Generate simulated telemetry data for five warehouse robots.
- Store and manage readings using Pandas.
- Analyse robot performance and operational statistics.
- Detect abnormal conditions using an alert system.
- Display telemetry information through an interactive dashboard.
- Visualize robot performance using graphs and charts.

## 4. Technologies and Libraries

| Library | Purpose |
|---|---|
| NumPy | Generates simulated telemetry readings |
| Pandas | Data handling and analysis |
| Streamlit | Interactive dashboard development |
| Matplotlib | Graphs and data visualization |

## 5. Team Members

| Name | SRN | GitHub | Responsibility |
|---|---|---|---|
| Dhruv Vinod | R25EV010 | [Dhruv-2209-vinod](https://github.com/Dhruv-2209-vinod) | Data Generation |
| Shreya BY | R25EV049 | [Shreya-1012](https://github.com/Shreya-1012) | Data Analytics |
| Aaditya Suraj | R25EV001 | [aadityasuraj776](https://github.com/aadityasuraj776) | Dashboard Development |
| Adhidev Pradeepkumar | R25EV002 | [adhidevpradeep8525-cell](https://github.com/adhidevpradeep8525-cell) | Alerts and Integration |

## 6. Project Structure

```text
ppa-project-13/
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

## 7. Installation and Execution

### Requirements

- Python 3
- Visual Studio Code (recommended)
- Required Python libraries listed in `requirements.txt`

### Steps to Run

Open the project folder in VS Code and open a terminal.

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required libraries:

```powershell
py -m pip install -r requirements.txt
```

Generate the robot telemetry dataset:

```powershell
py -m modules.data_generator
```

Launch the Streamlit dashboard:

```powershell
py -m streamlit run dashboard.py
```

The dashboard will open in your web browser.

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 8. Dashboard Screenshots

### Dashboard Output 01
![Dashboard 01](screenshots/01.png)

### Dashboard Output 02
![Dashboard 02](screenshots/02.png)

### Dashboard Output 03
![Dashboard 03](screenshots/03.png)

### Dashboard Output 04
![Dashboard 04](screenshots/04.png)

### Dashboard Output 05
![Dashboard 05](screenshots/05.png)

### Dashboard Output 06
![Dashboard 06](screenshots/06.png)

### Dashboard Output 07
![Dashboard 07](screenshots/07.png)


## 9. Data Source

The project uses synthetic telemetry data generated using Python and NumPy. The readings simulate robot parameters such as battery level, speed, temperature, distance travelled, tasks completed, obstacles detected, status, and warehouse zone.

The project does not currently collect data from physical robots.

## 10. Git Collaboration

Each team member works on an individual Git branch. Changes are committed and pushed to GitHub, followed by Pull Requests to merge the work into the `main` branch.

Normal project development is carried out on individual branches rather than directly on `main`.

## 11. Future Scope

- Integration with actual warehouse robots and sensors.
- Real-time telemetry collection.
- Database integration for long-term data storage.
- Advanced predictive maintenance and performance analysis.

## 12. Conclusion

The project demonstrates how Python libraries can be used to generate, process, analyse, and visualize simulated robot telemetry data. The dashboard provides a convenient way to monitor a fleet of warehouse robots and identify potential operational issues.
