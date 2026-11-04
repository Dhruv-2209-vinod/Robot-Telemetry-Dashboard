# MEMBER 1 – Robot Data Generation

**Your job:** create realistic simulated telemetry for five warehouse robots. Your file is `modules/data_generator.py`. Your branch is `member-1-data`.

## Step 1 – Open your branch
Open the S15 folder in VS Code. Choose **Terminal > New Terminal**. Run:
```powershell
git switch member-1-data
git status
```
If Git says the branch does not exist, create it in GitHub Desktop: Current Branch > New Branch > `member-1-data` > Create Branch > Publish branch.

## Step 2 – Open the correct file
In VS Code Explorer (left sidebar), open `modules` > `data_generator.py`. The complete starter code is already present.

## Step 3 – Understand the code
- `robot_ids` lists five simulated robots.
- The outer `for` loop works through each robot.
- The inner `for` loop creates repeated readings.
- `rng` generates repeatable random readings.
- `generate_telemetry()` returns a Pandas table (DataFrame).
- `save_telemetry()` writes that table into `data/robot_telemetry.csv`.

The shared columns are timestamp, robot_id, speed, battery, temperature, distance, tasks_completed, obstacles_detected, status and zone. Do not rename them.

## Step 4 – Make your assigned improvement
At the bottom of the file, find:
```python
data = generate_telemetry()
```
Change it to:
```python
data = generate_telemetry(readings_per_robot=40)
```
This asks for 40 readings for each of five robots, so the CSV should have 200 rows instead of 150. Save with **Ctrl+S**.

## Step 5 – Test in VS Code Terminal
Run:
```powershell
py -m modules.data_generator
py -c "import pandas as pd; d=pd.read_csv('data/robot_telemetry.csv'); print(d.shape); print(d.head())"
```
Expected row count is 200 (the shape includes the column count as the second number).

## Step 6 – Commit and push
Run these one at a time:
```powershell
git status
git add modules/data_generator.py data/robot_telemetry.csv
git status
git commit -m "Increase simulated robot telemetry readings"
git push -u origin member-1-data
```
For later pushes on this branch, use `git push` only.

## Step 7 – Open your Pull Request
On GitHub website: repository > **Pull requests** > **New pull request**. Choose base `main`, compare `member-1-data`. Title: `Increase simulated robot telemetry readings`. Click **Create pull request** and inform the owner.

## Step 8 – After merge
```powershell
git switch main
git pull origin main
git switch member-1-data
git merge main
```
