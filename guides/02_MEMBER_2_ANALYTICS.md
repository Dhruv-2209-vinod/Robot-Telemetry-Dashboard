# MEMBER 2 – Pandas Data Analytics

**Your job:** calculate useful summaries from the robot CSV. Your file is `modules/analytics.py`. Your branch is `member-2-analytics`.

## Step 1 – Open your branch
In VS Code choose **Terminal > New Terminal**, then run:
```powershell
git switch member-2-analytics
git status
```
If it does not exist, create and publish it in GitHub Desktop: Current Branch > New Branch > enter `member-2-analytics` > Create Branch > Publish branch.

## Step 2 – Open your file
In VS Code Explorer, open `modules` > `analytics.py`. The starter functions already load the CSV, calculate overview metrics, summarize each robot, show battery history and compare warehouse zones.

## Step 3 – Understand Pandas used here
- `read_csv()` reads the CSV into a DataFrame.
- `groupby("robot_id")` groups readings by robot.
- `mean()` calculates an average.
- `sum()` totals values.
- `max()` finds the maximum.
- `agg()` calculates several summaries together.

## Step 4 – Add a robot ranking function
Go to the bottom of `modules/analytics.py`. Add this complete function after the existing functions:
```python
def get_robot_ranking(df: pd.DataFrame) -> pd.DataFrame:
    ranking = df.groupby("robot_id").agg(
        total_tasks=("tasks_completed", "sum"),
        total_distance=("distance", "max"),
        average_battery=("battery", "mean")
    ).reset_index()

    ranking = ranking.sort_values(
        by="total_tasks",
        ascending=False
    )
    ranking.insert(0, "rank", range(1, len(ranking) + 1))
    return ranking.round(2)
```
Save with **Ctrl+S**.

## Step 5 – Test your function
In VS Code Terminal run:
```powershell
py -m modules.data_generator
py -c "from modules.analytics import load_telemetry, get_robot_ranking; d=load_telemetry(); print(get_robot_ranking(d))"
```
You should see a ranking table with rank, robot ID, tasks, distance and average battery.

## Step 6 – Commit and push
```powershell
git status
git add modules/analytics.py
git status
git commit -m "Add robot performance ranking analytics"
git push -u origin member-2-analytics
```
For later pushes use `git push`.

## Step 7 – Open Pull Request
On GitHub: **Pull requests > New pull request**. Base `main`, compare `member-2-analytics`. Title: `Add robot performance ranking analytics`. Click **Create pull request** and inform the owner.

## Step 8 – After merge
```powershell
git switch main
git pull origin main
git switch member-2-analytics
git merge main
```
