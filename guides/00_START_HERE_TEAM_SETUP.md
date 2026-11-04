# START HERE – Complete team setup (Windows)

Follow in order. Commands are for **Windows PowerShell inside VS Code Terminal**, not Git Bash.

## 1. Install software (all four members)
1. Install Python: https://www.python.org/downloads/. During setup tick **Add python.exe to PATH**.
2. Install VS Code: https://code.visualstudio.com/.
3. Install Git for Windows: https://git-scm.com/downloads/win.
4. Install GitHub Desktop: https://desktop.github.com/.
5. Open VS Code > click Extensions (four-square icon) > search **Python** by Microsoft > Install.
6. Restart VS Code after installations.

## 2. Create the online repository (one person = owner)
1. Go to https://github.com/ and sign in.
2. Click **+** at top-right > **New repository**.
3. Repository name: `S15-Robot-Telemetry-Dashboard`
4. Description: `Mission Telemetry Analytics Dashboard using Python, Pandas and Matplotlib`
5. Select **Private**.
6. Leave README, .gitignore and license unchecked (the starter ZIP already contains these).
7. Click **Create repository**.
8. Copy the HTTPS URL. Example: `https://github.com/USERNAME/S15-Robot-Telemetry-Dashboard.git`.

## 3. Clone repository using GitHub Desktop
Do this first on the owner's computer, then each teammate after receiving the invite.
1. Open GitHub Desktop and sign in.
2. Choose **File > Clone repository**.
3. Select **URL** tab and paste the repository URL.
4. Choose a local folder you can find, e.g. Documents.
5. Click **Clone**.
6. In GitHub Desktop choose **Repository > Show in Explorer**. This is your local repository folder.

## 4. Add starter files (owner only)
1. Extract `S15_Fresh_Team_Starter.zip`.
2. Open extracted `S15_Fresh_Team_Starter` folder.
3. Select everything INSIDE it: `.gitignore`, README, requirements, dashboard.py, data, modules and guides.
4. Copy the selected items.
5. Open the cloned repository folder from step 3.
6. Paste the items directly inside it. Do not put the outer starter folder inside the repo.
7. Replace existing files if Windows asks.

## 5. First commit and push (owner only)
1. Open GitHub Desktop. Copied files appear under **Changes**.
2. In Summary enter `Add S15 starter project`.
3. Click **Commit to main**.
4. Click **Push origin**.
5. Open the GitHub repository in a browser and refresh. Confirm dashboard.py, modules, data and guides are visible.

A **commit** saves a checkpoint on your computer. **Push** uploads your commits to GitHub.

## 6. Invite the other three members (owner only)
1. Open repository on GitHub > **Settings**.
2. Find **Collaborators** / **Collaborators and teams** in the left menu.
3. Click **Add people**.
4. Search a teammate's GitHub username or email, select the correct account, and send invite.
5. Repeat for the other members.
6. Each teammate signs in to GitHub and accepts the invitation. Never share passwords.

## 7. Each member clones the shared repo
After accepting the invitation, each member repeats step 3 using the same URL. Each member has their own local copy on their own computer.

## 8. Create your personal branch (each member)
In GitHub Desktop:
1. Open the S15 repository.
2. Click **Current Branch** near the top.
3. Click **New Branch**.
4. Enter your branch name from this table.
5. Ensure branch is based on `main`.
6. Click **Create Branch**.
7. Click **Publish branch**.

| Person | Branch |
|---|---|
| Member 1 – Data Generation | `member-1-data` |
| Member 2 – Analytics | `member-2-analytics` |
| Member 3 – Dashboard | `member-3-dashboard` |
| Member 4 – Alerts/Integration | `member-4-alerts` |

## 9. Open repo in VS Code and prepare Python
In GitHub Desktop choose **Repository > Open in Visual Studio Code**. If unavailable: **Repository > Show in Explorer**, then in VS Code choose **File > Open Folder** and select that repository folder.

In VS Code choose **Terminal > New Terminal**. Check the prompt shows your repo folder. Run each command separately:

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

If PowerShell blocks activation, run this in the same terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Then install requirements if not already installed. If `py` is not recognised, reinstall Python with Add python.exe to PATH and restart VS Code.

## 10. Run the starter project
In the same VS Code Terminal, from the folder containing `dashboard.py`, run:

```powershell
py -m modules.data_generator
py -m streamlit run dashboard.py
```

A browser opens. Keep terminal running. Stop dashboard with **Ctrl+C** in the terminal.

## 11. Save work with Git commands (each member)
Use VS Code Terminal. First confirm the branch:

```powershell
git branch
git status
```

The branch with `*` is the current branch. It must be your own branch, not `main`.

After editing and saving your assigned file(s), run:

```powershell
git add .
git status
git commit -m "Write a short description of your change"
git push -u origin YOUR-BRANCH-NAME
```

Replace `YOUR-BRANCH-NAME` with your branch name. `-u` is needed for the first push of that branch. For later uploads, just use `git push`.

## 12. Fetch, pull and update
Before starting a work session, make sure you are on your own branch:

```powershell
git switch YOUR-BRANCH-NAME
git fetch origin
```

After the owner merges a PR, update your local main branch:

```powershell
git switch main
git pull origin main
```

Return to your own branch and bring in the updated main:

```powershell
git switch YOUR-BRANCH-NAME
git merge main
```

Meaning:
- `fetch` checks what changed online, without applying it to your current files.
- `pull` downloads and applies updates to the branch you are currently on.
- `push` uploads your local commits.
- `merge` combines another branch into your current branch.

## 13. Create Pull Request (each member)
1. Open repository on GitHub website.
2. Click **Pull requests > New pull request**.
3. Set **base** = `main`.
4. Set **compare** = your branch.
5. Click **Create pull request**.
6. Add a title and short explanation, then click **Create pull request**.
7. Tell the owner/integration lead it is ready.

## 14. Review and merge (owner or assigned integration lead)
1. Open Pull requests on GitHub.
2. Open a teammate's PR and review **Files changed**.
3. If correct and no unresolved conflicts, click **Merge pull request** > **Confirm merge**.
4. Repeat for the other PRs.
5. Tell all members to update local main using step 12.

## 15. Common errors
- `py` not recognised: reinstall Python with Add to PATH; restart VS Code.
- `git` not recognised: install Git for Windows; restart VS Code.
- `No module named pandas/streamlit`: activate venv and run `py -m pip install -r requirements.txt`.
- `Activate.ps1 cannot be loaded`: use the temporary execution-policy command in step 9.
- CSV missing: run `py -m modules.data_generator` from repo root.
- `nothing to commit`: no saved changes are detected or they were already committed.
- Push rejected: run `git pull origin YOUR-BRANCH-NAME`, resolve any conflict, then `git push`.
- Do not commit `.venv`; `.gitignore` excludes it.
- If a merge conflict appears, stop and ask the relevant members to resolve it together. Do not delete files or conflict markers blindly.
