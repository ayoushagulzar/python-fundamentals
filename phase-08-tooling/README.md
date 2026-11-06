# Phase 08 – Tooling

Notes on the tools *around* my code: which Python runs it and which packages it can see.

Tested on Windows 10/11 with Python 3.14, in PowerShell and Git Bash. Commands for macOS/Linux are noted where they differ.

## Contents

| Topic | Where | Status |
| --- | --- | --- |
| Virtual environments, pip, `requirements.txt` | This README | Done |
| VS Code debugger | This README | Done |
| logging | `logging_demo.py` | Planned |
| pytest | `calculator.py` + `test_calculator.py` | Planned |

Once the `.py` files are added, run any of them with `python <file>.py` from inside this folder.

## The big idea: PATH

> When I type a command, Windows searches the folders in PATH, top to bottom, and runs the first match.

- That is why plain `python` ran MSYS2's Python on my PC: its folder sits higher in PATH than Windows Python.
- That is also what activating a venv does: it puts `.venv\Scripts` at the top of PATH, so `python` and `pip` mean the venv's copies.

## The five tools

### 1. `py` vs `python`

- `python` runs whichever Python is first in PATH. On my PC that was MSYS2's, which builds a Linux-style venv (a `bin` folder) that Windows can't activate.
- `py` is the Windows Python launcher. It finds the real Windows Python whatever PATH says. (`py -0` lists every Python it can see.) It exists only on Windows; on macOS/Linux use `python3`.
- **Rule:** create venvs with `py -m venv .venv`. Once the venv is active, plain `python` is safe.

### 2. Virtual environment (venv)

A venv is a private folder (`.venv`) with its own Python and its own packages for one project, so projects don't fight over package versions.

- **Create** once per project: `py -m venv .venv`
- **Activate** in each new terminal. This moves `.venv\Scripts` to the front of PATH.
- **Leave** with `deactivate`.
- **Never commit it.** Put `.venv/` in `.gitignore`. Anyone can rebuild it from `requirements.txt`.

### 3. pip (via `python -m pip`)

pip installs packages. Always run it as `python -m pip ...`, not bare `pip`.

- `python -m pip` installs into the Python that is running.
- Bare `pip` uses whichever `pip` is first in PATH, which may belong to a different Python.

### 4. `requirements.txt`

A list of the packages a project needs. Someone who clones the repo runs `python -m pip install -r requirements.txt`.

- Packages bring **dependencies**. Installing `requests` also installed `certifi`, `charset-normalizer`, `idna` and `urllib3` (see `python -m pip show requests` → Requires).
- `python -m pip freeze > requirements.txt` pins **all** of them to exact versions, for an exact rebuild.
- A **hand-written** file lists only what I chose (just `requests`). It is shorter and easier to read.
- This repo uses a hand-written file, because it is a learning reference. My `100-days-of-ai` repo uses a frozen one.

### 5. VS Code debugger

The debugger pauses the program at a line and shows every variable at that moment. `print` shows only what I chose to print, and I have to edit the code to add it.

- Click left of a line number to set a **breakpoint** (red dot).
- **F5** runs to the breakpoint, **F10** runs one line (step over), **F11** steps into a function, **Shift+F5** stops.
- Select the right interpreter first: Ctrl+Shift+P → "Python: Select Interpreter" → `.venv`.

## New project setup

Run these in the project's top folder.

1. Create the venv: `py -m venv .venv`
2. Activate it:
   - PowerShell: `.\.venv\Scripts\Activate.ps1`
   - Git Bash: `source .venv/Scripts/activate`
   - macOS/Linux: `source .venv/bin/activate`
   - The prompt now starts with `(.venv)`.
3. Check it: `python --version` and `python -m pip list`
4. In VS Code, select the `.venv` interpreter.
5. Create `.gitignore` with:
   ```
   .venv/
   __pycache__/
   ```
6. Install packages: `python -m pip install requests`
7. Save the list: write the package names by hand, or pin exact versions with `python -m pip freeze > requirements.txt`
8. Commit `.gitignore` and `requirements.txt` (never `.venv`).

**`.gitignore` syntax:** one pattern per line. A trailing `/` means a folder, `*` matches anything, `#` starts a comment and `!` makes an exception.

## Cheat sheet

| I want to… | Command |
| --- | --- |
| Create a venv | `py -m venv .venv` |
| Activate (PowerShell) | `.\.venv\Scripts\Activate.ps1` |
| Activate (Git Bash) | `source .venv/Scripts/activate` |
| Leave the venv | `deactivate` |
| See which Python runs | `python --version` |
| Install a package | `python -m pip install requests` |
| List installed packages | `python -m pip list` |
| See a package's dependencies | `python -m pip show requests` |
| Save exact versions | `python -m pip freeze > requirements.txt` |
| Install from the list | `python -m pip install -r requirements.txt` |
| Pick interpreter in VS Code | Ctrl+Shift+P → Python: Select Interpreter |
| Debug: run / step / stop | F5 / F10 / Shift+F5 |

## Common mistakes and fixes

| Symptom | Cause | Fix |
| --- | --- | --- |
| `ModuleNotFoundError` for an installed package | The wrong Python is running | Select the `.venv` interpreter, or install with `python -m pip` in the active venv |
| venv has a `bin` folder and won't activate | Plain `python` was MSYS2's Python | Delete `.venv` and recreate it with `py -m venv .venv` |
| PowerShell: "running scripts is disabled on this system" | Windows blocks `.ps1` scripts by default | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, or use Git Bash |
| Can't delete `.venv` ("folder in use") | VS Code is locking it | Close VS Code, then delete it |
| `pip install` worked but the package is missing | Bare `pip` belonged to another Python | Always use `python -m pip` |
| `AttributeError: module 'random' has no attribute 'randint'` | My own `random.py` hides the real module | Rename the file (see `phase-01-fundamentals/random_module.py`); never name a file after a module I import |
| `.venv` or `__pycache__` shows up in Git | Missing from `.gitignore` | Add `.venv/` and `__pycache__/` |

**Optional permanent fix (if MSYS2 is installed):** in the Windows Path setting, move the Python314 entries above the MSYS2 folder (on my PC, `D:\msys64\ucrt64\bin`), so plain `python` means Windows Python.

## References

- [venv: creation of virtual environments](https://docs.python.org/3/library/venv.html) (Python docs)
- [Installing packages using pip and virtual environments](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/) (Python Packaging User Guide)
- [Python in VS Code tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
