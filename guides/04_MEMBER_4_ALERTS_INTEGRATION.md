# MEMBER 4 – Alerts and Integration

**Your job:** detect abnormal robot readings and help test the combined project. Your file is `modules/alerts.py`. Your branch is `member-4-alerts`.

## Step 1 – Open your branch
In VS Code > **Terminal > New Terminal**:
```powershell
git switch member-4-alerts
git status
```
If it does not exist, create it in GitHub Desktop using Current Branch > New Branch > `member-4-alerts` > Create Branch > Publish branch.

## Step 2 – Open your file
In VS Code Explorer open `modules` > `alerts.py`. Starter code already checks low battery, critical battery, high temperature, stopped status and Active-with-zero-speed.

## Step 3 – Add an obstacle alert
Find this line inside the `for robot_id, rows in df.groupby("robot_id"):` loop:
```python
latest = rows.sort_values("timestamp").iloc[-1]
```
Immediately below it, add:
```python
if latest["obstacles_detected"] >= 3:
    alerts.append(
        f"WARNING: {robot_id} detected {latest['obstacles_detected']} obstacles in its latest reading."
    )
```
Save with **Ctrl+S**. Keep the indentation exactly as shown (the `if` has 8 spaces before it, inside the loop).

## Step 4 – Test alerts
In VS Code Terminal:
```powershell
py -m modules.data_generator
py -c "from modules.analytics import load_telemetry; from modules.alerts import check_alerts; print('\n'.join(check_alerts(load_telemetry())))"
```
It should print warning messages or the no-problems message.

## Step 5 – Commit and push
```powershell
git status
git add modules/alerts.py
git status
git commit -m "Add obstacle detection alert"
git push -u origin member-4-alerts
```
For later pushes use `git push`.

## Step 6 – Open Pull Request
On GitHub: **Pull requests > New pull request**. Base `main`, compare `member-4-alerts`. Title: `Add obstacle detection alert`. Create the PR and inform the repository owner.

## Step 7 – Integration checks after PRs are merged
The owner or assigned integrator should:
1. Review each PR and its **Files changed** tab.
2. Merge the PRs only after checking that they do not rename shared CSV columns.
3. Update local main:
```powershell
git switch main
git pull origin main
```
4. Run full project:
```powershell
py -m modules.data_generator
py -m streamlit run dashboard.py
```
5. Confirm charts, tables and alerts appear. Ask the relevant member to fix errors in their own file.

You coordinate integration; you are not expected to write everyone else's code.
