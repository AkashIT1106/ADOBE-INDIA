# Day 2 — Environment Setup, Python Runtime & Git Verification

| Field | Details |
| :--- | :--- |
| **Program** | Adobe India Hackathon / Student Challenges |
| **Challenge** | Challenge 2 |
| **Domain** | Domain 2 – Software Development & Cloud Technologies |
| **Timeline** | Week 1 – Day 2 |
| **Operating System** | Windows 11 (`Windows-11-10.0.26300-SP0`, AMD64) |
| **Date Verified** | 2026-12-28 |

---

## 1. Environment Verification Summary

| Component | Status | Detected Version / Details | Path / Notes |
| :--- | :---: | :--- | :--- |
| **Python** | Verified | `Python 3.13.0` (64-bit AMD64) | `C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe` *(Note: not currently on default `PATH`; Windows Store alias appears first)* |
| **pip** | Verified | `pip 24.2` | `C:\Users\AKASH\AppData\Local\Programs\Python\Python313\Lib\site-packages\pip` |
| **Jupyter Notebook** | Installed & Verified | `notebook 7.7.0`, `jupyterlab 4.7.0`, `ipykernel 7.4.0`, `nbconvert 7.18.0`, `nbformat 5.11.1`, `nbclient 0.11.0`, `IPython 9.19.1` | Installed during Phase 1 via `pip install ipykernel nbconvert nbformat notebook` |
| **Primary IDE (VS Code)** | Verified | `1.150.0` (commit `c1c08d4bc39acf595a956a93846b9cd257d466af`, x64) | `C:\Users\AKASH\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd` |
| **Secondary IDE (PyCharm)** | Detected | `PyCharm 2025.1.1.1` | `C:\Program Files\JetBrains\PyCharm 2025.1.1.1` |
| **Git** | Verified | `git version 2.47.3.windows.1` | Bundled via GitHub Desktop 3.5.2 at `C:\ProgramData\AKASH\GitHubDesktop\app-3.5.2\resources\app\git\cmd\git.exe` *(not on global `PATH`)* |

> **Evidence Reference:** Full verbatim terminal logs are saved in [`Evidence/environment/environment_inspection_log.txt`](../Evidence/environment/environment_inspection_log.txt) and [`Evidence/environment/git_config_and_status_log.txt`](../Evidence/environment/git_config_and_status_log.txt). No GUI screenshots were captured; terminal logs serve as the authentic verification evidence.

---

## 2. Python Installation & Runtime Verification

### 2.1 PATH Issue Discovered
Running `where.exe python` initially resolved to the Microsoft Store execution alias stub rather than Python 3.13:

```powershell
> where.exe python
C:\Users\AKASH\AppData\Local\Microsoft\WindowsApps\python.exe
```

Inspection of `AppData\Local\Programs\Python\` confirmed a complete **Python 3.13.0** installation already exists at:

```text
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe
```

### 2.2 Verifying Python 3.13.0 & pip

```powershell
> C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe --version
Python 3.13.0

