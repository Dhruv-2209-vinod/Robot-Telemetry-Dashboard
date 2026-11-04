# MEMBER 3 – Streamlit Dashboard

**Your job:** display robot data and analysis in a web dashboard. Your file is `dashboard.py`. Your branch is `member-3-dashboard`.

## Step 1 – Open your branch
In VS Code > **Terminal > New Terminal**:
```powershell
git switch member-3-dashboard
git status
```
If it does not exist, create it in GitHub Desktop using Current Branch > New Branch > `member-3-dashboard` > Create Branch > Publish branch.

## Step 2 – Open the dashboard file
In VS Code Explorer, open `dashboard.py` in the project root. The starter dashboard already shows metric cards, battery and temperature charts, a battery history chart, robot summary, zone summary, alerts and raw data.

## Step 3 – Run the existing dashboard first
From the project root in VS Code Terminal:
```powershell
py -m modules.data_generator
py -m streamlit run dashboard.py
```
A browser tab opens. Leave the terminal running. Stop the app by clicking the terminal and pressing **Ctrl+C**.

## Step 4 – Add a tasks-completed chart
In `dashboard.py`, find this line:
```python
st.subheader("Robot summary")
```
Immediately ABOVE it, insert:
```python
st.subheader("Tasks completed by robot")
task_summary = filtered.groupby("robot_id")["tasks_completed"].sum()

fig, ax = plt.subplots()
ax.bar(task_summary.index, task_summary.values)
ax.set_title("Total tasks completed")
ax.set_ylabel("Tasks")
st.pyplot(fig)
plt.close(fig)
```
Save using **Ctrl+S**.

## Step 5 – Test your change
Run:
```powershell
py -m streamlit run dashboard.py
```
Confirm the new bar chart appears. Stop with **Ctrl+C**.

## Step 6 – Commit and push
```powershell
git status
git add dashboard.py
git status
git commit -m "Add robot tasks comparison chart"
git push -u origin member-3-dashboard
```
For later pushes use `git push`.

## Step 7 – Open Pull Request
On GitHub: **Pull requests > New pull request**. Base `main`, compare `member-3-dashboard`. Title: `Add robot tasks comparison chart`. Create the PR and inform the owner.

## Step 8 – After merge
```powershell
git switch main
git pull origin main
git switch member-3-dashboard
git merge main
```