> C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe -m pip --version
pip 24.2 from C:\Users\AKASH\AppData\Local\Programs\Python\Python313\Lib\site-packages\pip (python 3.13)
```

Detailed runtime metadata:

```text
3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)]
Windows-11-10.0.26300-SP0
```

> **Recommended Manual Follow-up:** Add `C:\Users\AKASH\AppData\Local\Programs\Python\Python313\` and `C:\Users\AKASH\AppData\Local\Programs\Python\Python313\Scripts\` to your Windows User `PATH` (above `WindowsApps`) so `python`, `pip`, and `jupyter` work directly in any terminal.

---

## 3. IDE Availability Verification

Two professional IDEs are installed on this system:

```powershell
> code.cmd --version
1.150.0
c1c08d4bc39acf595a956a93846b9cd257d466af
x64
```

- **Visual Studio Code `1.150.0`** — CLI available via `code` / `code.cmd`.
- **JetBrains PyCharm `2025.1.1.1`** — detected in `C:\Program Files\JetBrains\`.

---

## 4. Jupyter Notebook Installation & Verification

Initially, only `pip 24.2` was installed in Python 3.13 (`jupyter` was missing). It was installed safely with:

```powershell
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe -m pip install --no-input ipykernel nbconvert nbformat notebook
```

### Actual Output of `python -m jupyter --version`

```text
Selected Jupyter core packages...
IPython          : 9.19.1
ipykernel        : 7.4.0
ipywidgets       : not installed
jupyter_client   : 8.10.0
jupyter_core     : 5.9.1
jupyter_server   : 2.21.3
jupyterlab       : 4.7.0
nbclient         : 0.11.0
nbconvert        : 7.18.0
nbformat         : 5.11.1
notebook         : 7.7.0
qtconsole        : not installed
traitlets        : 5.16.1
```

This enables both interactive notebook editing (`python -m jupyter notebook`) and automated headless execution (`python -m nbconvert --to notebook --execute --inplace`).

---

## 5. Creating and Executing a Standalone Python File

Created [`Day2/hello_adobe.py`](hello_adobe.py) to demonstrate writing, saving, and running a standalone Python script from the terminal.

### Command Executed

```powershell
C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe Day2/hello_adobe.py
```

### Actual Output

```text
========================================================
Adobe India Hackathon / Student Challenges — Challenge 2
Domain 2: Software Development & Cloud Technologies
Week 1 | Day 2: Environment & Runtime Verification
========================================================
Python Version    : 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)]
Executable Path   : C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe
Operating System  : Windows-11-10.0.26300-SP0
Architecture      : AMD64
Status            : Python runtime executed successfully!
========================================================
```

Saved log: [`Evidence/execution/day2_script_execution_log.txt`](../Evidence/execution/day2_script_execution_log.txt).

---

## 6. Git Installation, Configuration & Basic Commands

### 6.1 Git Installation Discovery
Standalone `git` was not on the default system `PATH`. Inspection located the Git executable bundled with **GitHub Desktop 3.5.2**:

```text
C:\ProgramData\AKASH\GitHubDesktop\app-3.5.2\resources\app\git\cmd\git.exe
```

```powershell
> git --version
git version 2.47.3.windows.1
```

> **Recommended Manual Follow-up:** Optionally install standalone [Git for Windows](https://git-scm.com/download/win) (or add the GitHub Desktop `cmd` folder to `PATH`) so `git` works directly without the full path.

### 6.2 Git Global Configuration Verification

```powershell
> git config --list --global
filter.lfs.clean=git-lfs clean -- %f
filter.lfs.smudge=git-lfs smudge -- %f
filter.lfs.process=git-lfs filter-process
filter.lfs.required=true
user.name=AkashIT1106
user.email=akashaaksss@gmail.com
```

### 6.3 Remote Repository Check (Before Initializing)
Verified the existing GitHub remote `https://github.com/AkashIT1106/ADOBE-INDIA.git` using:

```powershell
> git ls-remote https://github.com/AkashIT1106/ADOBE-INDIA.git
# (exit code 0, no output -> repository exists and is currently empty)
```

### 6.4 Core Git Workflow Commands Used

```powershell
git init -b main                                                  # Initialize local repository on 'main' branch
git remote add origin https://github.com/AkashIT1106/ADOBE-INDIA.git
git status                                                        # Inspect untracked/staged files
git add .                                                         # Stage all intended project files
git commit -m "Complete Adobe India Challenge 2 Week 1 Tasks"     # Create commit snapshot
git push -u origin main                                           # Push to GitHub and set upstream tracking
```

The actual `git status`, `git log`, and remote push verification output are archived in [`Evidence/environment/git_config_and_status_log.txt`](../Evidence/environment/git_config_and_status_log.txt).

---

## 7. Quick Reference: Everyday Git Commands

| Command | Purpose |
| :--- | :--- |
| `git --version` | Verify installed Git version |
| `git config --list --global` | Inspect user identity and global settings |
| `git init` | Initialize a new local Git repository |
| `git status` | Show working tree and staging area status |
| `git add <file>` / `git add .` | Stage specific files or all changes |
| `git commit -m "message"` | Record staged snapshot with a descriptive message |
| `git remote -v` | Display linked remote repository URLs |
| `git push -u origin main` | Upload local commits to GitHub |
| `git log --oneline` | View compact commit history |

---

## 8. Issues Encountered & Resolutions

1. **Windows Store `python.exe` stub shadowed Python 3.13:**
   - *Resolution:* Invoked the real interpreter directly at `C:\Users\AKASH\AppData\Local\Programs\Python\Python313\python.exe` and documented adding it to User `PATH`.
2. **`jupyter` stack was missing from Python 3.13:**
   - *Resolution:* Installed `ipykernel`, `nbconvert`, `nbformat`, and `notebook` via `pip` and verified versions with `python -m jupyter --version`.
3. **`git` was not on system `PATH`:**
   - *Resolution:* Located and verified `git version 2.47.3.windows.1` bundled inside GitHub Desktop 3.5.2 and recommended standalone Git for Windows / `PATH` setup as an optional follow-up.
4. **Remote repository check before init:**
   - *Resolution:* Ran `git ls-remote` first to confirm `ADOBE-INDIA.git` was empty so no existing commits or files would be overwritten.
